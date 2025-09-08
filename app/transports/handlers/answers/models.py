from pydantic import Field

from app.transports.models import BaseAPI


class AnswerCreateAPI(BaseAPI):
    user_id: str = Field(min_length=36, max_length=36)
    text: str = Field(min_length=1)


class AnswerAPI(BaseAPI):
    id: int
    question_id: int
    user_id: str
    text: str


class ListAnswerAPI(BaseAPI):
    answers: list[AnswerAPI]
