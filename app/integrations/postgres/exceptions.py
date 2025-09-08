from app.integrations.postgres.base_exception import BasePostgresError


class QuestionNotFoundPostgres(BasePostgresError):
    pass


class AnswerNotFoundPostgres(BasePostgresError):
    pass


class QuestionNotExistentPostgres(BasePostgresError):
    pass
