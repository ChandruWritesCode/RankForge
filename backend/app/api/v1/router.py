from fastapi import APIRouter

from app.api.v1.endpoints import health, profiles

router = APIRouter(prefix="/api/v1")


router.include_router(health.router)
router.include_router(profiles.router)
