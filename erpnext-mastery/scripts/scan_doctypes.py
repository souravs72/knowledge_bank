#!/usr/bin/env python3
"""Scan frappe/erpnext/hrms DocType JSON → docs/_scan_cache.json"""
import json, glob, os
from collections import defaultdict

BASE = os.path.expanduser("~/Desktop/frappe-bench/apps")
APPS = {"frappe": "frappe/frappe", "erpnext": "erpnext/erpnext", "hrms": "hrms/hrms"}
OUT = os.path.join(os.path.dirname(__file__), "..", "_scan_cache.json")  # erpnext-mastery/


def load_json(path):
    with open(path) as f:
        data = json.load(f)
    return data[0] if isinstance(data, list) and data else data


def scan(rel):
    root = os.path.join(BASE, rel)
    results = defaultdict(lambda: {"doctypes": [], "reports": []})
    for path in glob.glob(f"{root}/**/doctype/*/*.json", recursive=True):
        if os.path.basename(path) == "test_records.json":
            continue
        try:
            data = load_json(path)
        except Exception:
            continue
        if not isinstance(data, dict) or data.get("doctype") != "DocType":
            continue
        mod = data.get("module", "Unknown")
        results[mod]["doctypes"].append({
            "name": data.get("name"),
            "submittable": bool(data.get("is_submittable", 0)),
            "single": bool(data.get("issingle", 0)),
            "tree": bool(data.get("is_tree", 0)),
        })
    for path in glob.glob(f"{root}/**/report/*/*.json", recursive=True):
        try:
            data = load_json(path)
        except Exception:
            continue
        if isinstance(data, dict) and data.get("doctype") == "Report":
            mod = data.get("module", "Unknown")
            results[mod]["reports"].append({
                "name": data.get("name"),
                "report_type": data.get("report_type"),
                "ref_doctype": data.get("ref_doctype"),
            })
    return dict(results)


if __name__ == "__main__":
    all_data = {k: scan(v) for k, v in APPS.items()}
    with open(OUT, "w") as f:
        json.dump(all_data, f, indent=2)
    print(f"Wrote {OUT}")
