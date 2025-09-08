from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.functions import count

from app.integrations.postgres.dtos.question_dto import ListQuestionDTO, QuestionDTO
from app.integrations.postgres.orms.question_orm import QuestionORM
from app.integrations.postgres.repositories.question_repository import QuestionRepository
from tests.conftest_utils import ORMFactoryDict


async def test_happy_path(
    fake_session: AsyncSession,
    question_repository: QuestionRepository,
) -> None:
    assert await fake_session.scalar(select(count(QuestionORM.id))) == 0
    assert await question_repository.get_all() == ListQuestionDTO(questions=[])


async def test_out_schema(
    question_repository: QuestionRepository,
    orm_factories: ORMFactoryDict,
) -> None:
    question = await orm_factories[QuestionORM].acreate()
    assert await question_repository.get_all() == ListQuestionDTO(
        questions=[QuestionDTO.model_validate(question, from_attributes=True)]
    )
