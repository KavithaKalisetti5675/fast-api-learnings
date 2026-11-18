from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_tables  
from routes.reviews import router as reviews_router


@asynccontextmanager
async def lifespan(app:FastAPI):
    # Perform startup tasks here
    print("Starting up...")
    create_tables() 
    print("Database Tables created successfully.")
    yield
    # Perform shutdown tasks here
    print("Shutting down the app...")


app = FastAPI(
    title="Rangmanch 1.0",
    description="Theatre review API",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(reviews_router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Rangmanch API"}