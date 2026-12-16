"""Smoke tests for stages_modular_arithmetic."""
import unittest

from crypto_math_pipeline import stages_modular_arithmetic


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(stages_modular_arithmetic, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(stages_modular_arithmetic) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
