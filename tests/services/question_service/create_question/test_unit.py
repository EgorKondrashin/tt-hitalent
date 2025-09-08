from unittest.mock import AsyncMock

from app.integrations.postgres.dtos.question_dto import QuestionCreateDTO, QuestionDTO
from app.services.question_service import QuestionService
from app.transports.handlers.questions.models import QuestionAPI, QuestionCreateAPI
from tests.conftest_utils import DTOFactoryDict


async def test_happy_path(
    fake_question_service: QuestionService,
    mock_question_repository: AsyncMock,
    dto_factories: DTOFactoryDict,
) -> None:
    expected_question = dto_factories[QuestionDTO].build()
    mock_question_repository.add_one.return_value = expected_question
    result = await fake_question_service.create_question(
        question_in=QuestionCreateAPI(**dto_factories[QuestionCreateDTO].build().model_dump()),
    )
    assert result == QuestionAPI(**expected_question.model_dump())
