from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl, Field

from app.agents.test_generator import generate_test_plan
from app.agents.test_workflow import run_test_workflow

router = APIRouter()


class GenerateTestRequest(BaseModel):
    url: HttpUrl
    requirements: list[str] = Field(min_length=1)


@router.post("/generate-tests")
def generate_tests(request: GenerateTestRequest):

    try:
        result = generate_test_plan(
            url=str(request.url),
            requirements=request.requirements
        )

        return result.model_dump(mode="json")

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Test generation failed: {str(e)}"
        )


@router.post("/run-tests")
def run_tests(request: GenerateTestRequest):
    try:
        result = run_test_workflow(
            url=str(request.url),
            requirements=request.requirements
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Test execution failed: {str(e)}"
        )
