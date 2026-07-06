from __future__ import annotations

from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="AfterQuery Coding-Agent Task Authoring Demo",
    version="2.0.0",
    description="Demo FastAPI app used to author multi-file coding-agent evaluation tasks.",
)
app.include_router(router)
