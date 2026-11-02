"""Anomaly endpoints, including verification information."""

from app.schemas import AnomalyInput
from app.entity_routes import make_router

router = make_router(
    "anomalies",
    "anomalies",
    "anomaly_id",
    AnomalyInput,
    None,
)