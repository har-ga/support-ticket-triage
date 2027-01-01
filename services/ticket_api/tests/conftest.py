from app import store
from app.main import app

from fastapi.testclient import TestClient
import pytest


@pytest.fixture
def client():
    store.reset()
    yield TestClient(app)




