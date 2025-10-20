from fastapi import FastAPI

from .routers import router as tasks_router


app = FastAPI(title="Tasks API", version="1.0.0")


@app.get("/health")
def healthcheck():
    return {"status": "ok"}


app.include_router(tasks_router)


