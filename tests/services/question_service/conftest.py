from unittest.mock import AsyncMock

import pytest

from app.integrations.postgres.repositories.question_repository import QuestionRepository
from app.services.question_service import QuestionService


@pytest.fixture
async def mock_question_repository() -> AsyncMock:
    return AsyncMock(spec=QuestionRepository)


@pytest.fixture
async def fake_question_service(
    mock_question_repository: AsyncMock,
) -> QuestionService:
    return QuestionService(question_repository=mock_question_repository)
