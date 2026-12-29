#!/usr/bin/env python3
"""Pangola v2 source/evidence audit and explicit illustrative DM calculations."""
import csv
import io
from decimal import Decimal, InvalidOperation
from pathlib import Path
from collections import Counter
import argparse
import json

DOCUMENTED_CLASSES = {
    "published_research", "official_guidance", "source_manual", "user_reported",
    "field_observation", "calculated", "scenario", "proposal", "research_question",
    "external_market_quote",
}
# PG2-013 is a legacy owner-attributed proposal label, retained in raw CSV.
LEGACY_ALIASES = {"user_proposal": "proposal"}


def as_decimal(text):
    try:
        value = Decimal(str(text))
    except InvalidOperation as exc:
        raise ValueError("Invalid number") from exc
    if not value.is_finite():
        raise ValueError("Number must be finite")
    return value


def dry_matter(fresh_mass_kg, wet_moisture_percent, plot_area_m2):
    fresh, moisture, area = map(as_decimal, (fresh_mass_kg, wet_moisture_percent, plot_area_m2))
    if fresh < 0 or area <= 0 or not 0 <= moisture <= 100:
        raise ValueError("Invalid mass, moisture (wet basis) or positive area")
    dm = fresh * (1 - moisture / 100)
    return {"dry_matter_mass_kg": dm, "DM_yield_kg_rai": dm * 1600 / area}


def read_csv(text):
    reader = csv.DictReader(io.StringIO(text))
    if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
        raise ValueError("Duplicate or absent CSV header")
    rows = list(reader)
    if any(None in r or None in r.values() for r in rows):
        raise ValueError("CSV row field count mismatch")
    return reader.fieldnames, rows


def range_bounds(text):
    parts = text.split("-")
    if len(parts) != 2:
        raise ValueError("Expected two bounds")
    low, high = map(as_decimal, parts)
    if low < 0 or high < low:
        raise ValueError("Invalid range")
    return low, high


def audit(knowledge_text, template_text):
    headers, rows = read_csv(knowledge_text)
    fields, measurements = read_csv(template_text)
    ids = [r["record_id"] for r in rows]
    if len(ids) != len(set(ids)) or any(not i for i in ids):
        raise ValueError("Missing or duplicate source identifiers")
    by_id = {r["record_id"]: r for r in rows}
    counts = Counter(r["evidence_class"] for r in rows)
    unknown = [r["record_id"] for r in rows if r["evidence_class"] not in DOCUMENTED_CLASSES | set(LEGACY_ALIASES)]
    aliases = [r["record_id"] for r in rows if r["evidence_class"] in LEGACY_ALIASES]
    if unknown:
        raise ValueError(f"Undocumented evidence classes: {unknown}")
    expected_fields = {"plot_area_m2", "fresh_mass_kg", "sample_moisture_percent_wet_basis", "dry_matter_mass_kg", "DM_yield_kg_rai", "evidence_class", "public_release_permission"}
    if not expected_fields <= set(fields):
        raise ValueError("Missing field-measurement columns")
    for ident, unit, evidence in [
        ("PG2-016", "kg_fresh_per_rai_per_cut", "source_manual"),
        ("PG2-020", "percent_wet_basis", "calculated"),
        ("PG2-013", "kg_fresh_per_rai_per_year", "user_proposal"),
        ("PG2-004", "t_DM_per_ha", "published_research"),
    ]:
        row = by_id[ident]
        if row["unit"] != unit or row["evidence_class"] != evidence:
            raise ValueError(f"Source record semantics changed: {ident}; review calculation")
    moisture = by_id["PG2-020"]["value"]
    cut_fresh = range_bounds(by_id["PG2-016"]["value"])
    per_cut = [dry_matter(x, moisture, 1600)["DM_yield_kg_rai"] for x in cut_fresh]
    per_year = dry_matter(by_id["PG2-013"]["value"], moisture, 1600)["DM_yield_kg_rai"]
    per_rai = [x * 1000 / Decimal("6.25") for x in range_bounds(by_id["PG2-004"]["value"])]
    return {
        "knowledge_rows": len(rows), "unique_ids": len(set(ids)),
        "evidence_counts_raw": dict(sorted(counts.items())),
        "legacy_proposal_alias_ids": aliases, "unknown_class_ids": unknown,
        "field_template_columns": len(fields), "field_template_data_rows": len(measurements),
        "illustrative_source_manual_dm_kg_rai_cut": [str(x) for x in per_cut],
        "illustrative_owner_proposal_dm_kg_rai_year": str(per_year),
        "profile_unit_conversion_kg_dm_rai_time_unchanged": [str(x) for x in per_rai],
        "measurement_claim": False,
    }


def self_test():
    assert dry_matter(100, 75, 800) == {"dry_matter_mass_kg": Decimal(25), "DM_yield_kg_rai": Decimal(50)}
    assert dry_matter(10, 100, 1600)["DM_yield_kg_rai"] == 0
    assert dry_matter(10, 0, 1600)["DM_yield_kg_rai"] == 10
    for args in [(-1, 75, 800), (100, -1, 800), (100, 101, 800), (100, 75, 0), ("NaN", 75, 800), (100, 75, "Infinity")]:
        try:
            dry_matter(*args)
        except ValueError:
            continue
        raise AssertionError(f"Invalid inputs accepted: {args}")
    return {"valid_cases": 3, "invalid_cases_rejected": 6}


def main():
    root = Path(__file__).resolve().parents[1]
    p = argparse.ArgumentParser()
    p.add_argument("--knowledge", type=Path, default=root / "datasets/pangola-knowledge-v2.csv")
    p.add_argument("--template", type=Path, default=root / "datasets/field-observation-template.csv")
    args = p.parse_args()
    print(json.dumps({"audit": audit(args.knowledge.read_text(encoding="utf-8"), args.template.read_text(encoding="utf-8")), "arithmetic_tests": self_test()}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
