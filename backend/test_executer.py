
from app.agents.browser_executer import execute_test_steps
from app.models.test_models import TestStep

steps = [
    TestStep(
        action="goto",
        description="Open SauceDemo",
        locator_strategy="none"
    ),
    TestStep(
        action="expect_visible",
        description="Verify username field",
        locator_strategy="placeholder",
        locator="Username"
    ),
    TestStep(
        action="expect_visible",
        description="Verify password field",
        locator_strategy="placeholder",
        locator="Password"
    )
]

result = execute_test_steps(
    "https://www.saucedemo.com/",
    steps
)

print(result)
