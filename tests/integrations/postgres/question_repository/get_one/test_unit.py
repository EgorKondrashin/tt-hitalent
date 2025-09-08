from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.functions import count

from app.integrations.postgres.dtos.question_dto import QuestionDTO
from app.integrations.postgres.orms.question_orm import QuestionORM
from app.integrations.postgres.repositories.question_repository import QuestionRepository
from tests.conftest_utils import ORMFactoryDict


async def test_target_question(
    fake_session: AsyncSession,
    question_repository: QuestionRepository,
    orm_factories: ORMFactoryDict,
) -> None:
    stmt = select(count(QuestionORM.id))
    assert await fake_session.scalar(stmt) == 0
    question = await orm_factories[QuestionORM].acreate()
    assert await fake_session.scalar(stmt) == 1
    assert await question_repository.get_one(question_id=question.id) == QuestionDTO.model_validate(
        question,
        from_attributes=True,
    )
