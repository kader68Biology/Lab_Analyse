#!/usr/bin/env bash
# =============================================================================
#  Rattache les 4 PDF d'évaluation du module 6 à la release v6.0.
# -----------------------------------------------------------------------------
#  Ce script n'a PAS besoin d'un clone à jour : il récupère les PDF directement
#  depuis le tag v6.0 via l'API GitHub, dans un dossier temporaire, puis les
#  téléverse. Il peut donc être lancé depuis n'importe quel répertoire.
#
#  Usage :  bash attach_v6_assets.sh
#  Prérequis : gh authentifié (gh auth status) avec droit d'écriture sur le dépôt.
# =============================================================================
set -euo pipefail

REPO="kader68Biology/Lab_Analyse"
TAG="v6.0"
SRC="modules/module06_electrophorese/evaluation/output"
FICHIERS=(
  M6_CC1_Sujet.pdf
  M6_CC1_Corrige.pdf
  M6_ExamenFinal_Sujet.pdf
  M6_ExamenFinal_Corrige.pdf
)

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "→ Récupération des PDF depuis le tag $TAG …"
for f in "${FICHIERS[@]}"; do
  gh api "repos/$REPO/contents/$SRC/$f?ref=$TAG" --jq '.content' \
    | tr -d '\n' | base64 -d > "$TMP/$f"

  # Vérification d'intégrité : le SHA git du fichier doit correspondre au dépôt.
  local_sha="$(git hash-object "$TMP/$f")"
  remote_sha="$(gh api "repos/$REPO/contents/$SRC/$f?ref=$TAG" --jq '.sha')"
  if [ "$local_sha" != "$remote_sha" ]; then
    echo "   ✗ $f : SHA différent — téléchargement corrompu, abandon." >&2
    exit 1
  fi
  printf '   ✓ %-28s %s octets\n' "$f" "$(stat -c%s "$TMP/$f")"
done

echo "→ Téléversement vers la release $TAG …"
gh release upload "$TAG" "${FICHIERS[@]/#/$TMP/}" --clobber --repo "$REPO"

echo "→ Assets à présent attachés :"
gh release view "$TAG" --repo "$REPO" --json assets \
  --jq '.assets[] | "   • \(.name)  \(.size) octets"'

echo
echo "Terminé : https://github.com/$REPO/releases/tag/$TAG"
