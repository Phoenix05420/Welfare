import pytest
from auth import create_access_token, decode_access_token
from fastapi import HTTPException

def test_jwt_create_and_decode():
    payload = {"sub": "citizen@tn.gov.in", "email": "citizen@tn.gov.in", "name": "Citizen"}
    token = create_access_token(payload)
    assert isinstance(token, str)
    assert len(token) > 20

    decoded = decode_access_token(token)
    assert decoded["sub"] == "citizen@tn.gov.in"
    assert decoded["email"] == "citizen@tn.gov.in"
    assert "exp" in decoded
    assert "iat" in decoded

def test_jwt_expired_token():
    payload = {"sub": "expired@example.com"}
    # Pass negative expiry time
    token = create_access_token(payload, expires_delta_seconds=-10)
    with pytest.raises(HTTPException) as exc_info:
        decode_access_token(token)
    assert exc_info.value.status_code == 401
    assert "Invalid or expired" in exc_info.value.detail

def test_protected_route_without_token(client):
    response = client.post("/api/scan-document")
    assert response.status_code == 401
    assert "Authentication credentials required" in response.json()["detail"]

def test_protected_route_with_invalid_token(client):
    headers = {"Authorization": "Bearer invalid.jwt.token"}
    response = client.post("/api/scan-document", headers=headers)
    assert response.status_code == 401
    assert "Invalid or expired" in response.json()["detail"]
