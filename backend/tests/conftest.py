import os
import sys

# Ensure backend directory is on sys.path for test imports
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

# Set test environment variables before importing app
os.environ["ENVIRONMENT"] = "testing"
os.environ["SESSION_SECRET"] = "test-session-secret-must-be-32bytes-long-string-12345"
os.environ["JWT_SECRET"] = "test-jwt-secret-must-be-32bytes-long-string-12345678"
os.environ["ENCRYPTION_KEY"] = "6162636465663031323334353637383930313233343536373839303132333435"
os.environ["ALLOWED_ORIGINS"] = "http://localhost:5173,http://localhost:3000,https://welfare-2ean.vercel.app"

import pytest
from fastapi.testclient import TestClient
from main import app
from auth import create_access_token

@pytest.fixture
def client():
    """FastAPI TestClient fixture."""
    with TestClient(app) as c:
        yield c

@pytest.fixture
def test_user_token():
    """Generate valid JWT token for test user."""
    return create_access_token({
        "sub": "testuser@example.com",
        "email": "testuser@example.com",
        "name": "Test User"
    })

@pytest.fixture
def auth_headers(test_user_token):
    """Authorization headers fixture for protected endpoints."""
    return {"Authorization": f"Bearer {test_user_token}"}
