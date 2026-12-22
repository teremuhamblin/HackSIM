#!/usr/bin/env python3
"""Valide les formulaires d'issues GitHub (.github/ISSUE_TEMPLATE/*.yml)."""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / ".github" / "ISSUE_TEMPLATE"
TYPES = {"markdown", "textarea", "input", "dropdown", "checkboxes"}
errors = []

for f in sorted(DIR.glob("*.yml")):
    try:
        data = yaml.safe_load(f.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        errors.append(f"{f.name}: YAML invalide ({exc})")
        continue
    if f.name == "config.yml":
        if not isinstance(data, dict):
            errors.append("config.yml: structure invalide")
        continue
    for key in ("name", "description", "body"):
        if key not in data:
            errors.append(f"{f.name}: clé obligatoire absente -> {key}")
    ids = set()
    for i, item in enumerate(data.get("body", []), 1):
        t = item.get("type")
        if t not in TYPES:
            errors.append(f"{f.name}: élément {i} de type inconnu -> {t}")
        if t != "markdown":
            iid = item.get("id")
            if iid in ids:
                errors.append(f"{f.name}: id dupliqué -> {iid}")
            ids.add(iid)
            if "label" not in item.get("attributes", {}) and t != "checkboxes":
                errors.append(f"{f.name}: élément {i} sans label")
        if t == "dropdown" and not item.get("attributes", {}).get("options"):
            errors.append(f"{f.name}: dropdown sans options")

for e in errors:
    print(f"::error::{e}")
if errors:
    sys.exit(1)
print("✅ Templates d'issues valides.")
