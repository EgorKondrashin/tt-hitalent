import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.integrations.postgres.repositories.question_repository import QuestionRepository


@pytest.fixture
def question_repository(fake_session: AsyncSession) -> QuestionRepository:
    return QuestionRepository(fake_session)
