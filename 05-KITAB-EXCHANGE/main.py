from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_tables
from routes.book import router as books_router
from routes.user import router as users_router

@asynccontextmanager
async def lifespan(FastAPI):
    """starting the app..."""
    print("Starting up...")
    create_tables() 
    print("Database Tables created successfully.")
    yield
    # Perform shutdown tasks here
    """shutting down the app..."""
    
app = FastAPI(
    title="Kitaab exchange API",
    description="FastAPI server for kitaab exchange at college level",
    version="0.0.1",
    lifespan=lifespan
)

app.include_router(books_router)
app.include_router(users_router)
