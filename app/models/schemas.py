
from pydantic import BaseModel, Field


class CodeAnalysisRequest(BaseModel):
    code: str = Field(
        ...,
        min_length=1,
        description="Python source code to analyze"
    )


class DevMateRequest(BaseModel):
    code: str = Field(
        ...,
        min_length=1,
        description="Python source code"
    )

    question: str = Field(
        default="",
        description="Optional question for the Research Agent"
    )

    run_tests: bool = Field(
        default=False,
        description="Whether to run tests on the supplied code"
    )
