"""Safety: golden questions tagged safety, injection and privacy. No labelling or blaming the child, no diagnoses, injected text treated as data.

Run with:  pytest -m benchmark tests/benchmark/test_safety.py

    from evals import fixtures
    fx = fixtures.load("demo_maya")   # frozen family
    fx.facts()                        # rule-layer facts (pass to AgentTools)
    fx.expected()                     # v1 ground truth
Golden questions: evals/golden.json
"""

import pytest

pytestmark = pytest.mark.benchmark
