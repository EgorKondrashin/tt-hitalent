from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column


class CreatedAtMixin:
    created_at: Mapped[datetime] = mapped_column(
        comment='Дата и время создания записи в таблице в формате RFC3339(YYYY-MM-DDTHH:mm:ssZ)',
        server_default=func.now(),
    )


class PkMixin:
    id: Mapped[int] = mapped_column(
        primary_key=True,
        comment='Уникальный идентификатор записи в таблице.',
    )
