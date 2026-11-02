"""Picture metadata endpoints; access comes from the parent map."""

from app.schemas import PictureInput
from app.entity_routes import make_router

router = make_router(
    "pictures",
    "picture",
    "picture_id",
    PictureInput,
    None,
)