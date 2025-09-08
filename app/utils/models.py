import dataclasses

from sqlalchemy.ext.asyncio import AsyncEngine
from starlette.requests import Request

from app.utils.config import AppSettings, EnvSettings


@dataclasses.dataclass
class LifeSpan:
    app_settings: AppSettings
    env_settings: EnvSettings
    postgres_engine: AsyncEngine


class AppRequest(Request):
    state: LifeSpan
