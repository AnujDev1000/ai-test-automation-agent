from typing import Literal
from pydantic import BaseModel, Field


class TestStep(BaseModel):
    action: Literal[
        "goto",
        "fill",
        "click",
        "expect_visible",
        "expect_text",
        "expect_url",
        "select_option",
        "check",
        "uncheck",
        "expect_hidden",
        "expect_not_visible"
    ]

    expected: Literal["visible", "hidden", "not_visible"] | None = None

    description: str

    locator_strategy: Literal[
        "role",
        "label",
        "placeholder",
        "text",
        "css",
        "none"
    ] = "none"

    locator: str | None = None
    locator_name: str | None = None 
    value: str | None = None
    expected: str | None = None


class TestCase(BaseModel):
    requirement_id: str
    test_name: str
    description: str

    priority: Literal["high", "medium", "low"]

    steps: list[TestStep] = Field(min_length=1)


class TestPlan(BaseModel):
    application_url: str
    requirement_summary: str

    test_cases: list[TestCase] = Field(min_length=1)