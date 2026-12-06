
from pydantic import BaseModel, Field


class StudyResponse(BaseModel):
    topic: str = Field(
        min_length=1,
        description="The topic provided by the user"
    )

    explanation: str = Field(
        min_length=1,
        description="Detailed explanation of the topic"
    )

    summary: str = Field(
        min_length=1,
        description="Short summary of the topic"
    )

    quiz: str = Field(
        min_length=1,
        description="Quiz questions generated for the topic"
    )
