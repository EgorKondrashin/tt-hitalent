from starlette import status

from app.transports.exceptions.base_transport_exception import BaseExceptionTransport


class QuestionNotFoundError(BaseExceptionTransport):
    detail = 'Вопроса с таким id не найдено.'
    status_code = status.HTTP_404_NOT_FOUND


class AnswerNotFoundError(BaseExceptionTransport):
    detail = 'Ответа с таким id не найдено.'
    status_code = status.HTTP_404_NOT_FOUND


class QuestionNotExistentError(BaseExceptionTransport):
    detail = 'Вопроса с таким id не существует.'
    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
