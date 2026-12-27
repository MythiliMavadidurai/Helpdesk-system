# IT Helpdesk Ticket System
Raise tickets, set priority, assign them and track status. Built with FastAPI, SQLite and Docker.

![CI](https://github.com/MythiliMavadidurai/Helpdesk-system/actions/workflows/ci.yml/badge.svg)

## Run
    python -m venv venv
    venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
    python -m pip install -r requirements.txt
    python -m uvicorn main:app --reload

Web page: http://127.0.0.1:8000 and API docs: http://127.0.0.1:8000/docs

## Demo data
Run `python seed.py` once to add 40 made-up tickets.

## Test
    python -m pytest

## Docker
    docker build -t helpdesk .
    docker run -p 127.0.0.1:8000:8000 helpdesk

## Limitations
No login yet, so run it only on your own computer. Data inside a container is lost when the container is removed.
