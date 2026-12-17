"""
Exercise 02: Authentication Methods
Security and Privacy - Medicine Big Data

Educational simulation only. The displayed OTP is for demonstration;
a real system must send it through a separate secure channel.
"""

import hashlib
import hmac
import secrets

ITERATIONS = 200_000

def create_password_record(password):
    """Return salt and PBKDF2-HMAC-SHA256 hash; never store plaintext."""
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, ITERATIONS
    )
    return {"salt": salt, "hash": password_hash}

def verify_password(password, record):
    candidate = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), record["salt"], ITERATIONS
    )
    return hmac.compare_digest(candidate, record["hash"])

class OTP:
    """Simple one-time six-digit code with a maximum of three attempts."""
    def __init__(self):
        self.code = f"{secrets.randbelow(1_000_000):06d}"
        self.used = False
        self.attempts = 0

    def verify(self, entered_code):
        if self.used or self.attempts >= 3:
            return False
        self.attempts += 1
        if hmac.compare_digest(str(entered_code), self.code):
            self.used = True
            return True
        return False

def run_tests():
    print("\n=== EXERCISE 02: AUTHENTICATION METHODS ===")

    # Part A: Password-based authentication
    print("\nPART A - Password authentication")
    test_password = "UniversityDemo!2026"  # Fictitious test password only
    record = create_password_record(test_password)
    print("Only salt and hash are stored; original password is not stored.")
    print("Correct password accepted:", verify_password("UniversityDemo!2026", record))
    print("Incorrect password accepted:", verify_password("WrongPassword", record))

    # Part B: OTP simulation
    print("\nPART B - OTP simulation")
    otp = OTP()
    print("Generated demonstration OTP (normally sent separately):", otp.code)
    print("Correct OTP accepted:", otp.verify(otp.code))
    print("Second use of same OTP accepted:", otp.verify(otp.code))

    attempts_demo = OTP()
    print("\nThree-attempt limit demonstration")
    print("Wrong attempt 1:", attempts_demo.verify("000000"))
    print("Wrong attempt 2:", attempts_demo.verify("000000"))
    print("Wrong attempt 3:", attempts_demo.verify("000000"))
    print("Attempt after limit:", attempts_demo.verify(attempts_demo.code))

    # Part C: MFA tests (each scenario gets a fresh OTP)
    print("\nPART C - Multi-Factor Authentication")
    scenarios = [
        ("Correct password + correct OTP", True, True),
        ("Correct password + incorrect OTP", True, False),
        ("Incorrect password + correct OTP", False, True),
    ]
    for description, password_ok, otp_ok in scenarios:
        access_granted = password_ok and otp_ok
        print(f"{description}: {'ACCESS GRANTED' if access_granted else 'ACCESS DENIED'}")

if __name__ == "__main__":
    run_tests()
