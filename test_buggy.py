import unittest
from buggy import buggy_function

class TestBuggyFunction(unittest.TestCase):
    def test_buggy_function(self):
        self.assertEqual(
            buggy_function(name="Test"),
            "Hello, Test, welcome to the Google Cloud Roadshow, Accra!"
        )

    def test_buggy_function_non_accra(self):
        self.assertEqual(
            buggy_function(name="Test", roadshow="Kumasi"),
            "This isn't Accra!"
        )

if __name__ == "__main__":
    unittest.main()
