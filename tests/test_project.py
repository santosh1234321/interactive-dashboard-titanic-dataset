"""Consistency checks. Run from the repository root:  python tests/test_project.py"""
import json
import os
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from prepare_data import OUT, RAW, check, prepare  # noqa: E402
from run_sql import run_all  # noqa: E402


def long_path(path):
    """Power BI project paths can pass the Windows 260-character limit."""
    return Path("\\\\?\\" + str(path)) if os.name == "nt" else path


def test_processed_file_is_current():
    raw = pd.read_csv(RAW)
    fresh = prepare(raw)
    check(raw, fresh)
    saved = pd.read_csv(OUT)
    pd.testing.assert_frame_equal(saved, fresh.reset_index(drop=True), check_dtype=False)


def test_sql_matches_pandas():
    data = pd.read_csv(OUT)
    results = run_all()
    kpi = results["headline_kpis"].iloc[0]
    assert kpi["passengers"] == len(data) == 891
    assert kpi["survivors"] == data["Survived"].sum() == 342
    assert kpi["missing_ages"] == data["Age"].isna().sum() == 177
    by_group = results["survival_by_class_and_sex"]
    expected = data.groupby(["PassengerClass", "Sex"])["Survived"].sum()
    assert by_group["survivors"].tolist() == expected.tolist()


def test_report_uses_only_fields_in_the_model():
    pbi = long_path(ROOT / "powerbi")
    model = (pbi / "Titanic.SemanticModel" / "definition" / "tables" / "Passengers.tmdl").read_text("utf-8")
    columns = set(re.findall(r"^\tcolumn (\w+)", model, re.M))
    measures = set(re.findall(r"^\tmeasure '?([^'=]+?)'? =", model, re.M))
    assert columns == set(pd.read_csv(OUT, nrows=0).columns), "model and CSV columns differ"

    used = []

    def walk(node):
        if isinstance(node, dict):
            for kind, known in (("Column", columns), ("Measure", measures)):
                if kind in node and "Property" in node[kind]:
                    used.append(node[kind]["Property"])
                    assert node[kind]["Property"] in known, f"unknown {kind}: {node[kind]['Property']}"
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    for path in (pbi / "Titanic.Report").rglob("*.json"):
        walk(json.loads(path.read_text("utf-8")))
    assert used, "no fields found in the report"


if __name__ == "__main__":
    for name, function in list(globals().items()):
        if name.startswith("test_"):
            function()
            print("passed", name)
