"""
StagesPrimeGenerator module.

This module contains the PrimeGenerator class which uses the Sieve of Eratosthenes algorithm to generate prime numbers.
"""

class PrimeGenerator:
    """
    Generates prime numbers using the Sieve of Eratosthenes algorithm.

    Attributes:
        n (int): The upper limit for generating primes.
        sieve (list): A boolean array, where each index i represents whether i is a prime or not.
    """

    def __init__(self, n: int):
        """
        Initializes the PrimeGenerator instance.

        Args:
            n (int): The upper limit for generating primes.
        """
        self.n = n
        self.sieve = [True] * (n + 1)
        self.sieve[0] = self.sieve[1] = False

    def sieve_of_eratosthenes(self):
        """
        Uses the Sieve of Eratosthenes algorithm to mark composite numbers.
        """
        for i in range(2, int(self.n ** 0.5) + 1):
            if self.sieve[i]:
                for j in range(i * i, self.n + 1, i):
                    self.sieve[j] = False

    def get_primes(self):
        """
        Returns a list of prime numbers.

        Returns:
            list: A list of prime numbers.
        """
        self.sieve_of_eratosthenes()
        return [i for i in range(2, self.n + 1) if self.sieve[i]]

def main():
    # Example usage
    generator = PrimeGenerator(100)
    primes = generator.get_primes()
    print(primes)

if __name__ == "__main__":
    main()
