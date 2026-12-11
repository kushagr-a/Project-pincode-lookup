from fastapi import FastAPI

app = FastAPI(
    title = "Pincode Lookup API",
    description = "This API allows you to look up information about Indian pincodes.",
    version = "1.0.0",
)

@app.get("/healthz")
def health_check():
    """
    Health check endpoint to verify that the API is running.
    """
    return {
        "message": "All good! The API is up and running.",
        "status": "healthy"
    }