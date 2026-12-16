import unittest
from crypto_math_pipeline import pipeline

class TestPipeline(unittest.TestCase):
    def test_PrimeNumbersGenerator(self):
        generator = pipeline.PrimeNumbersGenerator(10)
        self.assertEqual(generator.run([]), [2, 3, 5, 7])

    def test_ModularArithmetic(self):
        arithmetic = pipeline.ModularArithmetic(5)
        self.assertEqual(arithmetic.run([1, 6, 11]), [1, 1, 1])

    def test_Pipeline_run(self):
        pipeline_instance = pipeline.Pipeline()
        prime_generator = pipeline.PrimeNumbersGenerator(10)
        modular_arithmetic = pipeline.ModularArithmetic(5)
        pipeline_instance.add_stage(prime_generator)
        pipeline_instance.add_stage(modular_arithmetic)
        self.assertEqual(pipeline_instance.run([]), [2, 3, 5, 7])

    def test_Pipeline_checkpoint(self):
        pipeline_instance = pipeline.Pipeline()
        prime_generator = pipeline.PrimeNumbersGenerator(10)
        modular_arithmetic = pipeline.ModularArithmetic(5)
        pipeline_instance.add_stage(prime_generator)
        pipeline_instance.add_stage(modular_arithmetic)
        checkpoint = pipeline_instance.run([])
        self.assertEqual(pipeline_instance.run([], checkpoint=checkpoint), [2, 3, 5, 7])

if __name__ == '__main__':
    unittest.main()
