def add_mod_n(a, b, n):
    """
    Perform a+b mod n.

    Args:
        a (int): First operand.
        b (int): Second operand.
        n (int): Modulus.

    Returns:
        int: Result of a+b mod n.
    """
    return (a + b) % n


def multiply_mod_n(a, b, n):
    """
    Perform a*b mod n.

    Args:
        a (int): First operand.
        b (int): Second operand.
        n (int): Modulus.

    Returns:
        int: Result of a*b mod n.
    """
    return (a * b) % n


class ModularArithmeticStage:
    def __init__(self, modulus):
        self.modulus = modulus

    def process(self, data):
        """
        Perform modular arithmetic operations on prime numbers.

        Args:
            data (list): List of tuples containing two integers each,
                         representing the operands for addition and
                         multiplication respectively.

        Returns:
            list: List of results of modular arithmetic operations.
        """
        return [
            add_mod_n(a, b, self.modulus)
            for a, b in data
        ] + [
            multiply_mod_n(a, b, self.modulus)
            for a, b in data
        ]
