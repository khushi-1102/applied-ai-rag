from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health():
    return {
        "status": "healthy",
        "message": "Applied AI Assignment API is running successfully"
    }