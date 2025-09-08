from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI

from app.integrations.postgres.providers import postgres_engine_provide
from app.transports.handlers.answers.handler import router_answers
from app.transports.handlers.questions.handler import router_questions
from app.utils.config import AppSettings, get_app_settings, get_env_settings


class AppFactory:
    @classmethod
    def make(
        cls,
        app_settings: AppSettings,
    ) -> FastAPI:
        app = FastAPI(
            debug=app_settings.debug,
            version=app_settings.version,
            title=app_settings.app_name,
            lifespan=cls.lifespan,
        )

        cls.include_routers(app)
        return app

    @classmethod
    def include_routers(
        cls,
        app: FastAPI,
    ) -> None:
        app.include_router(router_questions)
        app.include_router(router_answers)

    @classmethod
    @asynccontextmanager
    async def lifespan(
        cls,
        app: FastAPI,  # noqa: ARG003
    ) -> AsyncGenerator[dict[str, Any]]:
        env_settings = get_env_settings()
        async with postgres_engine_provide(env_settings.postgres_dsn.get_secret_value()) as engine:
            yield {
                'app_settings': get_app_settings(),
                'env_settings': env_settings,
                'postgres_engine': engine,
            }
