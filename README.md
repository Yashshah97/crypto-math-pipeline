# Crypto Math Batch Pipeline

This project is a high-performance batch pipeline designed to efficiently compute prime numbers and perform modular arithmetic operations at scale. Built from the ground up in pure Python, it features robust checkpointing and resume capabilities, ensuring seamless operation even in the face of interruptions or failures. With comprehensive testing and documentation, this pipeline provides a reliable foundation for cryptographic and mathematical computations.

## What makes it unique

Combines prime numbers and modular arithmetic with a multi-stage pipeline with checkpointing and resume support — a niche where few ready-made tools exist.

## Features

- **`crypto_math_pipeline/pipeline.py`** — defines the pipeline class and its stages
- **`crypto_math_pipeline/stages_prime_generator.py`** — generates prime numbers using sieving algorithm
- **`crypto_math_pipeline/stages_modular_arithmetic.py`** — performs modular arithmetic operations on prime numbers
- **`crypto_math_pipeline/checkpoint.py`** — manages checkpointing and resume functionality for the pipeline
- **`crypto_math_pipeline/utils.py`** — utility functions used throughout the project, such as logging and error handling
- **`crypto_math_pipeline/test_pipeline.py`** — tests the pipeline and its stages using unit tests

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/crypto-math-pipeline.git
cd crypto-math-pipeline

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
crypto-math-pipeline/
├── crypto_math_pipeline/
│   ├── pipeline.py
│   ├── stages_prime_generator.py
│   ├── stages_modular_arithmetic.py
│   ├── checkpoint.py
│   ├── utils.py
│   ├── test_pipeline.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **crypto-math** · Archetype: **pipeline** ·
Built autonomously by JARVIS on 2026-12-16. MIT licensed.
