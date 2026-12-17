import unittest
from unittest.mock import patch

from bullet.client import myInput


class PasswordInputTests(unittest.TestCase):
    def test_password_input_preserves_spaces(self):
        entered_keys = iter(
            ["s", "e", "c", "r", "e", "t", " ", "p", "h", "r", "a", "s", "e", "\r"]
        )

        with patch(
            "bullet.client.utils.getchar", side_effect=lambda: next(entered_keys)
        ), patch("bullet.client.utils.cprint"), patch(
            "bullet.client.utils.forceWrite"
        ):
            result = myInput(password=True).input()

        self.assertEqual(result, "secret phrase")


if __name__ == "__main__":
    unittest.main()
