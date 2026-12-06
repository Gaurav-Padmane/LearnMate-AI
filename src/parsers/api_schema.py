
from pydantic import BaseModel, Field


class StudyRequest(BaseModel):

    topic: str = Field(
        min_length=1,
        max_length=200,
        description="Topic for generating study material"
    )
