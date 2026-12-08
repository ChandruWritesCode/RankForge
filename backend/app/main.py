from fastapi import FastAPI

from app.api.v1.router import router

app = FastAPI(
    title="RankForge API",
    version="0.1.0",
    description="Platform to track your overall competitive programming journey",
)

app.include_router(router)
