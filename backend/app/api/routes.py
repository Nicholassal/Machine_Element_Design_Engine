"""Top-level API routes.

Engineering workflows should be added through dedicated routers that call
service and core modules. This file intentionally keeps only platform-level
routes for now.
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Return a minimal service health response."""
    return {"status": "ok"}
