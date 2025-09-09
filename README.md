# API-сервис для вопросов и ответов
FastAPI приложение для вопросов и ответов.

## Технологии

- Python 3.13
- FastAPI
- SQLAlchemy
- Pydantic
- Uvicorn
- UV (современная альтернатива pip)


## Быстрый старт

### Требования
- Python 3.13
- Установленный UV (`pip install uv`)

## Установка
### Создание виртуального окружения
```bash
uv venv venv
```

### Активация окружения
```bash
source venv/bin/activate  # Linux/MacOS
.\venv\Scripts\activate   # Windows
```

### Установка зависимостей
```bash
uv sync --all-groups
```

### Запуск приложения
Если установлен justfile можно воспользоваться командой:
```bash
just build-local
```

Или прописать:
```bash
docker compose -f .docker/local/docker-compose.yaml --env-file .docker/local/docker-compose-variables.env up -d --remove-orphans --build
```

### Применение миграций
После запуска контейнера, необходимо применить миграции
```bash
alembic upgrade head
```

API будет доступно по адресу: http://localhost

## Интерактивная документация
- Swagger UI: http://localhost/docs
