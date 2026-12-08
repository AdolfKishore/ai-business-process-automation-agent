
# AI Business Process Automation Agent

An AI-powered customer inquiry management system that automates repetitive business operations using FastAPI, Google Gemini, SQLite, and email notifications.

## 1. Project Overview

The AI Business Process Automation Agent is designed to simplify customer inquiry management.

When a customer submits an inquiry, the application validates the information, analyses the message using Google Gemini, identifies its category and priority, generates a suggested response, stores the results in an SQLite database, and sends email notifications.

The support team can then review and manage inquiries through a web-based dashboard.

## 2. Project Objectives

- Automate repetitive customer inquiry processing.
- Use AI to classify customer inquiries.
- Identify inquiry priority.
- Generate suggested responses using Gemini.
- Store and manage inquiry records.
- Notify the support team through email.
- Provide a dashboard for inquiry management.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend API framework |
| Pydantic | Input validation and data schemas |
| Google Gemini API | AI-powered inquiry analysis |
| SQLite | Database for storing inquiries |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend interactions and API communication |
| SMTP | Email notifications |
| Uvicorn | Local application server |

## 4. System Workflow

1. Customer submits an inquiry through the web interface.
2. FastAPI receives the request.
3. Pydantic validates the customer information.
4. Gemini analyses the inquiry.
5. The AI identifies the inquiry category and priority.
6. Gemini generates a suggested response.
7. The inquiry and analysis are saved in SQLite.
8. The email service sends a customer acknowledgement and an internal support notification, when email is enabled.
9. The support team reviews the inquiry through the dashboard.
10. The support team can update the inquiry status or delete the record.

## 5. AI Analysis

The system uses Google Gemini to analyse customer messages.

The analysis includes:

- Category: Technical Support, Sales, Billing, or General Inquiry.
- Priority: Low, Medium, or High.
- Suggested response: An AI-generated response for support-team review.

The suggested response is intended for human review. The customer receives an acknowledgement email, not an automatically dispatched AI-generated support answer.

## 6. Database

The project uses SQLite to store inquiry information.

The inquiries table contains:

- id
- customer_name
- email
- message
- category
- priority
- suggested_response
- status
- created_at
- updated_at

Supported inquiry statuses:

- New
- In Progress
- Resolved

## 7. Application Features

### Customer Interface
- Submit customer inquiries.
- Validate required form fields.
- Receive a submission confirmation.

### Support Dashboard
- View stored customer inquiries.
- View AI-generated category and priority.
- Review suggested responses.
- Search inquiries.
- Filter inquiries by status.
- Update inquiry status.
- Delete inquiry records.
- View inquiry statistics.

### Backend
- REST API endpoints.
- Input validation.
- Gemini AI integration.
- SQLite database operations.
- Email notification service.
- Workflow orchestration.

## 8. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Open the frontend application |
| GET | /health | Check application health |
| POST | /inquiries/ | Submit and process a customer inquiry |
| GET | /inquiries/ | Retrieve all inquiries |
| GET | /inquiries/{inquiry_id} | Retrieve one inquiry |
| PUT | /inquiries/{inquiry_id}/status | Update inquiry status |
| DELETE | /inquiries/{inquiry_id} | Delete an inquiry |

Interactive API documentation is available at `/docs` while the server is running.

## 9. Installation and Execution

### Prerequisites

- Python installed
- Visual Studio Code
- Google Gemini API key
- Internet connection for Gemini API access

### Step 1: Clone the repository

```bash
git clone https://github.com/AdolfKishore/ai-business-process-automation-agent.git
cd AI-Business-Process-Automation-Agent
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment on Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure environment variables

Create a `.env` file in the project root.

Add your own Gemini API key and email configuration. Refer to `.env.example` for the required variable names.

Never commit your actual `.env` file.

### Step 6: Start the application

Open the backend folder:

```bash
cd backend
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

### Step 7: Open the application

Frontend:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

## 10. Testing

The project includes separate tests for:

- Gemini API connectivity.
- SQLite database operations.
- Email delivery.

The application can also be tested through its web interface and FastAPI documentation.

## 11. Security and Limitations

- API credentials and email credentials are stored in environment variables.
- The `.env` file must not be uploaded to GitHub.
- SQL queries use parameterized values.
- The current prototype does not include administrator authentication.
- SQLite is used as a lightweight local database.
- Email delivery depends on valid SMTP configuration.
- AI-generated suggested responses should be reviewed by support personnel.

## 12. Future Enhancements

- Administrator authentication and role-based access.
- Integration with an external CRM.
- Webhook-based inquiry intake.
- Advanced analytics and reporting.
- Production database deployment.
- Human-approved customer response delivery.

## 13. Project Status

The seven-day prototype implementation covers the backend, AI analysis, database operations, email notifications, workflow orchestration, and web frontend.

Documentation, final validation, and presentation preparation are the final project activities.
