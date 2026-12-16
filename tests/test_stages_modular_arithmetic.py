import unittest
from crypto_math_pipeline import stages_modular_arithmetic

class TestModularArithmeticStage(unittest.TestCase):
    def test_add_mod_n(self):
        self.assertEqual(stages_modular_arithmetic.add_mod_n(5, 7, 10), 2)
        self.assertEqual(stages_modular_arithmetic.add_mod_n(-3, 4, 11), 8)

    def test_multiply_mod_n(self):
        self.assertEqual(stages_modular_arithmetic.multiply_mod_n(5, 7, 10), 5)
        self.assertEqual(stages_modular_arithmetic.multiply_mod_n(-3, 4, 11), 1)

    def test_ModularArithmeticStage_process(self):
        stage = stages_modular_arithmetic.ModularArithmeticStage(10)
        data = [(5, 7), (2, 3)]
        expected_result = [12, 8, 0]
        self.assertEqual(stage.process(data), expected_result)

if __name__ == '__main__':
    unittest.main()
