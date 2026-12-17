
# Recruitment Application API

## Project Overview

This project is developed as part of the Full Stack Development Internship – Task 02: Build Application API.

The objective is to build a REST API that allows users to create, view, retrieve, and update recruitment applications.

The application uses Python, FastAPI, and JSON for data storage.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- JSON
- Pytest
- HTTPX

## Project Structure

```text
application-api/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── data/
│   └── applications.json
│
├── tests/
│   └── test_api.py
│
├── requirements.txt
└── README.md
```

## Dataset Information

The project uses the provided synthetic practice dataset containing 24 application records.

The dataset includes the following fields:

| Field | Description |
|---|---|
| application_id | Unique application identifier |
| role | Applicant role |
| status | Application status |
| submitted_date | Submission date field |
| reviewer_role | Reviewer role |

All records are fictional practice data.

Note: The supplied submitted_date values are placeholders such as "Submitted Date 1". These values are preserved as provided.

## API Endpoints

### 1. Health Check

**Method:** GET

**Endpoint:**
`/health`

Checks whether the API is running.

### 2. Create Application

**Method:** POST

**Endpoint:**
`/applications`

Creates a new application record.

Example request:

```json
{
  "application_id": "APPLICATION-TEST-001",
  "role": "agent",
  "status": "pending",
  "submitted_date": "Test Date",
  "reviewer_role": "viewer"
}
```

Expected response: HTTP 201 Created.

### 3. List Applications

**Method:** GET

**Endpoint:**
`/applications`

Returns all application records.

Optional status filtering:

`/applications?status=pending`

### 4. Retrieve Single Application

**Method:** GET

**Endpoint:**
`/applications/{application_id}`

Returns an application using its unique ID.

Example:

`/applications/APPLICATION-0001`

### 5. Update Application Status

**Method:** PATCH

**Endpoint:**
`/applications/{application_id}/status`

Updates the status of an existing application.

Example request:

```json
{
  "status": "closed"
}
```

## Validation Rules

The API validates the following fields:

- Role must be owner, agent, or requester.
- Status must be pending, open, or closed.
- Reviewer role must be recruiter or viewer.
- Application ID must not be empty.
- Duplicate application IDs are not allowed.
- Required fields must be provided.

## Installation and Setup

### Step 1: Clone or download the project

Download the project repository to your computer.

### Step 2: Install dependencies

Open the terminal in the project directory.

Run:

```bash
pip install -r requirements.txt
```

### Step 3: Start the API server

Run:

```bash
uvicorn app.main:app --reload
```

### Step 4: Open API documentation

Visit:

http://127.0.0.1:8000/docs

The Swagger interface allows you to test all API endpoints.

## Testing

The project uses Pytest for API validation.

Run the following command:

```bash
pytest -v
```

### Test Cases

| Test ID | Test Case | Expected Result |
|---|---|---|
| T01 | Normal input | HTTP 201 |
| T02 | Missing input | HTTP 422 |
| T03 | Invalid status | HTTP 422 |
| T04 | List applications | HTTP 200 |
| T05 | Update application status | HTTP 200 |

### Test Results

All five automated test cases passed in the recorded test run.

## Error Handling

The API handles common errors:

- HTTP 404 – Application not found.
- HTTP 409 – Duplicate application ID.
- HTTP 422 – Invalid or missing input.

## Data Storage

Application records are stored in:

`data/applications.json`

The API reads and writes application records using Python's JSON module.

## Assumptions and Limitations

- The supplied dataset contains synthetic practice records.
- Original placeholder date values are preserved.
- JSON is used instead of a database.
- Authentication and authorization are not implemented.
- This project is intended for internship demonstration and local testing.

## Conclusion

The Recruitment Application API successfully implements application creation, listing, retrieval, and status updating.

Input validation and automated testing are included to demonstrate the functionality and reliability of the API.

## Author

Full Stack Development Internship

Task 02 – Build Application API
