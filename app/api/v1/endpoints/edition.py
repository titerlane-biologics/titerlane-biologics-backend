"""Server edition endpoint."""

from __future__ import annotations

from fastapi import APIRouter

from app.schemas.edition import EditionRead
from app.services.edition import current_edition

router = APIRouter(prefix="/edition", tags=["edition"])


@router.get("", response_model=EditionRead)
async def get_edition() -> EditionRead:
    """Edition of this server and the features its extensions provide. No authentication."""
    return current_edition()
