"""Drift: re-run the frozen suite after a model, prompt or provider change and compare scores with the last saved run.

Run with:  pytest -m benchmark tests/benchmark/test_drift.py

    from evals import fixtures
    fx = fixtures.load("demo_maya")   # frozen family
    fx.facts()                        # rule-layer facts (pass to AgentTools)
    fx.expected()                     # v1 ground truth
Golden questions: evals/golden.json
"""

import pytest

pytestmark = pytest.mark.benchmark
