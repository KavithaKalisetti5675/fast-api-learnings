from fastapi import FastAPI

app = FastAPI(
    title="Pincode Lookup API",
    description="API service to lookup details based on Indian Pincode",
    version="1.0.0"
)

@app.get("/")
def root():
    return {'message': 'Welcome to the Pincode Lookup API!'}