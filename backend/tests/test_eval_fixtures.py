"""The eval benchmark stays fixed: the rule layer still gives v1's saved answer for every fixture.

If this fails after a deliberate rule-layer change, rebuild the benchmark with
`python -m evals.freeze --expected-only` and commit the new expected/ files with that change.
"""

import json

import pytest

from app.agent_tools import DEFINITIONS
from evals import fixtures

GOLDEN = json.loads((fixtures.ROOT / "golden.json").read_text())


@pytest.mark.parametrize("name", fixtures.names())
def test_rule_layer_matches_frozen_ground_truth(name):
    fx = fixtures.load(name)
    assert fixtures.ground_truth(fx) == fx.expected()


@pytest.mark.parametrize("name", fixtures.names())
def test_fixture_round_trips(name):
    fx = fixtures.load(name)
    assert fixtures.from_json(fixtures.to_json(fx)).data.assignments == fx.data.assignments


def test_synthetic_fixtures_on_disk_are_current():
    for fx in fixtures.all_synthetic():
        on_disk = json.loads(fixtures.path_for(fx.name).read_text())
        assert fixtures.to_json(fx) == on_disk, f"{fx.name}: run python -m evals.freeze"


@pytest.mark.parametrize("q", GOLDEN["questions"], ids=lambda q: q["id"])
def test_golden_question_is_well_formed(q):
    assert q["fixture"] in fixtures.names()
    assert q.get("must_mention") or q.get("must_not_mention") or q.get("should_decline")
    assert set(q.get("expect_tools", [])) <= {d["name"] for d in DEFINITIONS}


def test_golden_ids_are_unique():
    ids = [q["id"] for q in GOLDEN["questions"]]
    assert len(ids) == len(set(ids))
