from fastapi import FastAPI
from prometheus_client import Counter, Histogram, generate_latest
from fastapi.responses import Response

app = FastAPI(title="DevOps Bundle Demo")

requests_total = Counter('requests_total', 'Total requests')
request_duration = Histogram('request_duration_seconds', 'Request duration')

@app.get("/health")
def health():
    return {"status": "healthy", "service": "DevOps Bundle"}

@app.get("/metrics")
def metrics():
    requests_total.inc()
    return Response(generate_latest(), media_type="text/plain")

@app.post("/deploy")
def mock_deploy(body: dict):
    # Mock Terraform apply + monitoring setup
    return {"status": "deployed", "cost_savings": "25%", "monitoring": "Prometheus/Grafana active"}
