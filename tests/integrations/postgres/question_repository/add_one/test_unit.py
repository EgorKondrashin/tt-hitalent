from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.functions import count

from app.integrations.postgres.dtos.question_dto import QuestionCreateDTO, QuestionDTO
from app.integrations.postgres.orms.question_orm import QuestionORM
from app.integrations.postgres.repositories.question_repository import QuestionRepository
from tests.conftest_utils import DTOFactoryDict


async def test_creation_fact(
    fake_session: AsyncSession,
    question_repository: QuestionRepository,
    dto_factories: DTOFactoryDict,
) -> None:
    assert await fake_session.scalar(select(count(QuestionORM.id))) == 0
    await question_repository.add_one(question_in=dto_factories[QuestionCreateDTO].build())
    assert await fake_session.scalar(select(count(QuestionORM.id))) == 1


async def test_creation_schema(
    question_repository: QuestionRepository,
    dto_factories: DTOFactoryDict,
) -> None:
    question_in = dto_factories[QuestionCreateDTO].build()
    question = await question_repository.add_one(question_in=question_in)
    assert question == QuestionDTO(
        id=question.id,
        text=question_in.text,
        created_at=question.created_at,
    )


async def test_db_schema(
    fake_session: AsyncSession,
    question_repository: QuestionRepository,
    dto_factories: DTOFactoryDict,
) -> None:
    question_in = dto_factories[QuestionCreateDTO].build()
    await question_repository.add_one(question_in=question_in)
    assert await fake_session.scalar(select(count(QuestionORM.id)).where(QuestionORM.text == question_in.text)) == 1
