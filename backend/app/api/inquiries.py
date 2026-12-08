
from fastapi import APIRouter, HTTPException

from app.schemas.inquiry import InquiryRequest
from app.schemas.inquiry_status import InquiryStatusUpdate

from app.workflow.orchestrator import (
    process_customer_inquiry,
    AIAnalysisError,
    DatabaseSaveError
)

from app.database.database import (
    get_all_inquiries,
    get_inquiry_by_id,
    update_inquiry_status,
    delete_inquiry
)


router = APIRouter(
    prefix="/inquiries",
    tags=["Customer Inquiries"]
)


# CREATE: Process inquiry using the workflow orchestrator
@router.post("/")
def create_customer_inquiry(inquiry: InquiryRequest):

    try:

        return process_customer_inquiry(
            customer_name=inquiry.customer_name,
            email=inquiry.email,
            message=inquiry.message
        )

    except AIAnalysisError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    except DatabaseSaveError as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# READ: Retrieve all inquiries
@router.get("/")
def read_all_inquiries():

    inquiries = get_all_inquiries()

    return {
        "status": "success",
        "total": len(inquiries),
        "inquiries": inquiries
    }


# READ: Retrieve one inquiry
@router.get("/{inquiry_id}")
def read_inquiry(inquiry_id: int):

    inquiry = get_inquiry_by_id(inquiry_id)

    if inquiry is None:

        raise HTTPException(
            status_code=404,
            detail="Inquiry not found"
        )

    return {
        "status": "success",
        "inquiry": inquiry
    }


# UPDATE: Change inquiry status
@router.put("/{inquiry_id}/status")
def change_inquiry_status(
    inquiry_id: int,
    update_data: InquiryStatusUpdate
):

    try:

        updated_record = update_inquiry_status(
            inquiry_id,
            update_data.status
        )

        if updated_record is None:

            raise HTTPException(
                status_code=404,
                detail="Inquiry not found"
            )

        return {
            "status": "success",
            "message": "Inquiry status updated successfully!",
            "inquiry": updated_record
        }

    except ValueError as error:

        raise HTTPException(
            status_code=422,
            detail=str(error)
        )


# DELETE: Remove an inquiry
@router.delete("/{inquiry_id}")
def remove_inquiry(inquiry_id: int):

    deleted = delete_inquiry(inquiry_id)

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Inquiry not found"
        )

    return {
        "status": "success",
        "message": f"Inquiry {inquiry_id} deleted successfully!"
    }
