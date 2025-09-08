from datetime import datetime

from app.integrations.models import BaseDTO


class QuestionCreateDTO(BaseDTO):
    text: str


class QuestionDTO(BaseDTO):
    id: int
    text: str
    created_at: datetime


class ListQuestionDTO(BaseDTO):
    questions: list[QuestionDTO]
