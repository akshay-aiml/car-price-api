from pydantic import BaseModel, Field
from enum import Enum


class FuelType(str, Enum):
    Petrol = "Petrol"
    Diesel = "Diesel"
    Cng = "CNG"


class SellerType(str, Enum):
    Dealer = "Dealer"
    Individual = "Individual"


class TransmissionType(str, Enum):
    Manual = "Manual"
    Automatic = "Automatic"


class CarFeatures(BaseModel):
    Car_Name: str = Field(
        ...,
        min_length=3,
        max_length=20,
        description="Name of the car",
        examples=["Punch"]
    )

    Year: int = Field(
        ...,
        description="Manufacturing year of the car",
        examples=[2020]
    )

    Present_Price: float = Field(
        ...,
        description="Present price of the car (in lakhs)",
        examples=[5.59]
    )

    Kms_driven: int = Field(
        ...,
        description="Kilometers driven",
        examples=[27000]
    )

    Fuel_Type: FuelType
    Seller_Type: SellerType
    Transmission: TransmissionType

    Owner: int = Field(
        ...,
        ge=0,
        le=3,
        description="Number of previous owners (0-3)",
        examples=[1]
    )


class PredictionResponse(BaseModel):
    prediction: float
