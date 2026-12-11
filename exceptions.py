from fastapi.responses import JSONResponse
from fastapi import Request

# we design cunstom exception classes to handle specific error scenarios in our API.
class PinCodeNotFoundError(Exception):
    def __init__(self, pincode: str):
        self.pincode = pincode

class InvalidPinCodeError(Exception):
    def __init__(self, pincode: str, reason: str = "Invalid pincode format"):
        self.pincode = pincode
        self.reason = reason


# custom handller

async def pincode_not_found_handler(request: Request, exc: PinCodeNotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            "error": "PinCode_Not_Found_Error",
            "message": f"Pincode '{exc.pincode}' not found.",
            "pincode": exc.pincode
        }
    )

async def invalid_pincode_handler(request: Request, exc: InvalidPinCodeError):
    return JSONResponse(
        status_code=400,
        content={
            "error": "Invalid_PinCode_Error",
            "message": f"Pincode '{exc.pincode}' is invalid: {exc.reason}",
            "pincode": exc.pincode
        }
    )