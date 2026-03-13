from pydantic import BaseModel, Field, validator
from typing import List, Optional


class Metric(BaseModel):
    name: str
    value: str


class BriefingCreate(BaseModel):
    companyName: str
    ticker: str
    sector: Optional[str]
    analystName: Optional[str]
    summary: str
    recommendation: str
    keyPoints: List[str]
    risks: List[str]
    metrics: Optional[List[Metric]]

    @validator("ticker")
    def normalize_ticker(cls, v):
        return v.upper()

    @validator("keyPoints")
    def validate_key_points(cls, v):
        if len(v) < 2:
            raise ValueError("At least 2 key points required")
        return v

    @validator("risks")
    def validate_risks(cls, v):
        if len(v) < 1:
            raise ValueError("At least 1 risk required")
        return v

    @validator("metrics")
    def validate_metrics_unique(cls, v):
        if not v:
            return v
        names = [m.name for m in v]
        if len(names) != len(set(names)):
            raise ValueError("Metric names must be unique")
        return v