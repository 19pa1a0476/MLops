from fastapi import FastAPI
from prometheus_client import Counter, Histogram, generate_latest
from starlette.responses import Response

from .schemas import PredictRequest, PredictResponse
from .model_loader import score

app = FastAPI(title="Inference Service", version="0.1.0")

PREDICT_COUNT = Counter("inference_requests_total", "Total inference requests")
PREDICT_LATENCY = Histogram("inference_latency_seconds", "Inference latency")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/ready")
def ready() -> dict[str, str]:
    return {"status": "ready"}


@app.post("/predict", response_model=PredictResponse)
def predict(payload: PredictRequest) -> PredictResponse:
    PREDICT_COUNT.inc()
    with PREDICT_LATENCY.time():
        result = score(payload.features)
    return PredictResponse(prediction=result)


@app.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(), media_type="text/plain")