from fastapi import FastAPI

from .routes import generate_router


app = FastAPI(title="AI Orchestrator API")
app.include_router(generate_router)

