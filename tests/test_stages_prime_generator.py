"""Smoke tests for stages_prime_generator."""
import unittest

from crypto_math_pipeline import stages_prime_generator


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(stages_prime_generator, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(stages_prime_generator) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
