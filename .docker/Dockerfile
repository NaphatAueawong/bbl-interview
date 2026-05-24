ARG WORK_DIR="/app"

FROM python:3.10-alpine@sha256:f630522ca2be06193e66641731ce97c53654536b64676d4094633a02cb6b26d1

ARG WORK_DIR

ENV PYTHONUNBUFFERED=1 \
    POETRY_VERSION=2.1.3

WORKDIR ${WORK_DIR}

RUN apk add --no-cache gcc musl-dev libffi-dev libpq-dev
RUN pip install --upgrade pip
RUN pip install "poetry==$POETRY_VERSION"

COPY ./pyproject.toml ./poetry.lock ${WORK_DIR}

ENV VIRTUAL_ENV=/app/.venv \
    PATH="/app/.venv/bin:$PATH"

RUN pip install "poetry==$POETRY_VERSION" \
    && poetry config virtualenvs.in-project true \
    && poetry install --no-interaction --no-ansi --no-cache --only main --no-root --no-directory

COPY . ${WORK_DIR}

RUN poetry install --no-interaction --no-ansi --no-cache --only main
