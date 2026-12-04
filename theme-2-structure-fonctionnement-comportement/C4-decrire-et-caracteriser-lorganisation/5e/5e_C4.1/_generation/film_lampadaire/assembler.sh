#!/usr/bin/env bash
# Tire des rendus de generer.py les fichiers légers de la page (5e_C4.1, le lampadaire en 3D).
#
#     bash assembler.sh DOSSIER_DES_RENDUS [DOSSIER_DE_TRAVAIL] [--sans-numeros]
#
# Avec --sans-numeros : la version sans pastilles, posée dans 5e_C5.1 et 5e_C6.1 (fichiers `lampadaire_3d_sans_numeros`).
# 1. habiller.py assemble la vue large, la loupe du coffret et les pastilles (numéros de la figure « pièce par pièce »).
# 2. Ce script encode, dans le dossier du lot :
#   Films/lampadaire_3d.mp4                  le film : H.264, 960 × 676, 8 s, muet, lisible dès le début du téléchargement
#   Films/lampadaire_3d.webm                 le même en VP9, pour les navigateurs qui ne lisent pas le H.264
#   Images/lampadaire_3d.jpg                 sa dernière image, sur le fond du film : l'affiche (n°176)
# Le bloc est caché à l'impression : le schéma annoté et la fiche A4 de la figure suffisent (moins de pages).
# Il faut python3 avec Pillow, et ffmpeg avec libx264 et libvpx-vp9 (variable FFMPEG, défaut : « ffmpeg »).
set -euo pipefail
rendus="${1:?dossier des rendus de generer.py}"
ici="$(cd "$(dirname "$0")" && pwd)"
lot="$(cd "$ici/../.." && pwd)"
travail="${2:-$(mktemp -d)}"
option="${3:-}"
nom="lampadaire_3d"
[ "$option" = "--sans-numeros" ] && nom="lampadaire_3d_sans_numeros"
ffmpeg="${FFMPEG:-ffmpeg}"
mkdir -p "$lot/Films" "$lot/Images"
python3 "$ici/habiller.py" "$rendus" "$travail" $option
"$ffmpeg" -v error -y -i "$travail/lampadaire_compose.mp4" -an -c:v libx264 -preset veryslow -crf 24 -pix_fmt yuv420p \
  -profile:v main -level 3.1 -g 24 -movflags +faststart -map_metadata -1 -fflags +bitexact -flags:v +bitexact \
  "$lot/Films/$nom.mp4"
"$ffmpeg" -v error -y -i "$travail/lampadaire_compose.mp4" -an -c:v libvpx-vp9 -crf 35 -b:v 0 -deadline good -cpu-used 1 -row-mt 1 \
  -pix_fmt yuv420p -g 24 -map_metadata -1 -fflags +bitexact "$lot/Films/$nom.webm"
"$ffmpeg" -v error -y -i "$travail/lampadaire_complet_sombre.png" -q:v 4 -map_metadata -1 "$lot/Images/$nom.jpg"
ls -l "$lot/Films/$nom".* "$lot/Images/$nom.jpg"
