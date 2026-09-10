import pytest

def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"

def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_metrics_endpoint(client):
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "requests_total" in data
    assert "errors_total" in data
    assert "uptime_seconds" in data
    assert "X-Request-ID" in response.headers

def test_auto_apply_analyze_unauthenticated(client):
    payload = {
        "url": "https://docs.google.com/forms/d/e/1FAIpQLSc_example/viewform",
        "user_details": {}
    }
    response = client.post("/api/auto-apply/analyze", json=payload)
    assert response.status_code == 401

def test_auto_apply_analyze_disallowed_url(client, auth_headers):
    payload = {
        "url": "http://169.254.169.254/latest/meta-data/",
        "user_details": {}
    }
    response = client.post("/api/auto-apply/analyze", json=payload, headers=auth_headers)
    assert response.status_code == 400
    assert "private or local IP addresses" in response.json()["detail"]

def test_job_status_not_found(client, auth_headers):
    response = client.get("/api/jobs/non-existent-job-id", headers=auth_headers)
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()

def test_job_status_success(client, auth_headers):
    from jobs import job_manager
    job_id = job_manager.create_job("auto_apply_submit", "testuser@example.com")
    job_manager.update_job(job_id, "completed", progress=100, result={"status": "success"})
    
    response = client.get(f"/api/jobs/{job_id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["job_id"] == job_id
    assert data["status"] == "completed"
    assert data["progress"] == 100
    assert data["result"]["status"] == "success"
