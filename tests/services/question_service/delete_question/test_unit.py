from unittest.mock import AsyncMock

from app.services.question_service import QuestionService


async def test_happy_path(
    fake_question_service: QuestionService,
    mock_question_repository: AsyncMock,
) -> None:
    await fake_question_service.delete_question(question_id=1)
    assert mock_question_repository.delete_question.await_count == 1
