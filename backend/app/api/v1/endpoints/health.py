from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/check")
async def check_health():
    return {
        "status": "healthy",
        "service": "RankForge API",
        "version": "0.1.0",
    }
