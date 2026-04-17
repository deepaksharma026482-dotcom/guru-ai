from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from src.routes import guru_ji

app = FastAPI()

# ✅ IMPORTANT (HTML serve करने के लिए)
app.mount("/static", StaticFiles(directory="src/static"), name="static")

# API route
app.include_router(guru_ji.router, prefix="/api/guru-ji")

@app.get("/")
def home():
    return {"message": "Guru Ji API Running 🚀"}