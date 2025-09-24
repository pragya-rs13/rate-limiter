from fastapi import APIRouter

router = APIRouter()

@router.get("/endpoint")
async def limited_endpoint():
    return {"endpoint": "Not Limited"}