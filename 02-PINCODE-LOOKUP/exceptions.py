from fastapi.responses import JSONResponse
from fastapi import Request

class PincodeNotFoundError(Exception):
    def __init__(self, pincode: str):
        self.pincode = pincode

class InvalidPincodeError(Exception):
    def __init__(self, pincode: str, reason: str = "Invalid pincode format"):
        self.pincode = pincode
        self.reason = reason

#custom handlers 
async def handle_pincode_not_found_error(request: Request, exc: Exception):
    if not isinstance (exc, PincodeNotFoundError):
        raise exc
    
    return JSONResponse(
        status_code=404,
        content = {
            "error": "Pincode not found",
            "pincode": exc.pincode,
            "message": f"The pincode '{exc.pincode}' was not found in the database."
        }
    )

async def handle_invalid_pincode_error(request: Request, exc: Exception):
    if not isinstance (exc, InvalidPincodeError):
        raise exc
    
    return JSONResponse(
        status_code=400,
        content = {
            "error": "Invalid pincode",
            "pincode": exc.pincode,
            "message": f"The pincode '{exc.pincode}' is invalid. {exc.reason}"
        }
    )
