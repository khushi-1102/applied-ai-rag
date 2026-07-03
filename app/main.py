from fastapi import FastAPI

from app.routes.health import router as health_router
from app.routes.query import router as query_router

app = FastAPI(
    title="Applied AI/ML Assignment",
    version="1.0.0",
    description="Production Ready Cost Efficient RAG API"
)

app.include_router(health_router)
app.include_router(query_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to the Applied AI/ML Assignment API"
    }