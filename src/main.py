from fastapi import FastAPI
from .routes import router

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A REST API for tracking expenses efficiently.",
    version="1.0.0"
)

app.include_router(router)

@app.get("/", tags=["Health"])
def health_check():
    return {"status": "healthy", "message": "Expense Tracker API is running"}
