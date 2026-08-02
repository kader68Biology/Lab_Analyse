#!/usr/bin/env bash
# =============================================================================
#  Rattache les binaires aux releases v1.0-module3, v1.1 et v1.2
#  (v6.0 possède déjà ses 4 PDF d'évaluation).
# -----------------------------------------------------------------------------
#  Ce script n'a PAS besoin d'un clone à jour : il récupère chaque fichier
#  directement depuis son tag via l'API Git (*) dans un dossier temporaire,
#  vérifie l'empreinte git (SHA-1) contre l'arbre du tag, puis téléverse.
#
#  (*) L'API « git blobs » est utilisée plutôt que « contents » car celle-ci
#      ne renvoie plus le contenu base64 au-delà de 1 Mo (pages web du M1/M2).
#
#  Usage :  bash attach_all_assets.sh            # téléverse tout
#           bash attach_all_assets.sh --verify   # vérifie seulement, n'envoie rien
#  Prérequis : gh authentifié (gh auth status) avec droit d'écriture sur le dépôt,
#              et accès réseau à api.github.com ET uploads.github.com.
# =============================================================================
set -euo pipefail

REPO="kader68Biology/Lab_Analyse"
UPLOAD=1
[ "${1:-}" = "--verify" ] && UPLOAD=0

# --- Listes des fichiers à rattacher, par tag ---------------------------------

FILES_v10_module3=(
  modules/module03_spectrophotometrie/output/M3_Cours_Spectrophotometrie.docx
  modules/module03_spectrophotometrie/output/M3_TD_Spectrophotometrie.docx
  modules/module03_spectrophotometrie/output/M3_TP_Spectrophotometrie.docx
  modules/module03_spectrophotometrie/output/M3_Diaporama_Spectrophotometrie.pptx
  modules/module03_spectrophotometrie/web/M3_Cours_Interactif.html
  modules/module03_spectrophotometrie/audit/M3_Audit_Oral_Transcrit.docx
)

FILES_v11=(
  modules/module03_spectrophotometrie/evaluation/output/M3_CC1_Sujet.pdf
  modules/module03_spectrophotometrie/evaluation/output/M3_CC1_Corrige.pdf
  modules/module03_spectrophotometrie/evaluation/output/M3_CC2_Sujet.pdf
  modules/module03_spectrophotometrie/evaluation/output/M3_CC2_Corrige.pdf
  modules/module03_spectrophotometrie/evaluation/output/M3_ExamenFinal_Sujet.pdf
  modules/module03_spectrophotometrie/evaluation/output/M3_ExamenFinal_Corrige.pdf
  modules/module04_spectro_atomique/evaluation/output/M4_CC1_Sujet.pdf
  modules/module04_spectro_atomique/evaluation/output/M4_CC1_Corrige.pdf
  modules/module04_spectro_atomique/evaluation/output/M4_ExamenFinal_Sujet.pdf
  modules/module04_spectro_atomique/evaluation/output/M4_ExamenFinal_Corrige.pdf
)

FILES_v12=(
  modules/module01_Laboratoire/eval/M1_CC1_Sujet.pdf
  modules/module01_Laboratoire/eval/M1_CC1_Corrige.pdf
  modules/module01_Laboratoire/eval/M1_ExamenFinal_Sujet.pdf
  modules/module01_Laboratoire/eval/M1_ExamenFinal_Corrige.pdf
  modules/module01_Laboratoire/output/M1_Cours_Securite.docx
  modules/module01_Laboratoire/output/M1_TD_Securite.docx
  modules/module01_Laboratoire/output/M1_TP_Securite.docx
  modules/module01_Laboratoire/output/M1_Diaporama_Securite.pptx
  modules/module01_Laboratoire/web/M1_Cours_Interactif.html
  modules/module01_Laboratoire/audit/M1_Audit_Oral_Transcrit.docx
  modules/module02_centrifugation/eval/M2_CC1_Sujet.pdf
  modules/module02_centrifugation/eval/M2_CC1_Corrige.pdf
  modules/module02_centrifugation/eval/M2_ExamenFinal_Sujet.pdf
  modules/module02_centrifugation/eval/M2_ExamenFinal_Corrige.pdf
  modules/module02_centrifugation/output/M2_Cours_Centrifugation.docx
  modules/module02_centrifugation/output/M2_TD_Centrifugation.docx
  modules/module02_centrifugation/output/M2_TP_Centrifugation.docx
  modules/module02_centrifugation/output/M2_Diaporama_Centrifugation.pptx
  modules/module02_centrifugation/web/M2_Cours_Interactif.html
  modules/module02_centrifugation/audit/M2_Audit_Oral_Transcrit.docx
)

# --- Pré-vérification réseau --------------------------------------------------

if [ "$UPLOAD" -eq 1 ]; then
  echo "→ Test de connectivité vers uploads.github.com …"
  if ! code="$(curl -sS -o /dev/null -m 10 -w '%{http_code}' https://uploads.github.com 2>/dev/null)" \
     || [ "$code" = "000" ]; then
    cat <<'EOF' >&2

──────────────────────────────────────────────────────────────────────────
  HÔTE INACCESSIBLE : uploads.github.com
──────────────────────────────────────────────────────────────────────────
  La connexion TLS vers uploads.github.com est interrompue avant même la
  poignée de main (signe d'un filtrage réseau : entreprise, université,
  VPN ou sandbox), alors que api.github.com répond normalement.

  Sans cet hôte, aucun client (gh, curl, navigateur en ligne de commande)
  ne peut attacher de binaires à une release.

  Pistes, dans l'ordre :

  1. Relancer ce script depuis une autre connexion — un partage 4G suffit.
  2. Ou téléverser à la main dans le navigateur (onglet « Assets » de
     chaque release) : https://github.com/kader68Biology/Lab_Analyse/releases
  3. Relancer d'abord avec « --verify » pour produire les fichiers vérifiés.
──────────────────────────────────────────────────────────────────────────
EOF
    exit 1
  fi
fi

# --- Traitement ----------------------------------------------------------------

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

traite_release() {
  local tag="$1"; shift
  local -n fichiers=$1
  local dir="$TMP/$tag"
  mkdir -p "$dir"

  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo "→ Release $tag — ${#fichiers[@]} fichiers"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

  # Arbre complet du tag : chemin → SHA de blob
  local arbre
  arbre="$(gh api "repos/$REPO/git/trees/$tag?recursive=1" \
             --jq '.tree[] | select(.type=="blob") | "\(.path)\t\(.sha)"')"

  echo "→ Téléchargement et vérification des empreintes git …"
  local chemins_televerser=()
  local p sha attendu local_sha nom
  for p in "${fichiers[@]}"; do
    nom="$(basename "$p")"
    attendu="$(grep -F "$p"$'\t' <<<"$arbre" | cut -f2)"
    if [ -z "$attendu" ]; then
      echo "   ✗ $p : absent du tag $tag" >&2
      exit 1
    fi
    gh api "repos/$REPO/git/blobs/$attendu" --jq '.content' | base64 -d > "$dir/$nom"
    local_sha="$(git hash-object "$dir/$nom")"
    if [ "$local_sha" != "$attendu" ]; then
      echo "   ✗ $p : SHA différent — téléchargement corrompu, abandon." >&2
      exit 1
    fi
    printf '   ✓ %-36s %9s octets\n' "$nom" "$(stat -c%s "$dir/$nom")"
    chemins_televerser+=("$dir/$nom")
  done

  # Les doublons de noms entre tags (ex. aucun prévu) sont isolés par dossier $dir.
  if [ "$UPLOAD" -eq 1 ]; then
    echo "→ Téléversement vers la release $tag …"
    gh release upload "$tag" "${chemins_televerser[@]}" --clobber --repo "$REPO"
  else
    echo "→ (mode --verify) aucun téléversement."
  fi

  echo "→ Assets de la release $tag :"
  gh release view "$tag" --repo "$REPO" --json assets \
    --jq '.assets[] | "   • \(.name)  \(.size) octets"' || true
  echo
}

traite_release "v1.0-module3" FILES_v10_module3
traite_release "v1.1"         FILES_v11
traite_release "v1.2"         FILES_v12

echo "Terminé : https://github.com/$REPO/releases"
