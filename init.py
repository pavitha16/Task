from fastapi import FastAPI
from backend.routers.contracts import router as contracts_router

app = FastAPI(title="Contract Processing API")

app.include_router(contracts_router)

@app.get("/")
async def root():
    return {"message": "Contract Processing API is running"}
