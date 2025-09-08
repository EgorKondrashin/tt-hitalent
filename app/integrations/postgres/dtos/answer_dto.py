from app.integrations.models import BaseDTO


class AnswerCreateDTO(BaseDTO):
    question_id: int
    user_id: str
    text: str


class AnswerDTO(BaseDTO):
    id: int
    question_id: int
    user_id: str
    text: str


class ListAnswerDTO(BaseDTO):
    answers: list[AnswerDTO]
