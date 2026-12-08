import httpx
from pydantic import ValidationError

from app.core.exceptions import (
    PlatformRateLimitError,
    PlatformResponseError,
    PlatformTimeoutError,
    PlatformUnavailableError,
    ProfileNotFoundError,
)
from app.schemas.profile import ProfileResponse

PLATFORM = "codeforces"
BASE_URL = "https://codeforces.com/api"


async def fetch_profile(handle: str) -> ProfileResponse:
    async with httpx.AsyncClient(timeout=10.0) as client:
        url = f"{BASE_URL}/user.info"
        try:
            response = await client.get(
                url,
                params={"handles": handle},
            )
        except httpx.TimeoutException as exc:
            raise PlatformTimeoutError(
                platform=PLATFORM,
                message="Codeforces request timed out",
            ) from exc
        except httpx.RequestError as exc:
            raise PlatformUnavailableError(
                platform=PLATFORM,
                message="Platform is currently unavailable try later",
            ) from exc

        if response.status_code == 429:
            raise PlatformRateLimitError(
                PLATFORM,
                "Codeforces API rate limit exceeded",
            )

        if response.is_server_error:
            raise PlatformUnavailableError(
                PLATFORM,
                "Codeforces is temporarily unavailable",
            )

        try:
            data = response.json()
        except ValueError as exc:
            raise PlatformResponseError(
                platform=PLATFORM,
                message="JSON response from the platform is invalid",
            ) from exc

        if not isinstance(data, dict):
            raise PlatformResponseError(
                platform=PLATFORM,
                message="JSON response from the platform is not a dictionary",
            )

        if data.get("status") == "FAILED":
            comment = str(data.get("comment", "")).lower().strip()

            if "call limit exceeded" in comment:
                raise PlatformRateLimitError(
                    PLATFORM,
                    "Codeforces API reached its call limit",
                )

            elif "user with handle" in comment and "not found" in comment:
                raise ProfileNotFoundError(
                    PLATFORM,
                    "Profile not found",
                )

            else:
                raise PlatformResponseError(
                    PLATFORM,
                    "Codeforces API request failed",
                )

        if not response.is_success:
            raise PlatformResponseError(
                PLATFORM,
                "Codeforces returned an unsuccessful HTTP response",
            )

        result = data.get("result")
        if (
            data.get("status") != "OK"
            or not isinstance(result, list)
            or not result
            or not isinstance(result[0], dict)
        ):
            raise PlatformResponseError(
                PLATFORM,
                f"Invalid response from {PLATFORM}",
            )

        user = result[0]
        username = user.get("handle")

        if not isinstance(username, str) or not username.strip():
            raise PlatformResponseError(
                PLATFORM,
                "Invalid or missing profile handle",
            )
        try:
            return ProfileResponse(
                platform=PLATFORM,
                username=username,
                rating=user.get("rating"),
                max_rating=user.get("maxRating"),
                rank=user.get("rank"),
                max_rank=user.get("maxRank"),
                avatar_url=user.get("avatar"),
                country=user.get("country"),
                organization=user.get("organization"),
                contribution=user.get("contribution"),
            )
        except ValidationError as exc:
            raise PlatformResponseError(
                PLATFORM, f"Validation error due to incorrect response from {PLATFORM}"
            ) from exc
