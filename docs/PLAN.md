# Architecture Plan

- `crypto_math_pipeline/pipeline.py` — defines the pipeline class and its stages
- `crypto_math_pipeline/stages_prime_generator.py` — generates prime numbers using sieving algorithm
- `crypto_math_pipeline/stages_modular_arithmetic.py` — performs modular arithmetic operations on prime numbers
- `crypto_math_pipeline/checkpoint.py` — manages checkpointing and resume functionality for the pipeline
- `crypto_math_pipeline/utils.py` — utility functions used throughout the project, such as logging and error handling
- `crypto_math_pipeline/test_pipeline.py` — tests the pipeline and its stages using unit tests
