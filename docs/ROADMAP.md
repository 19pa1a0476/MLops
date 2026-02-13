# Build Roadmap

## Phase 1 (current scaffold)
- Local stack with MLflow, Postgres, MinIO, Redis, FastAPI, Prometheus.
- CI workflow for smoke validation and image build.

## Phase 2
- Add model loading from MLflow Registry in inference service.
- Add Redis caching and request idempotency for inference endpoint.
- Add automated registration + stage transition script.

## Phase 3
- Add Helm chart for inference service and dependencies.
- Add Argo Rollouts canary strategy and rollback on SLO breach.
- Add GitHub Actions CD to push image + update chart values.

## Phase 4
- Add Evidently drift jobs and metric export to Prometheus.
- Add Grafana dashboards and alert rules (latency/error/drift).
- Add audit trail tables and promotion approval policy.