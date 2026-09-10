# Security Policy — WelfareIntel

WelfareIntel is committed to maintaining high standards of data privacy, citizen confidentiality, and cloud security. This document details our threat model, security controls, and vulnerability disclosure procedures.

---

## Security Architecture & Mitigations

### 1. Authentication & Session Security
- **Server-Side JWT Tokens**: Upon successful Google OAuth 2.0 verification, the backend issues signed, short-lived JSON Web Tokens (JWT, HS256) containing minimal non-sensitive user identity claims.
- **Header-Based Authorization**: Protected endpoints require standard `Authorization: Bearer <token>` headers. Unauthenticated or expired requests receive an immediate `401 Unauthorized`.
- **Session Secrets**: All session-signing secrets (`SESSION_SECRET`, `JWT_SECRET`) are mandated via environment variables and checked on boot to prevent default/weak configurations.

### 2. Cross-Origin Resource Sharing (CORS)
- **Explicit Origin Allowlist**: CORS origins are restricted strictly to configured application domains (e.g. `https://welfare-2ean.vercel.app`, local dev origins). Wildcard regexes with credential support are strictly forbidden.

### 3. Data Encryption at Rest (AES-256-GCM)
- **Authenticated Encryption**: Sensitive citizen documents and field metadata are encrypted using **AES-256-GCM**.
- **Nonce & Tag Integrity**: Every encryption operation generates a unique 96-bit random nonce (`os.urandom(12)`) and produces a 128-bit authentication tag to prevent tampering.
- **Persistent Keys**: The `ENCRYPTION_KEY` environment variable is required in production to ensure key persistence across process restarts.

### 4. Server-Side Request Forgery (SSRF) Protection
- **Domain Allowlisting**: Auto-apply and form-analysis target URLs must match pre-approved domain suffixes (`docs.google.com`, `*.tn.gov.in`, `*.gov.in`).
- **Private & Local IP Blocking**: Target hostnames are inspected against `ipaddress` rules to block loopback (`127.0.0.1`), link-local (`169.254.169.254`), and RFC 1918 private IPv4/IPv6 networks.

### 5. Automated CI/CD & Security Scanning
- **Automated Testing**: Every commit and PR triggers a `pytest` test suite verifying auth logic, encryption round-trips, SSRF protections, and API contracts.
- **Security Linting**: Automated `bandit` security scanners inspect the backend codebase for common Python security flaws.
- **Pinned Dependencies**: Production dependencies in `requirements.txt` are pinned to explicit version specifiers.

---

## Reporting a Vulnerability

If you discover a potential security vulnerability in WelfareIntel, please report it responsibly:

1. **Email**: Submit security reports to the repository maintainers.
2. **Details**: Provide a detailed description of the vulnerability, reproduction steps, and potential impact.
3. **Response**: We will acknowledge receipt within 48 hours and provide regular updates on remediation progress.
