
import sqlite3
from pathlib import Path


# Database file location
DB_PATH = Path(__file__).resolve().parent / "inquiries.db"


# Allowed CRM statuses
ALLOWED_STATUSES = ["New", "In Progress", "Resolved"]


# Create a database connection
def get_connection():

    connection = sqlite3.connect(DB_PATH)

    # Return database records like dictionaries
    connection.row_factory = sqlite3.Row

    return connection


# Create the inquiries table
def initialize_database():

    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS inquiries (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                customer_name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,

                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                suggested_response TEXT NOT NULL,

                status TEXT NOT NULL DEFAULT 'New'
                    CHECK(status IN ('New', 'In Progress', 'Resolved')),

                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP

            )
        """)

        connection.commit()

    finally:
        connection.close()


# CREATE: Save a new customer inquiry
def create_inquiry(
    customer_name,
    email,
    message,
    category,
    priority,
    suggested_response
):

    connection = get_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO inquiries (
                customer_name,
                email,
                message,
                category,
                priority,
                suggested_response
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            customer_name,
            email,
            message,
            category,
            priority,
            suggested_response
        ))

        connection.commit()

        inquiry_id = cursor.lastrowid

        row = connection.execute(
            "SELECT * FROM inquiries WHERE id = ?",
            (inquiry_id,)
        ).fetchone()

        return dict(row)

    finally:
        connection.close()


# READ: Retrieve all customer inquiries
def get_all_inquiries():

    connection = get_connection()

    try:
        rows = connection.execute("""
            SELECT * FROM inquiries
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()


# READ: Retrieve one inquiry using its ID
def get_inquiry_by_id(inquiry_id):

    connection = get_connection()

    try:
        row = connection.execute("""
            SELECT * FROM inquiries
            WHERE id = ?
        """, (inquiry_id,)).fetchone()

        return dict(row) if row else None

    finally:
        connection.close()


# UPDATE: Change an inquiry's status
def update_inquiry_status(inquiry_id, status):

    if status not in ALLOWED_STATUSES:
        raise ValueError("Invalid inquiry status")

    connection = get_connection()

    try:
        cursor = connection.execute("""
            UPDATE inquiries
            SET status = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (status, inquiry_id))

        connection.commit()

        if cursor.rowcount == 0:
            return None

        row = connection.execute("""
            SELECT * FROM inquiries
            WHERE id = ?
        """, (inquiry_id,)).fetchone()

        return dict(row)

    finally:
        connection.close()


# DELETE: Remove an inquiry using its ID
def delete_inquiry(inquiry_id):

    connection = get_connection()

    try:
        cursor = connection.execute("""
            DELETE FROM inquiries
            WHERE id = ?
        """, (inquiry_id,))

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()
