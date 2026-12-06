"""Intentional CodeQL demo finding; never use this pattern for real passwords."""

import hashlib


def demo_password_hash(password: str) -> str:
    """Hash synthetic demo input with an intentionally weak algorithm."""
    return hashlib.md5(password.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    demo_password_hash("synthetic-demo-value-not-a-credential")
