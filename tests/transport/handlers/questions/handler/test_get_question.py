from unittest.mock import AsyncMock

from httpx import AsyncClient
from starlette import status

from app.services.answer_service import AnswerService
from app.services.exceptions import QuestionNotFound
from app.services.question_service import QuestionService
from app.transports.handlers.answers.models import ListAnswerAPI
from app.transports.handlers.questions.models import QuestionAPI
from tests.conftest import ExplicitFastAPI
from tests.conftest_utils import DTOFactoryDict


async def test_happy_path(
    client: AsyncClient,
    app: ExplicitFastAPI,
    dto_factories: DTOFactoryDict,
) -> None:
    question_service = AsyncMock(spec=QuestionService)
    answer_service = AsyncMock(spec=AnswerService)
    question_service.get_one_question.return_value = dto_factories[QuestionAPI].build()
    answer_service.get_answers_by_question_id.return_value = dto_factories[ListAnswerAPI].build()
    app.dependency_overrides[QuestionService] = lambda: question_service
    app.dependency_overrides[AnswerService] = lambda: answer_service
    result = await client.get(
        '/questions/1',
    )
    assert result.status_code == status.HTTP_200_OK
    assert question_service.get_one_question.await_count == 1
    assert answer_service.get_answers_by_question_id.await_count == 1


async def test_nonexistent_question(
    client: AsyncClient,
    app: ExplicitFastAPI,
) -> None:
    question_service = AsyncMock(spec=QuestionService)
    answer_service = AsyncMock(spec=AnswerService)
    question_service.get_one_question.side_effect = QuestionNotFound
    app.dependency_overrides[QuestionService] = lambda: question_service
    app.dependency_overrides[AnswerService] = lambda: answer_service
    result = await client.get(
        '/questions/1',
    )
    assert result.status_code == status.HTTP_404_NOT_FOUND
    assert question_service.get_one_question.await_count == 1
    assert answer_service.get_answers_by_question_id.await_count == 0
