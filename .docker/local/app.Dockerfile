FROM python:3.13-slim as base
ENV PYTHONFAULTHANDLER=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DEFAULT_TIMEOUT=100 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 \
    UV_VERSION=0.6.14 \
    PIP_UVICORN_VERSION=0.34.0
WORKDIR /app_dir

FROM base as builder

RUN pip install --upgrade "uv~=$UV_VERSION"
ADD pyproject.toml uv.lock ./
RUN uv sync

FROM base as final

RUN pip install --upgrade "uvicorn~=$PIP_UVICORN_VERSION"
COPY --from=builder /app_dir/.venv ./.venv
ADD app ./app/
ENTRYPOINT ["/app_dir/.venv/bin/python3", "-m", "uvicorn", "app.__main__:app", "--no-server-header", "--proxy-headers", "--workers", "1", "--host", "0.0.0.0", "--port", "80", "--reload"]
