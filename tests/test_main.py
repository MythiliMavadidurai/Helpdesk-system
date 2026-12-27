import os
import tempfile

os.environ["HELPDESK_DB"] = os.path.join(tempfile.mkdtemp(), "test.db")

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_create_and_resolve():
    ticket = client.post("/tickets", json={"title": "Printer not working"}).json()
    assert ticket["status"] == "Open"
    updated = client.patch(f"/tickets/{ticket['id']}",
                           json={"status": "Resolved", "assignee": "Ravi"}).json()
    assert updated["status"] == "Resolved"
    assert updated["assignee"] == "Ravi"


def test_bad_input_and_missing_ticket():
    assert client.post("/tickets", json={"title": "a"}).status_code == 422
    assert client.patch("/tickets/999", json={"status": "Closed"}).status_code == 404
