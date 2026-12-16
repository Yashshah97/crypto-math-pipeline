"""Smoke tests for test_pipeline."""
import unittest

from crypto_math_pipeline import test_pipeline


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(test_pipeline, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(test_pipeline) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
