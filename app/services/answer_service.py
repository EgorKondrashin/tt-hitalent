from typing import Annotated

from fastapi.params import Depends

from app.integrations.postgres.dtos.answer_dto import AnswerCreateDTO
from app.integrations.postgres.exceptions import AnswerNotFoundPostgres, QuestionNotExistentPostgres
from app.integrations.postgres.repositories.answer_repository import AnswerRepository
from app.services.exceptions import AnswerNotFound, QuestionNotExistent
from app.transports.handlers.answers.models import AnswerAPI, AnswerCreateAPI, ListAnswerAPI


class AnswerService:
    def __init__(
        self,
        answer_repository: Annotated[AnswerRepository, Depends()],
    ) -> None:
        self._answer_repository = answer_repository

    async def create_answer(
        self,
        answer_in: AnswerCreateAPI,
        question_id: int,
    ) -> AnswerAPI:
        try:
            answer = await self._answer_repository.add_one(
                answer_in=AnswerCreateDTO(
                    **answer_in.model_dump(),
                    question_id=question_id,
                ),
            )
        except QuestionNotExistentPostgres as exc:
            raise QuestionNotExistent from exc
        return AnswerAPI.model_validate(answer, from_attributes=True)

    async def get_one_answer(
        self,
        answer_id: int,
    ) -> AnswerAPI:
        try:
            answer = await self._answer_repository.get_one(answer_id=answer_id)
        except AnswerNotFoundPostgres as exc:
            raise AnswerNotFound from exc
        return AnswerAPI.model_validate(answer, from_attributes=True)

    async def get_answers_by_question_id(
        self,
        question_id: int,
    ) -> ListAnswerAPI:
        answers = await self._answer_repository.get_all_by_question_id(question_id=question_id)
        return ListAnswerAPI.model_validate(answers, from_attributes=True)

    async def delete_answer(
        self,
        answer_id: int,
    ) -> None:
        await self._answer_repository.delete_answer(answer_id=answer_id)
