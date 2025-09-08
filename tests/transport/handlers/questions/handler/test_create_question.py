from unittest.mock import AsyncMock

from httpx import AsyncClient
from starlette import status

from app.services.question_service import QuestionService
from app.transports.handlers.questions.models import QuestionAPI, QuestionCreateAPI
from tests.conftest import ExplicitFastAPI
from tests.conftest_utils import DTOFactoryDict


async def test_happy_path(
    client: AsyncClient,
    app: ExplicitFastAPI,
    dto_factories: DTOFactoryDict,
) -> None:
    question_service = AsyncMock(spec=QuestionService)
    question_service.create_question.return_value = dto_factories[QuestionAPI].build()
    app.dependency_overrides[QuestionService] = lambda: question_service
    result = await client.post(
        '/questions/',
        json=dto_factories[QuestionCreateAPI].build().model_dump(mode='json'),
    )
    assert result.status_code == status.HTTP_201_CREATED
    assert question_service.create_question.await_count == 1
