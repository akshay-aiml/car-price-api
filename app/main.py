from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from schema import CarFeatures, PredictionResponse
from model import predict_price, load_artifacts


app = FastAPI(
    title="Car Price Prediction API",
    version="1.0"
)

# ---------------------------
# CORS Middleware
# ---------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict later in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------
# Startup Event
# ---------------------------
@app.on_event("startup")
def startup_event():
    load_artifacts()


# ---------------------------
# Test Route
# ---------------------------
@app.get("/")
def test():
    return JSONResponse(
        status_code=200,
        content={"success": True, "message": "This is test route"}
    )


# ---------------------------
# Prediction Route
# ---------------------------
@app.post("/predict", response_model=PredictionResponse)
def predict(features: CarFeatures):
    price = predict_price(features.model_dump())
    return PredictionResponse(prediction=price)
