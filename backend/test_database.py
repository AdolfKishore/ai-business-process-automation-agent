
from app.database.database import (
    initialize_database,
    create_inquiry,
    get_all_inquiries,
    get_inquiry_by_id,
    update_inquiry_status,
    delete_inquiry
)


def main():

    # 1. Initialize the database
    initialize_database()
    print("Database initialized successfully!")

    # 2. CREATE: Add a test inquiry
    inquiry = create_inquiry(
        customer_name="Test Customer",
        email="test@example.com",
        message="My laptop is overheating.",
        category="Technical Support",
        priority="High",
        suggested_response="Our support team can help you."
    )

    inquiry_id = inquiry["id"]

    print("\nCREATE:")
    print(inquiry)

    # 3. READ: Retrieve all inquiries
    print("\nREAD ALL:")
    print(get_all_inquiries())

    # 4. READ: Retrieve one inquiry
    print("\nREAD ONE:")
    print(get_inquiry_by_id(inquiry_id))

    # 5. UPDATE: Change its status
    updated = update_inquiry_status(
        inquiry_id,
        "In Progress"
    )

    print("\nUPDATE:")
    print(updated)

    # 6. DELETE: Remove the test inquiry
    deleted = delete_inquiry(inquiry_id)

    print("\nDELETE:")
    print("Deleted successfully:", deleted)

    # 7. Confirm deletion
    print("\nVERIFY DELETION:")
    print(get_inquiry_by_id(inquiry_id))


if __name__ == "__main__":
    main()
