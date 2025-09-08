from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Depends, Path
from starlette import status

from app.services.answer_service import AnswerService
from app.services.exceptions import QuestionNotFound
from app.services.question_service import QuestionService
from app.transports.exceptions.exceptions import QuestionNotFoundError
from app.transports.handlers.answers.models import AnswerAPI
from app.transports.handlers.questions.models import ListQuestionsAPI, QuestionAPI, QuestionCreateAPI, QuestionDetailAPI

router_questions = APIRouter(
    prefix='/questions',
    tags=['Вопросы'],
)


@router_questions.get('/')
async def get_questions(
    question_service: Annotated[QuestionService, Depends()],
) -> ListQuestionsAPI:
    return await question_service.get_questions()


@router_questions.get('/{question_id}')
async def get_question(
    question_service: Annotated[QuestionService, Depends()],
    answer_service: Annotated[AnswerService, Depends()],
    question_id: Annotated[int, Path],
) -> QuestionDetailAPI:
    try:
        question = await question_service.get_one_question(question_id=question_id)
    except QuestionNotFound as exc:
        raise QuestionNotFoundError from exc

    result = await answer_service.get_answers_by_question_id(question_id=question_id)
    return QuestionDetailAPI(
        question=question,
        answers=[
            AnswerAPI.model_validate(
                answer,
                from_attributes=True,
            )
            for answer in result.answers
        ],
    )


@router_questions.post(
    '/',
    status_code=status.HTTP_201_CREATED,
)
async def create_question(
    question_service: Annotated[QuestionService, Depends()],
    question_in: QuestionCreateAPI,
) -> QuestionAPI:
    return await question_service.create_question(question_in=question_in)


@router_questions.delete(
    '/{question_id}',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_question(
    question_service: Annotated[QuestionService, Depends()],
    question_id: Annotated[int, Path],
) -> None:
    await question_service.delete_question(question_id=question_id)
