from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.functions import count

from app.integrations.postgres.orms.question_orm import QuestionORM
from app.integrations.postgres.repositories.question_repository import QuestionRepository
from tests.conftest_utils import ORMFactoryDict


async def test_happy_path(
    fake_session: AsyncSession,
    question_repository: QuestionRepository,
    orm_factories: ORMFactoryDict,
) -> None:
    question = await orm_factories[QuestionORM].acreate()
    stmt = select(count(QuestionORM.id)).where(QuestionORM.id == question.id)
    assert await fake_session.scalar(stmt) == 1
    await question_repository.delete_question(question_id=question.id)
    assert await fake_session.scalar(stmt) == 0
