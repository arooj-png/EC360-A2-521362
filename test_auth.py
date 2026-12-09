import unittest
from auth_service import register_user


class TestAuthRegistration(unittest.TestCase):
    def test_valid_registration(self):
        user = register_user("shopper@example.com", "StrongPass123")
        self.assertEqual(user["email"], "shopper@example.com")
        self.assertFalse(user["verified"])

    def test_short_password_rejected(self):
        with self.assertRaises(ValueError):
            register_user("shopper@example.com", "12345")


if __name__ == "__main__":
    unittest.main()
