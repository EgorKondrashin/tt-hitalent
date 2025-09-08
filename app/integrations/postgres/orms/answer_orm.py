from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.integrations.postgres.orms.base_orm import BaseORM
from app.integrations.postgres.orms.mixins.mixins import CreatedAtMixin, PkMixin


class AnswerORM(
    BaseORM,
    PkMixin,
    CreatedAtMixin,
):
    __tablename__ = 'answers'
    question_id: Mapped[int] = mapped_column(
        ForeignKey('questions.id', ondelete='CASCADE'),
        comment='Ссылка на Question',
    )
    user_id: Mapped[str] = mapped_column(
        String(50),
        comment='Идентификатор пользователя в формате uuid.',
    )
    text: Mapped[str] = mapped_column(
        Text,
        comment='Текст ответа.',
    )
