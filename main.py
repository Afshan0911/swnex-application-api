
from pathlib import Path
import json
from threading import Lock
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field, ConfigDict

DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "applications.json"
)

LOCK = Lock()

VALID_ROLES = {"owner", "agent", "requester"}
VALID_STATUSES = {"pending", "open", "closed"}
VALID_REVIEWER_ROLES = {"recruiter", "viewer"}


def load_records():
    with LOCK:
        if not DATA_FILE.exists():
            return []
        return json.loads(
            DATA_FILE.read_text(encoding="utf-8")
        )


def save_records(records):
    with LOCK:
        DATA_FILE.write_text(
            json.dumps(records, indent=2),
            encoding="utf-8"
        )


class ApplicationCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    application_id: str = Field(min_length=1)
    role: str
    status: str = "pending"
    submitted_date: str = Field(min_length=1)
    reviewer_role: str


class StatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: str


app = FastAPI(
    title="Recruitment Application API",
    version="1.0.0",
    description="Application management API"
)


@app.get("/health")
def health():
    return {"status": "ok"}


# CREATE APPLICATION
@app.post("/applications", status_code=201)
def create_application(payload: ApplicationCreate):

    data = payload.model_dump()

    if data["role"] not in VALID_ROLES:
        raise HTTPException(
            status_code=422,
            detail="Invalid role"
        )

    if data["status"] not in VALID_STATUSES:
        raise HTTPException(
            status_code=422,
            detail="Invalid status"
        )

    if data["reviewer_role"] not in VALID_REVIEWER_ROLES:
        raise HTTPException(
            status_code=422,
            detail="Invalid reviewer role"
        )

    records = load_records()

    if any(
        r["application_id"] == data["application_id"]
        for r in records
    ):
        raise HTTPException(
            status_code=409,
            detail="Application ID already exists"
        )

    records.append(data)
    save_records(records)

    return data


# LIST APPLICATIONS
@app.get("/applications")
def list_applications(
    status: Optional[str] = Query(default=None)
):

    records = load_records()

    if status is not None:

        if status not in VALID_STATUSES:
            raise HTTPException(
                status_code=422,
                detail="Invalid status filter"
            )

        records = [
            r for r in records
            if r["status"] == status
        ]

    return {
        "count": len(records),
        "items": records
    }


# GET SINGLE APPLICATION
@app.get("/applications/{application_id}")
def get_application(application_id: str):

    records = load_records()

    record = next(
        (
            r for r in records
            if r["application_id"] == application_id
        ),
        None
    )

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    return record


# UPDATE APPLICATION STATUS
@app.patch("/applications/{application_id}/status")
def update_status(
    application_id: str,
    payload: StatusUpdate
):

    if payload.status not in VALID_STATUSES:
        raise HTTPException(
            status_code=422,
            detail="Invalid status"
        )

    records = load_records()

    for record in records:

        if record["application_id"] == application_id:

            record["status"] = payload.status
            save_records(records)

            return record

    raise HTTPException(
        status_code=404,
        detail="Application not found"
    )
