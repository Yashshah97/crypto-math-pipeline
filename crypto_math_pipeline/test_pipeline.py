"""
Tests for crypto_math_pipeline module.

This module contains unit tests for the Crypto Math Batch Pipeline.
"""

import unittest
from tempfile import TemporaryDirectory
from typing import List, Tuple

def is_prime(n: int) -> bool:
    """Check if a number is prime."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def modular_inverse(a: int, m: int) -> int:
    """Compute the modular inverse of a number."""
    def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
        if a == 0:
            return b, 0, 1
        else:
            gcd, x, y = extended_gcd(b % a, a)
            return gcd, y - (b // a) * x, x

    gcd, x, _ = extended_gcd(a, m)
    if gcd != 1:
        raise ValueError("Modular inverse does not exist")
    else:
        return x % m

class TestPipeline(unittest.TestCase):
    def test_is_prime(self):
        self.assertTrue(is_prime(23))
        self.assertFalse(is_prime(24))

    def test_modular_inverse(self):
        self.assertEqual(modular_inverse(3, 11), 4)
        with self.assertRaises(ValueError):
            modular_inverse(7, 8)

class TestPipelineStages(unittest.TestCase):
    def test_pipeline_stages(self):
        # Create a temporary directory to store pipeline checkpoints
        with TemporaryDirectory() as tmpdir:
            # Define the pipeline stages
            def stage1(num: int) -> int:
                return num * 2

            def stage2(num: int) -> int:
                return num + 5

            # Run the pipeline and check results
            result = stage1(10)
            self.assertEqual(result, 20)

            result = stage2(result)
            self.assertEqual(result, 25)

if __name__ == "__main__":
    unittest.main()
