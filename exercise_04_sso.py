"""
Exercise 04: Single Sign-On (SSO) and Identity Federation
Security and Privacy - Medicine Big Data

Simplified local simulation only; not production authentication software.
"""

import secrets
import time

# -------------------- PART A/B: SSO --------------------
TEST_USERS = {"student_demo": "DemoPass!2026"}  # Fictitious credentials
sessions = {}

def identity_provider_login(username, password):
    """Authenticate user at the Identity Provider and create a token."""
    if TEST_USERS.get(username) != password:
        return None
    token = secrets.token_urlsafe(24)
    sessions[token] = {"username": username, "expires_at": time.time() + 60}
    return token

def validate_session(token):
    if not token or token not in sessions:
        return False
    if time.time() >= sessions[token]["expires_at"]:
        del sessions[token]
        return False
    return True

def service_provider_access(service_name, token):
    """Moodle and Library Portal trust the IdP-issued session."""
    if validate_session(token):
        return f"ACCESS GRANTED to {service_name}"
    return f"ACCESS DENIED to {service_name}"

# -------------------- PART C: IDENTITY FEDERATION --------------------
TRUSTED_ISSUER = "University-A-IdP"
EXPECTED_AUDIENCE = "University-B-Library"

def create_assertion(user_id, issuer=TRUSTED_ISSUER,
                     audience=EXPECTED_AUDIENCE, lifetime=60):
    return {
        "user_id": user_id,
        "issuer": issuer,
        "audience": audience,
        "expires_at": time.time() + lifetime,
    }

def validate_assertion(assertion):
    if assertion.get("issuer") != TRUSTED_ISSUER:
        return False
    if assertion.get("audience") != EXPECTED_AUDIENCE:
        return False
    if time.time() >= assertion.get("expires_at", 0):
        return False
    return True

def run_tests():
    print("\n=== EXERCISE 04: SSO AND IDENTITY FEDERATION ===")

    print("\nPART A - Identifying components")
    print("User: fictitious student_demo")
    print("Identity Provider (IdP): University authentication service")
    print("Service Providers (SPs): Moodle and Library Portal")

    print("\nPART B - Local SSO simulation")
    token = identity_provider_login("student_demo", "DemoPass!2026")
    print("Login successful; token created:", token is not None)
    print(service_provider_access("Moodle", token))
    print(service_provider_access("Library Portal", token))
    print(service_provider_access("Moodle", "invalid-token"))

    # Expired token test: create a token and set its expiry in the past.
    expired_token = identity_provider_login("student_demo", "DemoPass!2026")
    sessions[expired_token]["expires_at"] = time.time() - 1
    print(service_provider_access("Library Portal", expired_token))

    print("\nPART C - Identity federation")
    valid = create_assertion("student_demo")
    unknown_issuer = create_assertion("student_demo", issuer="Unknown-University")
    wrong_audience = create_assertion("student_demo", audience="Different-Service")
    expired = create_assertion("student_demo", lifetime=-1)

    print("Valid assertion accepted:", validate_assertion(valid))
    print("Unknown issuer accepted:", validate_assertion(unknown_issuer))
    print("Incorrect audience accepted:", validate_assertion(wrong_audience))
    print("Expired assertion accepted:", validate_assertion(expired))

if __name__ == "__main__":
    run_tests()
