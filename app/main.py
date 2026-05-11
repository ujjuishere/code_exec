from fastapi import FastAPI
from app.routes.execute import router as execute_router

app = FastAPI(
    title="Code Execution Engine"
)

app.include_router(execute_router)

@app.get("/")
def home():
    return {
        "message": "Server running"
    }