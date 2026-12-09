"""--cases limits the plan, every stage that walks it, and the dry run (no model calls)."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import run_all  # noqa: E402


def test_load_plan_keeps_only_listed_cases():
    full = run_all.load_plan("dev")
    one = run_all.load_plan("dev", {"C044"})
    assert [c.cid for c in one.cases] == ["C044"] and len(full.cases) == 5
    assert list(one.units) == [one.cases[0].unit] and len(one.a4_units) == len(one.probe_units) == 1
    with pytest.raises(SystemExit, match="not in the dev split"):
        run_all.load_plan("dev", {"C999"})


def dry(monkeypatch, capsys, *args):
    monkeypatch.setattr(sys, "argv", ["run_all.py", "--split", "dev", "--dry-run", *args])
    run_all.main()
    return json.loads(capsys.readouterr().out)


def test_dry_run_respects_cases(monkeypatch, capsys):
    full = dry(monkeypatch, capsys, "--stages", "packets,curation")
    one = dry(monkeypatch, capsys, "--stages", "packets,curation", "--cases", "C044")
    assert one["cases_in_plan"] == ["C044"] and one["cases_filter"] == ["C044"] and len(one["units_in_plan"]) == 1
    cfg = run_all.run_config()
    assert one["planned_llm_calls_for_stages"] == cfg["curation_replicates"] * 2  # sessions with every retry
    assert full["planned_llm_calls_for_stages"] == 5 * one["planned_llm_calls_for_stages"]


def test_stages_walk_only_the_filtered_plan(monkeypatch):
    seen = []
    plan = run_all.load_plan("dev", {"C044"})
    monkeypatch.setattr(run_all, "load_entry", lambda split, unit, rep: seen.append(unit))
    run_all.stage_arms(plan, 1, {"A2"})
    assert seen and set(seen) == {plan.cases[0].unit}


def test_cases_refused_with_whole_split_stages(monkeypatch):
    for stage in ("a4_gate", "analysis", "findings"):
        monkeypatch.setattr(sys, "argv", ["run_all.py", "--split", "dev", "--stages", stage, "--cases", "C044"])
        with pytest.raises(SystemExit, match="whole split"):
            run_all.main()
