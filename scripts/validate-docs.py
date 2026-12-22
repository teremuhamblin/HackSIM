#!/usr/bin/env python3
"""Valide les liens internes, les ancres, la présence de sources et le contenu défensif."""
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD_FILES = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and "node_modules" not in p.parts]

LINK_RE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$", re.MULTILINE)
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)

# Termes qui signalent un contenu offensif à relire (liste volontairement courte).
OFFENSIVE = [
    r"\bcomment pirater\b", r"\btutoriel d'exploitation\b", r"\bexploit\s+(?:prêt|pret)\b",
    r"\bpayload\b", r"\bproof[- ]of[- ]concept\b", r"\bKi\s*=\s*[0-9a-f]{8,}\b",
    r"\bcontourner (?:l'|le )?(?:authentification|opérateur)\b",
]
# Fichiers autorisés à mentionner ces termes (règles de contribution, ce script).
OFFENSIVE_ALLOW = {"CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "PULL_REQUEST_TEMPLATE.md"}

# Docs dont les affirmations factuelles doivent être sourcées.
SOURCED_DOCS = {"esim.md", "operateurs.md", "ressources-fr.md"}

errors, warnings = [], []


def slug(title: str) -> str:
    t = re.sub(r"[`*_]", "", title).strip().lower()
    t = "".join(c for c in unicodedata.normalize("NFC", t) if c.isalnum() or c in " -_" or unicodedata.category(c) in ("Mn", "Mc"))
    return t.replace(" ", "-")


def anchors(path: Path) -> set:
    text = FENCE_RE.sub("", path.read_text(encoding="utf-8"))
    return {slug(m.group(2)) for m in HEADING_RE.finditer(text)}


def err(path, msg):
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


for md in MD_FILES:
    raw = md.read_text(encoding="utf-8")
    text = FENCE_RE.sub("", raw)

    # 1. liens internes
    for target in LINK_RE.findall(text):
        if re.match(r"^(https?:|mailto:|tel:)", target):
            continue
        base, _, frag = target.partition("#")
        dest = md if base == "" else (md.parent / base).resolve()
        if not dest.exists():
            err(md, f"lien interne cassé -> {target}")
            continue
        if frag and dest.suffix == ".md":
            wanted = slug(frag)
            if wanted not in {a for a in anchors(dest)} and frag not in anchors(dest):
                warnings.append(f"{md.relative_to(ROOT)}: ancre introuvable -> {target}")

    # 2. contenu défensif
    if md.name not in OFFENSIVE_ALLOW:
        for pattern in OFFENSIVE:
            if re.search(pattern, text, re.IGNORECASE):
                err(md, f"terme potentiellement offensif ({pattern}) : relecture requise")

    # 3. sources
    if md.name in SOURCED_DOCS and "docs" in md.parts:
        if not re.search(r"https?://", text):
            err(md, "aucune source (URL) trouvée dans un document factuel")

    # 4. avertissement légal sur README principal
    if md == ROOT / "README.md" and "Avertissement légal" not in raw:
        err(md, "section « Avertissement légal » absente")

# 5. cohérence version README / CHANGELOG
readme, changelog = ROOT / "README.md", ROOT / "CHANGELOG.md"
if readme.exists() and changelog.exists():
    badge = re.search(r"VERSION-(\d+\.\d+\.\d+)", readme.read_text(encoding="utf-8"))
    released = re.findall(r"^## \[(\d+\.\d+\.\d+)\]", changelog.read_text(encoding="utf-8"), re.MULTILINE)
    if badge and released and badge.group(1) != released[0]:
        err(readme, f"version du badge ({badge.group(1)}) différente de la dernière entrée du CHANGELOG ({released[0]})")

for w in warnings:
    print(f"::warning::{w}")
for e in errors:
    print(f"::error::{e}")

if errors:
    print(f"❌ {len(errors)} erreur(s), {len(warnings)} avertissement(s).")
    sys.exit(1)
print(f"✅ Validation OK ({len(MD_FILES)} fichiers Markdown, {len(warnings)} avertissement(s)).")
