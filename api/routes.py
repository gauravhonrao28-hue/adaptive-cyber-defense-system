from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.statistics import (
    get_stats
)

app = FastAPI()

# Enable CORS for frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/stats")
def stats():

    return get_stats()

@app.get("/health")
def health():

    return {

        "status": "running"

    }