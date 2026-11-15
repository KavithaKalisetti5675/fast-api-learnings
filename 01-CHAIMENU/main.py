from fastapi import FastAPI, Query, HTTPException
from typing import cast
from models import MenuResponse, MenuItem
from data import menu_items


app = FastAPI(
    title = "Chai point menu API service",
    description = "Read only menu API service for kiosk and mobile app",
    version = "1.0.0"
)

@app.get("/")
def read_root():
    """Read the root endpoint - Health check endpoint"""
    return {"message": "Chai point menu API service is running", "status": "healthy"}


@app.get("/menu", response_model=MenuResponse)
def get_menu(category: str | None = Query(None, description="Filter menu items by category (chai or tea)")):
    """Get the menu items, optionally filtered by category"""
    if category:
        filtered = [item for item in menu_items if item["category"] == category.lower() ]
        if not filtered:
            raise HTTPException(status_code=404, detail=f"no item found for category: {category}")
        return MenuResponse(count=len(filtered), items=cast(list[MenuItem], filtered))

    return MenuResponse(count=len(menu_items), items=cast(list[MenuItem], menu_items))


    
@app.get("/menu/{id}", response_model=MenuItem)
def get_menu_item(id: int):
    """Get a specific menu item by its ID"""
    item = [item for item in menu_items if item["id"] == id]
    if not item :
       raise HTTPException(status_code=404, detail=f"no item found for id: {id}")
    return item