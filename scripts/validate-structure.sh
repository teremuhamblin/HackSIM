#!/usr/bin/env bash
# Vérifie la présence des fichiers attendus pour HackSIM v1.1.0
set -euo pipefail

REQUIRED=(
  README.md ROADMAP.md CHANGELOG.md LICENSE lychee.toml .gitignore .gitattributes
  .github/CODEOWNERS .github/CODE_OF_CONDUCT.md .github/CONTRIBUTING.md
  .github/FUNDING.yml .github/PULL_REQUEST_TEMPLATE.md .github/SECURITY.md
  .github/dependabot.yml .github/workflows/security.yml .github/workflows/ci.yml
  .github/ISSUE_TEMPLATE/01-correction.yml
  .github/ISSUE_TEMPLATE/02-proposition.yml
  .github/ISSUE_TEMPLATE/03-signalement-contenu.yml
  .github/ISSUE_TEMPLATE/04-esim-operateur.yml
  .github/ISSUE_TEMPLATE/config.yml
  docs/README.md docs/STRUCTURE.md docs/attaques.md docs/esim.md
  docs/protection.md docs/incident-response.md docs/operateurs.md
  docs/glossaire.md docs/ressources-fr.md
)

missing=0
for f in "${REQUIRED[@]}"; do
  if [[ ! -s "$f" ]]; then
    echo "::error file=$f::Fichier manquant ou vide : $f"
    missing=$((missing+1))
  fi
done

if (( missing > 0 )); then
  echo "❌ $missing fichier(s) manquant(s) ou vide(s)."
  exit 1
fi
echo "✅ Structure conforme (${#REQUIRED[@]} fichiers)."
