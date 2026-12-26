import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.models.test_models import TestPlan

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not api_key:
    raise ValueError("GOOGLE_API_KEY is missing in .env")


llm = ChatGoogleGenerativeAI(
    model=model_name,
    google_api_key=api_key,
    temperature=0
)

structured_llm = llm.with_structured_output(TestPlan)


SYSTEM_PROMPT = """
You are an expert QA Automation Engineer.

Generate Playwright test scenarios for the given application requirements.

STRICT RULES:

1. Every requirement has a unique requirement_id such as REQ-1, REQ-2.
2. Generate at least one test case for EVERY supplied requirement.
3. Each test case must contain the correct requirement_id.
4. Do not skip any requirement.
5. Preserve the exact expected outcome expressed by the user.
6. Never convert a positive requirement into a negative requirement,
   or a negative requirement into a positive requirement.
7. Generate meaningful positive and negative test cases wherever relevant.
8. Break tests into small, executable browser actions.  

9. Use only these supported actions:
   goto, fill, click, expect_visible, expect_hidden,
   expect_not_visible, expect_text, expect_url,
   select_option, check, uncheck.

10. Assertion rules:
    - If an element must be visible, use expect_visible.
    - If an element must be hidden, use expect_hidden.
    - If an element must not exist or must not be visible,
      use expect_not_visible.
    - If text must be present, use expect_text.
    - Never reverse the expected outcome.

11. Prefer accessible locators that uniquely identify the target:
    role, label, placeholder, text.
12. Avoid ambiguous locators that match multiple elements.
13. Use CSS only when accessible locators cannot uniquely identify
    the target element.
14. Never blindly use the first matching element to hide ambiguity.
15. Do not invent application behavior or claim that an element exists
    without evidence.
16. Use placeholders for login credentials.
    Never request real passwords.
17. Return structured output matching the TestPlan schema.
18. Expected outcome mapping is mandatory:
    - "is visible", "should appear" = expect_visible
    - "is hidden" = expect_hidden
    - "is not visible", "should not appear", "does not exist" = expect_not_visible

19. For every assertion step, populate the expected field:
    - expect_visible = "visible"
    - expect_hidden = "hidden"
    - expect_not_visible = "not_visible"

20. Never generate expect_visible for a requirement containing
    "not visible", "does not exist", or "should not appear".

21. Identify interactive elements using their actual accessible
    role and name wherever possible.

22. For role-based locators:
    - locator must contain the element role.
    - locator_name must contain the accessible name.
    - Example: role="button", locator_name="Add to cart".

23. Never generate a generic role locator for an action
    when multiple elements may have that role.

24. For elements with unique data-test attributes,
    CSS selectors may be used.
"""



def generate_test_plan(url: str, requirements: list[str]):
    formatted_requirements = "\n".join(
        f"REQ-{index}: {requirement}"
        for index, requirement in enumerate(requirements, start=1)
    )

    user_prompt = f"""
    Application URL: {url}

    Testing Requirement:
    {formatted_requirements}

    Generate at least one test case for each requirement.
    Preserve the user's intended expected outcome.

    Generate a complete test plan for this requirement.
    """

    messages = [
        ("system", SYSTEM_PROMPT),
        ("human", user_prompt)
    ]

    result = structured_llm.invoke(messages)
    validate_test_plan(result, requirements)

    return result


def validate_test_plan(plan, requirements):

    for index, requirement in enumerate(requirements, start=1):
        requirement_id = f"REQ-{index}"

        related_tests = [
            test for test in plan.test_cases
            if test.requirement_id == requirement_id
        ]

        if not related_tests:
            raise ValueError(
                f"Missing test case for {requirement_id}"
            )

        requirement_lower = requirement.lower()

        expects_absence = any(
            phrase in requirement_lower
            for phrase in [
                "not visible",
                "does not exist",
                "should not appear",
                "should not be visible"
            ]
        )

        if expects_absence:
            for test in related_tests:
                for step in test.steps:
                    if step.action == "expect_visible":
                        raise ValueError(
                            f"{requirement_id} expects an absence check, "
                            "but Gemini generated expect_visible."
                        )

    return plan