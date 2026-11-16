from pydantic import BaseModel, field_validator

class PincodeRequest(BaseModel):
    pincode: str

    @field_validator("pincode")
    @classmethod
    def validate_pincode(cls, value):
        if not value.isdigit() or len(value)!= 6:
            raise ValueError("Pincode must be a 6-digit number.")
        return value

class LocationResponse(BaseModel):
    city: str
    state: str
    country: str
    pincode: str


class BulkRequest(BaseModel):
    pincodes: list[str]

    @field_validator("pincodes")
    @classmethod
    def validate_bulk_pincodes(cls, values):
        if len(values) == 0:
            raise ValueError("Pincodes list cannot be empty.")
        if len(values)> 10:
            raise ValueError("You can only lookup a maximum of 10 pincodes at a time.")
        for pincode in values:
            if not pincode.isdigit() or len(pincode)!= 6:
                raise ValueError(f"Pincode '{pincode}' is invalid. Each pincode must be a 6-digit number.")
        return values


class BulkResponse(BaseModel):
    results: list[LocationResponse]
    status: str = "success"
    found_count: int
    not_found_count: int
    missing_pincodes: list[str] = []
    