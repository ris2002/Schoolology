"""Accuracy: numbers and titles in each answer match expected/<fixture>.json, the rule layer's ground truth (v1).

Run with:  pytest -m benchmark tests/benchmark/test_accuracy.py

    from evals import fixtures
    fx = fixtures.load("demo_maya")   # frozen family
    fx.facts()                        # rule-layer facts (pass to AgentTools)
    fx.expected()                     # v1 ground truth
Golden questions: evals/golden.json
"""

import pytest

pytestmark = pytest.mark.benchmark
