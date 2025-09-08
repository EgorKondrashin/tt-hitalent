from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Depends, Path
from starlette import status

from app.services.answer_service import AnswerService
from app.services.exceptions import AnswerNotFound, QuestionNotExistent
from app.transports.exceptions.exceptions import AnswerNotFoundError, QuestionNotExistentError
from app.transports.handlers.answers.models import AnswerAPI, AnswerCreateAPI

router_answers = APIRouter(
    prefix='',
    tags=['Ответы'],
)


@router_answers.get('/answers/{answer_id}')
async def get_answer(
    answer_service: Annotated[AnswerService, Depends()],
    answer_id: Annotated[int, Path],
) -> AnswerAPI:
    try:
        return await answer_service.get_one_answer(answer_id=answer_id)
    except AnswerNotFound as exc:
        raise AnswerNotFoundError from exc


@router_answers.post(
    '/questions/{question_id}/answers/',
    status_code=status.HTTP_201_CREATED,
)
async def create_answer(
    answer_service: Annotated[AnswerService, Depends()],
    answer_in: AnswerCreateAPI,
    question_id: Annotated[int, Path],
) -> AnswerAPI:
    try:
        return await answer_service.create_answer(answer_in=answer_in, question_id=question_id)
    except QuestionNotExistent as exc:
        raise QuestionNotExistentError from exc


@router_answers.delete(
    '/answers/{answer_id}',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_answer(
    answer_service: Annotated[AnswerService, Depends()],
    answer_id: Annotated[int, Path],
) -> None:
    await answer_service.delete_answer(answer_id=answer_id)
