import unittest
from crypto_math_pipeline import test_pipeline

class TestTestPipeline(unittest.TestCase):
    def test_is_prime(self):
        self.assertTrue(test_pipeline.is_prime(23))
        self.assertFalse(test_pipeline.is_prime(24))

    def test_modular_inverse(self):
        self.assertEqual(test_pipeline.modular_inverse(3, 11), 4)
        with self.assertRaises(ValueError):
            test_pipeline.modular_inverse(7, 8)

if __name__ == "__main__":
    unittest.main()
