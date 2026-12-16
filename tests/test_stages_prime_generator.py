import unittest
from crypto_math_pipeline import stages_prime_generator

class TestPrimeGenerator(unittest.TestCase):

    def test_init(self):
        generator = stages_prime_generator.PrimeGenerator(100)
        self.assertEqual(generator.n, 100)

    def test_sieve_of_eratosthenes(self):
        generator = stages_prime_generator.PrimeGenerator(100)
        generator.sieve_of_eratosthenes()
        for i in range(2, int(generator.n ** 0.5) + 1):
            if generator.sieve[i]:
                self.fail(f"{i} is not marked as composite")

    def test_get_primes(self):
        generator = stages_prime_generator.PrimeGenerator(100)
        primes = generator.get_primes()
        self.assertEqual(len(primes), len(set(primes)))
        for prime in primes:
            self.assertTrue(generator.sieve[prime])

if __name__ == "__main__":
    unittest.main()
