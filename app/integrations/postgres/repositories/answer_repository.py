from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError

from app.integrations.postgres.dtos.answer_dto import AnswerCreateDTO, AnswerDTO, ListAnswerDTO
from app.integrations.postgres.exceptions import AnswerNotFoundPostgres, QuestionNotExistentPostgres
from app.integrations.postgres.orms.answer_orm import AnswerORM
from app.integrations.postgres.repositories.base_repository import BaseRepository
from app.utils.integrations.postgres.base_exception import sqlalchemy_error_handle


class AnswerRepository(BaseRepository):
    @sqlalchemy_error_handle
    async def add_one(
        self,
        answer_in: AnswerCreateDTO,
    ) -> AnswerDTO:
        answer = AnswerORM(**answer_in.model_dump())
        self._session.add(answer)
        try:
            await self._session.flush()
            await self._session.refresh(answer)
        except IntegrityError as exc:
            await self._session.rollback()
            raise QuestionNotExistentPostgres from exc
        return AnswerDTO.model_validate(answer, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_one(
        self,
        answer_id: int,
    ) -> AnswerDTO:
        stmt = select(AnswerORM).where(AnswerORM.id == answer_id)
        answer = await self._session.scalar(stmt)
        if answer is None:
            raise AnswerNotFoundPostgres
        return AnswerDTO.model_validate(answer, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_all_by_question_id(
        self,
        question_id: int,
    ) -> ListAnswerDTO:
        stmt = select(AnswerORM).where(AnswerORM.question_id == question_id).order_by(AnswerORM.id)
        result = (await self._session.scalars(stmt)).all()
        return ListAnswerDTO(answers=[AnswerDTO.model_validate(answer, from_attributes=True) for answer in result])

    @sqlalchemy_error_handle
    async def delete_answer(
        self,
        answer_id: int,
    ) -> None:
        stmt = delete(AnswerORM).where(AnswerORM.id == answer_id)
        await self._session.execute(stmt)
        await self._session.flush()
