# Support Ticket Triage

An NLP service that sorts customer support tickets, built day by day. Today it is a FastAPI ticket API with an in-memory store, so tickets are lost when the API restarts. Postgres and the classifier come later.

## Tech stack

- Python 3.13
- FastAPI
- Pydantic
- uvicorn
- pytest

## Project structure

```text
services/ticket_api/
|-- app/
|   |-- main.py            FastAPI app and endpoints
|   |-- models.py          TicketCreate and Ticket models with validation rules
|   `-- store.py           In-memory ticket store and id counter
|-- tests/
|   |-- conftest.py        Test client fixture that resets the store for each test
|   |-- test_health.py     Health endpoint test
|   `-- test_tickets.py    Ticket endpoint and validation tests
|-- pytest.ini             pytest settings
`-- requirements.txt       Pinned Python dependencies
```

## Setup (Windows, PowerShell)

From the repo root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r services\ticket_api\requirements.txt
```

## Run the tests

```powershell
cd services\ticket_api
pytest
```

## Run the API

```powershell
cd services\ticket_api
uvicorn app.main:app --reload --port 8000
```

Then open http://127.0.0.1:8000/health or http://127.0.0.1:8000/docs.

## Stop the API and the venv

Press `Ctrl+C` in the terminal running the API, then leave the venv:

```powershell
deactivate
```

## API endpoints

| Method | Path | Success code | What it does |
|---|---|---|---|
| GET | `/health` | 200 | Checks that the API is running |
| POST | `/tickets` | 201 | Creates a ticket |
| GET | `/tickets` | 200 | Lists all tickets |
| GET | `/tickets/{ticket_id}` | 200 | Returns one ticket, or 404 if it doesn't exist |
| DELETE | `/tickets/{ticket_id}` | 204 | Deletes a ticket, or returns 404 if it doesn't exist |

Interactive docs are at http://127.0.0.1:8000/docs while the API is running.

### Validation rules

- `title`: required, 5 to 120 characters
- `description`: required, at least 10 characters
- `customer_email`: required (the email format isn't checked yet)
- An invalid body gets a 422 response.
- Clients can't set `id` or `status`. If sent, they are ignored: the API assigns the `id`, and `status` starts as `open`.

### Example

Request body for `POST /tickets`:

```json
{
  "title": "Cannot log in",
  "description": "Password reset email never arrives",
  "customer_email": "asha@example.com"
}
```

Response (201):

```json
{
  "title": "Cannot log in",
  "description": "Password reset email never arrives",
  "customer_email": "asha@example.com",
  "id": 1,
  "status": "open",
  "created_at": "2027-01-01T18:20:31.188744Z"
}
```

## Progress

- Day 1: health endpoint and first test
- Day 2: ticket models and create/get/list endpoints
- Day 3: delete endpoint

## Roadmap

Postgres, NLP classifier, Docker, Kubernetes, CI, cloud deploy, then a RAG docs Q&A project.
