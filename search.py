from fastapi import APIRouter

router = APIRouter()

@router.get("/search")
async def search_files(query: str):
    return {
        "query": query,
        "message": "Search functionality working"
    }