from backend.app.auth import hash_password_modern, verify_password_modern, create_non_security_reference


def test_modern_password_hash_verifies():
    encoded = hash_password_modern("correct horse battery staple")
    assert verify_password_modern("correct horse battery staple", encoded)


def test_non_security_reference_has_prefix():
    assert create_non_security_reference("INV").startswith("INV-")
