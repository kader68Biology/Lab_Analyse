#!/usr/bin/env bash
# =============================================================================
#  Téléverse les 4 PDF d'évaluation du module 6 vers la release v6.0.
# -----------------------------------------------------------------------------
#  À LANCER DEPUIS LE DOSSIER QUI CONTIENT DÉJÀ LES PDF, par exemple :
#     cd ~/Lab_Analyse/modules/module06_electrophorese/evaluation/output
#     bash upload_local_pdf.sh
#
#  Ce script :
#    • n'a PAS besoin d'être dans un dépôt git   (option --repo explicite)
#    • ne télécharge RIEN                        (utilise les PDF déjà présents)
#    • vérifie les empreintes SHA-256 avant envoi
# =============================================================================
set -uo pipefail

REPO="kader68Biology/Lab_Analyse"
TAG="v6.0"

# Empreintes SHA-256 de référence, relevées sur le tag v6.0.
declare -A ATTENDU=(
  [M6_CC1_Sujet.pdf]=d732c8f65d7fe982791ecf12effe9c1e1952b28b5892e3e448c20793b964375c
  [M6_CC1_Corrige.pdf]=6fed6bcaec99008cf6d1587faea6991cb72b7145b39149dd3ae54c108b609b12
  [M6_ExamenFinal_Sujet.pdf]=be375c644b6cece494a0048d6162b009ffad87722fc636c24face64208b6e0da
  [M6_ExamenFinal_Corrige.pdf]=a06618092c0e756b3ecf31562e85a60157265d759be2c0cfbb4f3fec99e0d65e
)

echo "→ Vérification des PDF présents dans : $PWD"
manquant=0
for f in "${!ATTENDU[@]}"; do
  if [ ! -f "$f" ]; then
    echo "   ✗ $f : absent de ce dossier"
    manquant=1
    continue
  fi
  reel="$(sha256sum "$f" | cut -d' ' -f1)"
  if [ "$reel" = "${ATTENDU[$f]}" ]; then
    printf '   ✓ %-28s %6s octets\n' "$f" "$(stat -c%s "$f")"
  else
    printf '   ! %-28s empreinte différente du tag %s\n' "$f" "$TAG"
    echo "     (fichier probablement régénéré localement — envoi tout de même)"
  fi
done

if [ "$manquant" -eq 1 ]; then
  echo
  echo "Des fichiers manquent. Placez-vous dans le dossier :" >&2
  echo "  modules/module06_electrophorese/evaluation/output" >&2
  exit 1
fi

echo
echo "→ Téléversement vers la release $TAG (dépôt $REPO) …"
echo "   Si cette étape expire, voir la note « i/o timeout » plus bas."

if gh release upload "$TAG" \
     M6_CC1_Sujet.pdf \
     M6_CC1_Corrige.pdf \
     M6_ExamenFinal_Sujet.pdf \
     M6_ExamenFinal_Corrige.pdf \
     --clobber --repo "$REPO"; then
  echo
  echo "→ Assets à présent attachés à la release :"
  gh release view "$TAG" --repo "$REPO" --json assets \
    --jq '.assets[] | "   • \(.name)  \(.size) octets"'
  echo
  echo "Terminé : https://github.com/$REPO/releases/tag/$TAG"
else
  cat <<'EOF'

──────────────────────────────────────────────────────────────────────────
  ÉCHEC DU TÉLÉVERSEMENT
──────────────────────────────────────────────────────────────────────────
  Si le message contient « i/o timeout » ou « dial tcp », c'est un problème
  de réseau local, pas un problème de fichiers ni de droits.

  Pistes, dans l'ordre :

  1. Tester la connectivité :
        curl -sS -o /dev/null -w '%{http_code}\n' https://api.github.com
        curl -sS -o /dev/null -w '%{http_code}\n' https://uploads.github.com

  2. Si le réseau filtre GitHub (réseau d'entreprise, université, VPN),
     réessayer depuis une autre connexion — un partage 4G suffit.

  3. En dernier recours, téléverser à la main via le navigateur :
        https://github.com/kader68Biology/Lab_Analyse/releases/tag/v6.0
     → bouton « Edit release » → glisser-déposer les 4 PDF → « Update release »
──────────────────────────────────────────────────────────────────────────
EOF
  exit 1
fi
