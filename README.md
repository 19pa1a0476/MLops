# Cloud-Native MLOps Platform

This repository bootstraps an end-to-end MLOps platform for training, registration, deployment, and monitoring of ML/GenAI inference services.

## Architecture

- Experiment tracking + registry: MLflow
- Metadata database: PostgreSQL
- Artifact store: MinIO (S3-compatible)
- Low-latency cache / async backbone: Redis
- Inference service: FastAPI
- Monitoring: Prometheus (+ Grafana later)
- CI/CD: GitHub Actions (build, lint, smoke checks)

## Repository Blueprint

- `.github/workflows/ci.yml`: CI workflow
- `docker-compose.yml`: local platform stack (Postgres, MinIO, MLflow, Redis, inference)
- `services/inference/`: dockerized inference API
- `scripts/train_example.py`: logs a sample model to MLflow
- `infra/k8s/`: Kubernetes manifests starter
- `monitoring/prometheus.yml`: scrape config starter

## Quick Start

1. Copy env file:

```bash
cp .env.example .env
```

2. Start the stack:

```bash
docker compose up --build
```

3. Open services:

- MLflow: `http://localhost:5000`
- MinIO Console: `http://localhost:9001`
- Inference API: `http://localhost:8000/docs`
- Prometheus: `http://localhost:9090`

4. Run sample training (from host with Python 3.11+):

```bash
pip install -r scripts/requirements.txt
python scripts/train_example.py
```

## Data Layer Decision

- PostgreSQL stores system-of-record data (MLflow metadata, deployment history, audit records).
- Redis handles ephemeral and high-throughput state (cache, queue, rate limiting, online feature/session state).

## Next Build Steps

1. Add Helm chart + Argo Rollouts for canary and automatic rollback.
2. Add model promotion pipeline (Staging -> Production) with approval gates.
3. Add drift/performance jobs (Evidently) and Grafana dashboards.
4. Add OpenTelemetry traces and alerting policies.