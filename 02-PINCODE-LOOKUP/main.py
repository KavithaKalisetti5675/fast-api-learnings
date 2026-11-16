from fastapi import FastAPI
from exceptions import (
    PincodeNotFoundError, 
    InvalidPincodeError, 
    handle_pincode_not_found_error, 
    handle_invalid_pincode_error
)
from models import LocationResponse, BulkResponse, BulkRequest
from data import pincode_db


app = FastAPI(
    title="Pincode Lookup API",
    description="API service to lookup details based on Indian Pincode",
    version="1.0.0"
)


#register custom exception handlers
app.add_exception_handler(PincodeNotFoundError, handle_pincode_not_found_error)
app.add_exception_handler(InvalidPincodeError, handle_invalid_pincode_error)


@app.get("/")
def root():
    return {'message': 'Welcome to the Pincode Lookup API!'}


@app.get("/pincode/{pincode}", response_model=LocationResponse)
def get_location(pincode: str):
    if not pincode.isdigit() or len(pincode)!=6:
        raise InvalidPincodeError(pincode, "Pincode must be a 6-digit number.")

    if pincode not in pincode_db:
        raise PincodeNotFoundError(pincode)
    
    return pincode_db[pincode]


@app.post("/pincode", response_model=BulkResponse)
def bulk_lookup(request: BulkRequest):
    results = []
    found_count = 0
    not_found_count = 0
    missing_pincodes = []

    for pincode in request.pincodes:
        if pincode in pincode_db:
            results.append(pincode_db[pincode])
            found_count += 1
        else:
            not_found_count += 1
            missing_pincodes.append(pincode)

    return BulkResponse(
        results=results,
        found_count=found_count,
        not_found_count=not_found_count,
        missing_pincodes=missing_pincodes
    )
