"""Demo for Crypto Math Batch Pipeline."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import crypto_math_pipeline

print("Crypto Math Batch Pipeline", "v" + crypto_math_pipeline.__version__)
print("modules:", [m for m in dir(crypto_math_pipeline) if not m.startswith('_')])
