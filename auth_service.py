def register_user(email: str, password: str) -> dict:
    if not email or "@" not in email:
        raise ValueError("Invalid email address")
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters")
    hashed_secret = f"argon2_sim::{password}"
    return {
        "email": email.strip().lower(),
        "password_hash": hashed_secret,
        "verified": False,
    }
