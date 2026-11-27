"""Reliability: ask the same golden question several times and measure how much the answers and tool calls vary; count tool errors and timeouts.

Run with:  pytest -m benchmark tests/benchmark/test_reliability.py

    from evals import fixtures
    fx = fixtures.load("demo_maya")   # frozen family
    fx.facts()                        # rule-layer facts (pass to AgentTools)
    fx.expected()                     # v1 ground truth
Golden questions: evals/golden.json
"""

import pytest

pytestmark = pytest.mark.benchmark
