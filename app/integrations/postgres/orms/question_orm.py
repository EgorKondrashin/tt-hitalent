from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column

from app.integrations.postgres.orms.base_orm import BaseORM
from app.integrations.postgres.orms.mixins.mixins import CreatedAtMixin, PkMixin


class QuestionORM(
    BaseORM,
    PkMixin,
    CreatedAtMixin,
):
    __tablename__ = 'questions'
    text: Mapped[str] = mapped_column(
        Text,
        comment='Текст вопроса.',
    )
