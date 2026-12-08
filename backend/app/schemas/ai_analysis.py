
from typing import Literal
from pydantic import BaseModel, Field


class InquiryAnalysis(BaseModel):

    category: Literal[
        "Technical Support",
        "Sales",
        "Billing",
        "General Inquiry"
    ] = Field(description="Category of the customer inquiry")

    priority: Literal[
        "Low",
        "Medium",
        "High"
    ] = Field(description="Urgency level of the inquiry")

    suggested_response: str = Field(
        description="A professional and helpful response to the customer"
    )
