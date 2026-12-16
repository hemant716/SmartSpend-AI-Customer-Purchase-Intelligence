
from typing import Dict

from pydantic import BaseModel, Field


class CustomerFeatures(BaseModel):
    features: Dict[str, float]


class RFMInput(BaseModel):
    recency: float = Field(ge=0)
    frequency: float = Field(gt=0)
    monetary: float = Field(ge=0)


class RepeatPurchaseResponse(BaseModel):
    purchase_probability: float
    prediction: int
    decision: str


class RevenueResponse(BaseModel):
    predicted_revenue_90d: float
    currency: str = "GBP"


class SegmentationResponse(BaseModel):
    cluster: int
    recency: float
    frequency: float
    monetary: float


