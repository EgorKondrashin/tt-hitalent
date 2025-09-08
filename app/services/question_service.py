from typing import Annotated

from fastapi.params import Depends

from app.integrations.postgres.dtos.question_dto import QuestionCreateDTO
from app.integrations.postgres.exceptions import QuestionNotFoundPostgres
from app.integrations.postgres.repositories.question_repository import QuestionRepository
from app.services.exceptions import QuestionNotFound
from app.transports.handlers.questions.models import ListQuestionsAPI, QuestionAPI, QuestionCreateAPI


class QuestionService:
    def __init__(
        self,
        question_repository: Annotated[QuestionRepository, Depends()],
    ) -> None:
        self._question_repository = question_repository

    async def create_question(
        self,
        question_in: QuestionCreateAPI,
    ) -> QuestionAPI:
        question = await self._question_repository.add_one(question_in=QuestionCreateDTO(**question_in.model_dump()))
        return QuestionAPI.model_validate(question, from_attributes=True)

    async def get_questions(
        self,
    ) -> ListQuestionsAPI:
        questions = await self._question_repository.get_all()
        return ListQuestionsAPI.model_validate(questions, from_attributes=True)

    async def get_one_question(
        self,
        question_id: int,
    ) -> QuestionAPI:
        try:
            question = await self._question_repository.get_one(question_id=question_id)
        except QuestionNotFoundPostgres as exc:
            raise QuestionNotFound from exc
        return QuestionAPI.model_validate(question, from_attributes=True)

    async def delete_question(
        self,
        question_id: int,
    ) -> None:
        await self._question_repository.delete_question(question_id=question_id)
