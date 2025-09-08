from sqlalchemy import delete, select

from app.integrations.postgres.dtos.question_dto import ListQuestionDTO, QuestionCreateDTO, QuestionDTO
from app.integrations.postgres.exceptions import QuestionNotFoundPostgres
from app.integrations.postgres.orms.question_orm import QuestionORM
from app.integrations.postgres.repositories.base_repository import BaseRepository
from app.utils.integrations.postgres.base_exception import sqlalchemy_error_handle


class QuestionRepository(BaseRepository):
    @sqlalchemy_error_handle
    async def add_one(
        self,
        question_in: QuestionCreateDTO,
    ) -> QuestionDTO:
        question = QuestionORM(**question_in.model_dump())
        self._session.add(question)
        await self._session.flush()
        await self._session.refresh(question)
        return QuestionDTO.model_validate(question, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_all(
        self,
    ) -> ListQuestionDTO:
        stmt = select(QuestionORM).order_by(QuestionORM.id)
        result = (await self._session.scalars(stmt)).all()
        return ListQuestionDTO(
            questions=[QuestionDTO.model_validate(question, from_attributes=True) for question in result]
        )

    @sqlalchemy_error_handle
    async def delete_question(
        self,
        question_id: int,
    ) -> None:
        stmt = delete(QuestionORM).where(QuestionORM.id == question_id)
        await self._session.execute(stmt)
        await self._session.flush()

    @sqlalchemy_error_handle
    async def get_one(
        self,
        question_id: int,
    ) -> QuestionDTO:
        stmt = select(QuestionORM).where(QuestionORM.id == question_id)
        question = await self._session.scalar(stmt)
        if question is None:
            raise QuestionNotFoundPostgres
        return QuestionDTO.model_validate(question, from_attributes=True)
