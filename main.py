from fastapi import FastAPI
from routes.games.main import router as games

app = FastAPI()

app.include_router(games, prefix="/api/v1/games", tags=["games"])

@app.get("/")
def home():
    return {"Welcome to the Video Game REST API in Python! 🌏"}
