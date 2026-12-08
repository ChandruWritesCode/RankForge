from fastapi import APIRouter

from app.integrations import codeforces
from app.schemas.profile import ProfileResponse

router = APIRouter(
    prefix="/profile",
    tags=["Profiles"],
)


@router.get("/codeforces/{handle}", response_model=ProfileResponse)
async def get_profile(handle: str) -> ProfileResponse:
    return await codeforces.fetch_profile(handle)
