"""IT Helpdesk Ticket System (FastAPI + SQLite)."""
import os
import sqlite3
from contextlib import closing
from typing import Literal, Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

DB = os.getenv("HELPDESK_DB", "helpdesk.db")
Priority = Literal["Low", "Medium", "High"]
Status = Literal["Open", "In Progress", "Resolved", "Closed"]
app = FastAPI(title="IT Helpdesk Ticket System")


def run(sql, args=()):
    with closing(sqlite3.connect(DB)) as con:
        con.row_factory = sqlite3.Row
        with con:
            cur = con.execute(sql, args)
            return [dict(r) for r in cur.fetchall()], cur.lastrowid


run("""CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    priority TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Open',
    assignee TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")


class NewTicket(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field("", max_length=1000)
    priority: Priority = "Medium"


class Update(BaseModel):
    status: Optional[Status] = None
    priority: Optional[Priority] = None
    assignee: Optional[str] = Field(None, max_length=50)


def get_one(ticket_id):
    rows, _ = run("SELECT * FROM tickets WHERE id=?", (ticket_id,))
    if not rows:
        raise HTTPException(404, "Ticket not found")
    return rows[0]


@app.get("/")
def home():
    return FileResponse(os.path.join(os.path.dirname(__file__), "static", "index.html"))


@app.post("/tickets", status_code=201)
def create_ticket(t: NewTicket):
    _, new_id = run("INSERT INTO tickets(title,description,priority) VALUES(?,?,?)",
                    (t.title, t.description, t.priority))
    return get_one(new_id)


@app.get("/tickets")
def list_tickets(status: Optional[Status] = None):
    if status:
        return run("SELECT * FROM tickets WHERE status=? ORDER BY id DESC", (status,))[0]
    return run("SELECT * FROM tickets ORDER BY id DESC")[0]


@app.patch("/tickets/{ticket_id}")
def update_ticket(ticket_id: int, change: Update):
    ticket = get_one(ticket_id)
    ticket.update(change.model_dump(exclude_none=True))
    run("UPDATE tickets SET status=?, priority=?, assignee=? WHERE id=?",
        (ticket["status"], ticket["priority"], ticket["assignee"], ticket_id))
    return ticket


@app.delete("/tickets/{ticket_id}", status_code=204)
def delete_ticket(ticket_id: int):
    get_one(ticket_id)
    run("DELETE FROM tickets WHERE id=?", (ticket_id,))
