from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class Question(BaseModel):
    question: str

@router.post("/ask")
def ask_guru(data: Question):
    return {
        "answer": f"Guru says:{data.question}"
    }