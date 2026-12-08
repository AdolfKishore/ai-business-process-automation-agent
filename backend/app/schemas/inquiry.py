
from pydantic import BaseModel, Field


class InquiryRequest(BaseModel):
    customer_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: str = Field(
        min_length=5,
        max_length=150
    )

    message: str = Field(
        min_length=10,
        max_length=2000
    )
