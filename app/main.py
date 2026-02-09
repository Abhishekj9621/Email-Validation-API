from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Email Validation API")

app.include_router(router)
