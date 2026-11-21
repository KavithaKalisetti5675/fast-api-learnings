from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import create_tables
from routes.orders import router as orders_route
from routes.stats import router as stats_route

@asynccontextmanager
async def lifespan(app: FastAPI):
    """starting the app..."""
    print("Starting up...")
    create_tables() 
    print("Database Tables created successfully.")
    yield
    # Perform shutdown tasks here
    """shutting down the app..."""

app = FastAPI(
    title="Dabbewala Delivery API",
    description="API for managing dabbawala deliveries and tracking order",
    version="0.0.0",
    lifespan=lifespan
)

app.include_router(orders_route)
app.include_router(stats_route)

@app.get("/")
def main():
    return {"message": "Welcome to the Dabbe Wala API!"}

