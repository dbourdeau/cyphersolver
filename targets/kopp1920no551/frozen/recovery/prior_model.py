"""Build the existing Stomoniakov language tables without fitting Warsaw texts."""
import importlib.util
from pathlib import Path
import sys

import numpy as np

study = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("stomoniakov", study / "verify_stomoniakov.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

wikipedia = base.load_frozen_wikipedia()
training = base.translit_1921(wikipedia[:int(len(wikipedia) * 0.6)], 1921)
letters, probabilities = base.build_kn_probs(training, 5)
assert len(letters) == 90516
shuffled = letters.copy()
np.random.default_rng(42).shuffle(shuffled)
with Path(sys.argv[2]).open("wb") as output:
    for order in range(1, 6):
        log_probs = np.log(np.maximum(probabilities[order], 1e-12)).astype(np.float32).ravel()
        indexes = shuffled[:len(shuffled) - order + 1].astype(np.int64)
        for shift in range(1, order):
            indexes = indexes * 26 + shuffled[shift:len(shuffled) - order + 1 + shift]
        output.write((log_probs - float(log_probs[indexes].mean())).astype(np.float32).tobytes())
