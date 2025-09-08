from datetime import datetime

from pydantic import Field

from app.transports.handlers.answers.models import AnswerAPI
from app.transports.models import BaseAPI


class QuestionAPI(BaseAPI):
    id: int
    text: str
    created_at: datetime


class QuestionCreateAPI(BaseAPI):
    text: str = Field(min_length=3)


class ListQuestionsAPI(BaseAPI):
    questions: list[QuestionAPI]


class QuestionDetailAPI(BaseAPI):
    question: QuestionAPI
    answers: list[AnswerAPI]
