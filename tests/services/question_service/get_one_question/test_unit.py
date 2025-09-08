from unittest.mock import AsyncMock

import pytest

from app.integrations.postgres.dtos.question_dto import QuestionDTO
from app.integrations.postgres.exceptions import QuestionNotFoundPostgres
from app.services.exceptions import QuestionNotFound
from app.services.question_service import QuestionService
from app.transports.handlers.questions.models import QuestionAPI
from tests.conftest_utils import DTOFactoryDict


async def test_happy_path(
    fake_question_service: QuestionService,
    mock_question_repository: AsyncMock,
    dto_factories: DTOFactoryDict,
) -> None:
    expected_author = dto_factories[QuestionDTO].build()
    mock_question_repository.get_one.return_value = expected_author
    result = await fake_question_service.get_one_question(question_id=1)
    assert result == QuestionAPI(**expected_author.model_dump())


async def test_nonexistent_question(
    fake_question_service: QuestionService,
    mock_question_repository: AsyncMock,
) -> None:
    mock_question_repository.get_one.side_effect = QuestionNotFoundPostgres
    with pytest.raises(QuestionNotFound):
        await fake_question_service.get_one_question(question_id=1)
