from fastapi import FastAPI, Request
import uvicorn

app = FastAPI(
    title = "Swiggy order service",
    description = "This is a sample order service for Swiggy",
    version = "1.0.0",
    docs_url = "/docs",
    redoc_url = "/redoc",
    openapi_url = "/openapi.json"
)



@app.get("/")
def read_root():
    """Read the root endpoint - Health check endpoint"""
    return {
        "message": "Order service is running", "status": "healthy"
        }


@app.get("/orders")
def list_orders():
    """List recent orders"""
    return {
        "orders": [
            {"id": 1, "item": "butter chicken", "status": "delivered"},
             {"id": 2, "item": "masala idlis", "status": "preparing"},
              {"id": 3, "item": "sandwich", "status": "delivered"},
        ]
    }


@app.get("/orders/status")
def order_status():
    """get order status"""
    return {
        "total_today": 2_340_23,
        "top_city": "Hyderabad"
    }


@app.get("/debug/request-info")
async def request_info(request: Request):
    """Inspect raw request information"""
    return {
        "method": request.method,
        "url": str(request.url),
        "headers": dict(request.headers),
        "query_params": dict(request.query_params),
        "path_params": request.path_params,
    }


if __name__ == "__main__":
    uvicorn.run("01-fastapi-foundation:app", host="0.0.0.0", port=8000, reload=True)