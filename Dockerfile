FROM python:3.12-slim

# Copier uv depuis l'image officielle Astral
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# Copier les fichiers de dépendances EN PREMIER (optimise le cache Docker)
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

# Copier le code source
COPY . .

EXPOSE 8000
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
