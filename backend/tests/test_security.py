import pytest
from fastapi import HTTPException
from auto_apply import validate_auto_apply_url
from encryption import DocumentEncryptor

def test_ssrf_allowed_domain():
    valid_url = "https://docs.google.com/forms/d/e/1FAIpQLSc_example/viewform"
    assert validate_auto_apply_url(valid_url) == valid_url

    valid_gov_url = "https://tnepass.tn.gov.in/apply"
    assert validate_auto_apply_url(valid_gov_url) == valid_gov_url

def test_ssrf_disallowed_domain():
    with pytest.raises(HTTPException) as exc:
        validate_auto_apply_url("https://malicious-external-site.com/steal-data")
    assert exc.value.status_code == 400
    assert "not in the allowed target domain allowlist" in exc.value.detail

def test_ssrf_private_ip_blocked():
    # Loopback IP
    with pytest.raises(HTTPException) as exc:
        validate_auto_apply_url("http://127.0.0.1:8000/internal-data")
    assert exc.value.status_code == 400

    # AWS Cloud Metadata IP
    with pytest.raises(HTTPException) as exc:
        validate_auto_apply_url("http://169.254.169.254/latest/meta-data/")
    assert exc.value.status_code == 400

def test_encryption_roundtrip():
    encryptor = DocumentEncryptor()
    original_text = b"Aadhaar: 1234-5678-9012, Income: Rs 1,50,000"
    
    encrypted = encryptor.encrypt_document(original_text)
    assert encrypted != original_text
    assert len(encrypted) > len(original_text)

    decrypted = encryptor.decrypt_document(encrypted)
    assert decrypted == original_text

def test_encryption_tampered_data():
    encryptor = DocumentEncryptor()
    original_text = b"Confidential document content"
    encrypted = bytearray(encryptor.encrypt_document(original_text))
    
    # Tamper with payload byte
    encrypted[-1] ^= 0xFF
    with pytest.raises(ValueError) as exc:
        encryptor.decrypt_document(bytes(encrypted))
    assert "Authentication failed" in str(exc.value)
