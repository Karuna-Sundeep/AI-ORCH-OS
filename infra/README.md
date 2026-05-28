# /infra

This folder contains infrastructure scaffolding boundaries for running the platform in different environments.

Architectural purpose in a deterministic orchestration system:

- Houses environment-specific operational definitions (deployment topology, runtime dependencies, and resource boundaries) without embedding business logic.
- Ensures determinism by making infrastructure assumptions explicit and version-controlled.
- Separates orchestration semantics (in `/packages`) from provisioning/runtime concerns (networking, compute, storage, secrets distribution).
- Provides a single place to evolve operational posture (security, observability, scaling) without touching core engines.

## Local Docker stack

The local development infrastructure stack is defined in `infra/docker-compose.yml` and provides durable local dependencies for AI orchestration workloads.

### Services

- **postgres**: PostgreSQL with `pgvector` (`pgvector/pgvector:pg16`)
  - **Port**: `5432` (host) → `5432` (container), configurable via `POSTGRES_PORT`
  - **Environment** (from repo `.env` / `.env.example`): `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`
  - **Volume**: `postgres_data`
- **redis**: Redis (`redis:alpine`)
  - **Port**: `6379` (host) → `6379` (container), configurable via `REDIS_PORT`
  - **Volume**: `redis_data`
- **qdrant**: Qdrant vector database (`qdrant/qdrant`)
  - **Ports**: `6333` (REST), `6334` (gRPC)
  - **Environment**: `QDRANT_API_KEY` (optional)
  - **Volume**: `qdrant_data`
- **pgadmin**: pgAdmin (`dpage/pgadmin4`)
  - **Port**: `5050` (host) → `80` (container)
  - **Environment**: `PGADMIN_DEFAULT_EMAIL`, `PGADMIN_DEFAULT_PASSWORD`

All services share a dedicated Docker network: `ai_orch_local`. Health checks are enabled and each service uses `restart: unless-stopped`.

### Start / stop commands

Run these commands from the repository root.

- **Start**

```bash
docker compose -f infra/docker-compose.yml --env-file .env up -d
```

- **Stop (keep data)**

```bash
docker compose -f infra/docker-compose.yml down
```

- **Stop (delete volumes/data)**

```bash
docker compose -f infra/docker-compose.yml down -v
```

