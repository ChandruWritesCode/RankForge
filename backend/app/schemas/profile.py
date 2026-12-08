from pydantic import BaseModel, Field


class ProfileResponse(BaseModel):
    platform: str
    username: str = Field(min_length=1)
    rating: int | None = None
    max_rating: int | None = None
    rank: str | None = None
    max_rank: str | None = None
    avatar_url: str | None = None
    country: str | None = None
    organization: str | None = None
    contribution: int | None = None
