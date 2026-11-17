"""Anomaly endpoints, including verification information."""
from typing import Literal

from fastapi import Depends, HTTPException, Response
from psycopg import Connection, errors
from pydantic import BaseModel

from app.auth import get_current_user_id
from app.database import get_connection

from app.schemas import AnomalyInput
from app.entity_routes import make_router

router = make_router(
    "anomalies",
    "anomalies",
    "anomaly_id",
    AnomalyInput,
    None,
)

class AnomalyVerificationInput(BaseModel):
    decision: Literal["confirmed", "rejected"]
    picture_id: int | None = None


@router.patch("/{anomaly_id}/verification", status_code=204)
def verify_anomaly(
    anomaly_id: int,
    body: AnomalyVerificationInput,
    user_id: int = Depends(get_current_user_id),
    connection: Connection = Depends(get_connection),
) -> Response:
    try:
        with connection.transaction():
            connection.execute(
                "CALL public.review_anomaly(%s, %s, %s, %s)",
                (anomaly_id, user_id, body.decision, body.picture_id),
            )
    except errors.NoDataFound as exc:
        raise HTTPException(404, "Anomaly not found.") from exc
    except errors.ObjectNotInPrerequisiteState as exc:
        raise HTTPException(409, "Anomaly has already been reviewed.") from exc
    except errors.InvalidParameterValue as exc:
        raise HTTPException(422, exc.diag.message_primary) from exc

    return Response(status_code=204)