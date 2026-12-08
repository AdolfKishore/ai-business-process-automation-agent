
# System Architecture

## 1. Architecture Overview

The application follows a simple layered architecture.

- Frontend: HTML, CSS, and JavaScript.
- API layer: FastAPI endpoints.
- Validation layer: Pydantic schemas.
- Workflow layer: Coordinates the inquiry-processing steps.
- AI service: Uses Google Gemini to analyse inquiries.
- Database layer: Stores inquiry information in SQLite.
- Email service: Sends customer acknowledgement and internal support notifications.

## 2. Workflow Diagram

```mermaid
flowchart TD
    A["Customer submits inquiry"] --> B["Frontend: HTML, CSS, JavaScript"]
    B --> C["FastAPI API"]
    C --> D["Pydantic validation"]
    D --> E["Workflow orchestrator"]
    E --> F["Gemini AI service"]
    F --> G["Category, priority and suggested response"]
    G --> E
    E --> H["SQLite database"]
    E --> I["Email service"]
    I --> J["Customer acknowledgement"]
    I --> K["Internal support notification"]
    H --> L["Support dashboard"]
    L --> M["View, search and filter inquiries"]
    L --> N["Update status or delete"]
    M --> C
    N --> C
    C --> H
```

## 3. Inquiry Processing

When a customer submits a form:

1. The frontend sends the customer details as JSON.
2. FastAPI receives the HTTP request.
3. Pydantic checks the submitted information.
4. The workflow orchestrator coordinates processing.
5. The Gemini service analyses the customer message.
6. The analysis is returned in the required structured format.
7. The inquiry is saved in SQLite.
8. The email service attempts the configured notifications.
9. The support team reviews the inquiry in the dashboard.

## 4. Human Review

The AI-generated suggested response is displayed to the support team.

The support team can review the suggestion and manage the inquiry status.

The current prototype does not automatically send the AI-generated support answer to the customer.

## 5. Data Management

SQLite stores customer details, original inquiry messages, AI analysis, status, and timestamps.

FastAPI provides endpoints to create, retrieve, update the status of, and delete inquiry records.
```

**Why document this separately?** It gives you a clean architecture reference for your seminar. You can explain the system from left to right without getting lost in individual code files.

## Part 4: Prepare testing evidence

Create another file:

```text
docs/testing.md
```

Paste this testing checklist:

<CodeBlock language="markdown" editable>
# Testing and Validation Report

## 1. API Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Welcome endpoint | Frontend page loads | To record |
| Health endpoint | Application health response | To record |
| Valid inquiry | Inquiry is processed | To record |
| Invalid inquiry | Validation error is returned | To record |
| Retrieve inquiries | Inquiry records are returned | To record |
| Retrieve one inquiry | Requested record is returned | To record |
| Update status | Database record is updated | To record |
| Delete inquiry | Selected record is deleted | To record |

## 2. AI Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Gemini connection | Successful API response | To record |
| Technical support inquiry | Relevant category and priority | To record |
| Sales inquiry | Relevant category and priority | To record |
| Billing inquiry | Relevant category and priority | To record |
| Suggested response | Relevant response is generated | To record |

## 3. Database Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Create inquiry | Record is stored | To record |
| Retrieve records | Stored records are returned | To record |
| Update status | Updated status is persisted | To record |
| Delete inquiry | Record is removed | To record |
| Restart application | Existing records remain | To record |

## 4. Email Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Customer acknowledgement | Email delivery attempted | To record |
| Support notification | Email delivery attempted | To record |
| High-priority inquiry | High-priority notification subject | To record |
| Email disabled | Application can process inquiry without sending | To record |

## 5. Frontend Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Load frontend | Application interface appears | To record |
| Submit inquiry | Inquiry is processed | To record |
| Dashboard refresh | Latest records appear | To record |
| Search | Matching records appear | To record |
| Status filter | Selected records appear | To record |
| Status dropdown | Database status changes | To record |
| Delete button | Selected record is removed | To record |
| Statistics | Counts match stored records | To record |

## 6. Final Testing Notes

Record the test date, environment, screenshots, and any issues encountered.

Do not mark a test as passed unless you have actually performed it.
