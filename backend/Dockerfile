# One image for the API, the worker and the scheduler; only the command differs
FROM python:3.14.11-slim-trixie AS base
ENV PATH=/app/.venv/bin:$PATH \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DJANGO_SETTINGS_MODULE=config.settings.prod
WORKDIR /app


FROM base AS build
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /bin/
ENV UV_PYTHON_DOWNLOADS=never UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy

# Packages first: this layer is reused until uv.lock changes
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev

COPY . .
# The settings need values to load. These exist only for this command
RUN DJANGO_SECRET_KEY=build DJANGO_ALLOWED_HOSTS=build \
    POSTGRES_DB=build POSTGRES_USER=build POSTGRES_PASSWORD=build \
    POSTGRES_HOST=build POSTGRES_PORT=5432 \
    python manage.py collectstatic --noinput


FROM base
COPY --from=build /app/.venv .venv
COPY . .
COPY --from=build /app/staticfiles staticfiles

# Not root, and the files above belong to root, so the app can't change them.
# Numbers, because Kubernetes can't check names
USER 10001:10001
EXPOSE 8000
CMD ["gunicorn", "config.wsgi"]
