from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    features: list[float] = Field(min_length=1, description="Input feature vector")


class PredictResponse(BaseModel):
    prediction: float