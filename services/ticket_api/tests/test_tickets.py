import pytest

VALID = {
    "title": "Cannot log in",
    "description": "Password reset email never arrives",
    "customer_email": "asha@example.com",
}


def test_create_ticket_returns_201_with_id_and_open_status(client):
    response = client.post("/tickets", json=VALID)

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["status"] == "open"
    assert body["title"] == VALID["title"]
    assert "created_at" in body


def test_get_ticket_by_id_returns_the_created_ticket(client):
    created = client.post("/tickets", json=VALID).json()

    response = client.get(f"/tickets/{created['id']}")

    assert response.status_code == 200
    assert response.json() == created


def test_get_missing_ticket_returns_404(client):
    response = client.get("/tickets/999")

    assert response.status_code == 404


def test_list_tickets_returns_all_created(client):
    client.post("/tickets", json=VALID)
    client.post("/tickets", json={**VALID, "title": "Refund not received"})

    response = client.get("/tickets")

    assert response.status_code == 200
    assert [t["id"] for t in response.json()] == [1, 2]


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {**VALID, "title": ""},
        {**VALID, "title": "x" * 121},
        {**VALID, "description": "short"},
        {k: v for k, v in VALID.items() if k != "customer_email"},
    ],
    ids=["empty", "blank-title", "long-title", "short-description", "no-email"],
)
def test_invalid_ticket_is_rejected_with_422(client, payload):
    response = client.post("/tickets", json=payload)

    assert response.status_code == 422


def test_client_cannot_set_its_own_status(client):
    response = client.post("/tickets", json={**VALID, "status": "closed"})

    assert response.json()["status"] == "open"


def test_delete_ticket_returns_204_and_then_404(client):
    created = client.post("/tickets", json=VALID).json()

    response = client.delete(f"/tickets/{created['id']}")

    assert response.status_code == 204
    assert client.get(f"/tickets/{created['id']}").status_code == 404


def test_delete_missing_ticket_returns_404(client):
    response = client.delete("/tickets/999")

    assert response.status_code == 404