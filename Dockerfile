FROM python:3.11-slim
RUN pip install poetry
RUN apt-get update && apt-get install -y postgresql-client
WORKDIR /app
COPY . .


RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi

COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]