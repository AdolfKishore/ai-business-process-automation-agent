
from typing import Literal
from pydantic import BaseModel


class InquiryStatusUpdate(BaseModel):

    status: Literal[
        "New",
        "In Progress",
        "Resolved"
    ]
