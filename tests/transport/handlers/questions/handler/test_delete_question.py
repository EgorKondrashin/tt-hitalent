from unittest.mock import AsyncMock

from httpx import AsyncClient
from starlette import status

from app.services.question_service import QuestionService
from tests.conftest import ExplicitFastAPI


async def test_happy_path(
    client: AsyncClient,
    app: ExplicitFastAPI,
) -> None:
    question_service = AsyncMock(spec=QuestionService)
    app.dependency_overrides[QuestionService] = lambda: question_service
    result = await client.delete(
        '/questions/1',
    )
    assert result.status_code == status.HTTP_204_NO_CONTENT
    assert question_service.delete_question.await_count == 1
