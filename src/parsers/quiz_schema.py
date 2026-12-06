from typing import Literal

from pydantic import BaseModel, Field


class QuizQuestion(BaseModel):

    question: str = Field(
        description="The MCQ question"
    )

    options: dict[Literal["A", "B", "C", "D"], str] = Field(
        description="Four options labelled A, B, C and D"
    )

    correct_answer: Literal["A", "B", "C", "D"] = Field(
        description="The correct option"
    )

    explanation: str = Field(
        description="Explanation of the correct answer"
    )


class QuizResponse(BaseModel):

    questions: list[QuizQuestion] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five multiple-choice questions"
    )