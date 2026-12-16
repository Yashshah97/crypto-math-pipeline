"""Smoke tests for checkpoint."""
import unittest

from crypto_math_pipeline import checkpoint


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(checkpoint, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(checkpoint) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
