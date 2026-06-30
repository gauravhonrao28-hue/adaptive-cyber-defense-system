from fastapi import FastAPI

from database.statistics import (
    get_stats
)

app = FastAPI()

@app.get("/stats")
def stats():

    return get_stats()

@app.get("/health")
def health():

    return {

        "status": "running"

    }