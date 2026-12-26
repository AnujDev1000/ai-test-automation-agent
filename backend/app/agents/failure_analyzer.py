from pydantic import BaseModel, Field
from app.agents.test_generator import llm


class TestFailureAnalysis(BaseModel):
    test_name: str
    failed_step: str
    root_cause: str
    suggested_fix: str


class FailureAnalysisReport(BaseModel):
    analyses: list[TestFailureAnalysis]


analysis_llm = llm.with_structured_output(FailureAnalysisReport)


def analyze_failure(failed_tests: list):
    if not failed_tests:
        return []

    prompt = f"""
    You are an experienced QA Automation Engineer.

    Analyze all the following failed Playwright tests.

    Failed test details:
    {failed_tests}

    RULES:
    1. Analyze every failed test.
    2. Return exactly one analysis for each failed test.
    3. Preserve the exact test_name.
    4. Identify the failed step.
    5. Explain the likely root cause.
    6. Suggest a practical fix.
    7. Do not invent application behavior.
    8. If the root cause is uncertain, mention it.

    Return structured output matching the schema.
    """

    result = analysis_llm.invoke(prompt)

    return [
        analysis.model_dump()
        for analysis in result.analyses
    ]