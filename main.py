from fastapi import FastAPI
from exceptions import (
    InvalidPinCodeError,
    PinCodeNotFoundError,
    pincode_not_found_handler,
    invalid_pincode_handler
)
from data import pincode_db
from models import (locationResponse, BulkResponse, BulkRequest)

app = FastAPI(
    title = "Pincode Lookup API",
    description = "This API allows you to look up information about Indian pincodes.",
    version = "1.0.0",
)

# Register custom exception handlers
app.add_exception_handler(PinCodeNotFoundError, pincode_not_found_handler)
app.add_exception_handler(InvalidPinCodeError, invalid_pincode_handler)

@app.get("/healthz")
def health_check():
    """
    Health check endpoint to verify that the API is running.
    """
    return {
        "message": "All good! The API is up and running.",
        "status": "healthy"
    }

@app.get("/pincode/{pincode}", response_model=locationResponse)
def lookup_pincode(pincode:str):
    """
    Get location information for a specific pincode.
    """
    if len(pincode) != 6 or not pincode.isdigit():
        raise InvalidPinCodeError(pincode, "Pincode must be exactly 6 digits")
    
    if pincode not in pincode_db:
        raise PinCodeNotFoundError(pincode)
    
    return pincode_db[pincode]


@app.post("/pincode/bulk", response_model=BulkResponse)
def bulk_lookup(request: BulkRequest):
    """
    Get location information for multiple pincodes in a single request.
    """
    found_results = []
    missing_pincodes = []

    for pincode in request.pincodes:
        if len(pincode) != 6 or not pincode.isdigit():
            raise InvalidPinCodeError(pincode, "Pincode must be exactly 6 digits")
        
        if pincode in pincode_db:
            found_results.append(pincode_db[pincode])
        else:
            missing_pincodes.append(pincode)

    return BulkResponse(
        found=len(found_results),
        not_found=len(missing_pincodes),
        results=found_results,
        missing=missing_pincodes
    )