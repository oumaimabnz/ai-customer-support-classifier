
from pydantic import BaseModel, Field


class ClassificationRequest(BaseModel):
    message: str = Field(
        min_length=1,
        description="The customer support message to classify"
    )


class ClassificationResponse(BaseModel):
    category: str
