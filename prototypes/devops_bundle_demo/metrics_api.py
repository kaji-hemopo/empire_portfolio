from fastapi import FastAPI
from prometheus_client import Counter, generate_latest, REGISTRY
from prometheus_client.exposition import basic_auth

app = FastAPI(title="DevOps Metrics API")

# Sample metrics
requests_total = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint'])
errors_total = Counter('http_errors_total', 'Total errors')

@app.get("/")
async def root():
    requests_total.labels(method="GET", endpoint="/").inc()
    return {"status": "DevOps Bundle API ready", "metrics_path": "/metrics"}

@app.get("/metrics")
async def metrics():
    requests_total.labels(method="GET", endpoint="/metrics").inc()
    return generate_latest(REGISTRY)

@app.get("/health")
async def health():
    return {"status": "healthy"}
