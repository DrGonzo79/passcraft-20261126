FROM node:26.12.1-bookworm-slim AS frontend
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && update-ca-certificates && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY app ./app
COPY lib ./lib
COPY data ./data
COPY next.config.ts next-env.d.ts tsconfig.json ./
RUN npm run build

FROM python:3.13-slim-bookworm AS api
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && update-ca-certificates && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY --from=ghcr.io/astral-sh/uv:0.9.13 /uv /uvx /bin/
COPY api/pyproject.toml api/uv.lock ./
RUN uv sync --locked --no-dev
COPY api/main.py ./main.py
EXPOSE 8000
CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
