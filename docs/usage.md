# Usage

```python
import crypto_math_pipeline
```

Each module is self-contained; see docstrings for the API:

- `crypto_math_pipeline.pipeline` — defines the pipeline class and its stages
- `crypto_math_pipeline.stages_prime_generator` — generates prime numbers using sieving algorithm
- `crypto_math_pipeline.stages_modular_arithmetic` — performs modular arithmetic operations on prime numbers
- `crypto_math_pipeline.checkpoint` — manages checkpointing and resume functionality for the pipeline
- `crypto_math_pipeline.utils` — utility functions used throughout the project, such as logging and error handling
- `crypto_math_pipeline.test_pipeline` — tests the pipeline and its stages using unit tests
