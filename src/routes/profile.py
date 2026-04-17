from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def profile_home():
    return {"message": "Profile API working ✅"}