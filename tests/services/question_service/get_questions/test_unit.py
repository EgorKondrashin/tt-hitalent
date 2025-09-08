from unittest.mock import AsyncMock

from app.integrations.postgres.dtos.question_dto import ListQuestionDTO
from app.services.question_service import QuestionService
from app.transports.handlers.questions.models import ListQuestionsAPI
from tests.conftest_utils import DTOFactoryDict


async def test_happy_path(
    fake_question_service: QuestionService,
    mock_question_repository: AsyncMock,
    dto_factories: DTOFactoryDict,
) -> None:
    expected_questions = dto_factories[ListQuestionDTO].build()
    mock_question_repository.get_all.return_value = expected_questions
    result = await fake_question_service.get_questions()
    assert result == ListQuestionsAPI(**expected_questions.model_dump())
