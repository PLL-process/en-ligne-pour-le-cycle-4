#!/usr/bin/env bash
# Tire des rendus de generer.py les fichiers légers de la page (3e_C4.3, la station d'alerte en 3D).
#
#     bash assembler.sh DOSSIER_DES_RENDUS [DOSSIER_DE_TRAVAIL]
#
# 1. habiller.py assemble la vue large, la loupe du coffret et les pastilles (numéros de la figure « pièce par pièce »).
# 2. Ce script encode, dans le dossier du lot :
#   Films/station-alerte_3d.mp4              le film : H.264, 960 × 676, 7 s, muet, lisible dès le début du téléchargement
#   Films/station-alerte_3d.webm             le même en VP9, pour les navigateurs qui ne lisent pas le H.264
#   Images/station-alerte_3d.jpg             sa dernière image, sur le fond du film : l'affiche (n°176)
# Le bloc est caché à l'impression : le schéma annoté et la fiche A4 de la figure suffisent (moins de pages).
# Il faut python3 avec Pillow, et ffmpeg avec libx264 et libvpx-vp9 (variable FFMPEG, défaut : « ffmpeg »).
set -euo pipefail
rendus="${1:?dossier des rendus de generer.py}"
ici="$(cd "$(dirname "$0")" && pwd)"
lot="$(cd "$ici/../.." && pwd)"
travail="${2:-$(mktemp -d)}"
ffmpeg="${FFMPEG:-ffmpeg}"
mkdir -p "$lot/Films" "$lot/Images"
python3 "$ici/habiller.py" "$rendus" "$travail"
"$ffmpeg" -v error -y -i "$travail/station_compose.mp4" -an -c:v libx264 -preset veryslow -crf 24 -pix_fmt yuv420p \
  -profile:v main -level 3.1 -g 24 -movflags +faststart -map_metadata -1 -fflags +bitexact -flags:v +bitexact \
  "$lot/Films/station-alerte_3d.mp4"
"$ffmpeg" -v error -y -i "$travail/station_compose.mp4" -an -c:v libvpx-vp9 -crf 35 -b:v 0 -deadline good -cpu-used 1 -row-mt 1 \
  -pix_fmt yuv420p -g 24 -map_metadata -1 -fflags +bitexact "$lot/Films/station-alerte_3d.webm"
"$ffmpeg" -v error -y -i "$travail/station_complet_sombre.png" -q:v 4 -map_metadata -1 "$lot/Images/station-alerte_3d.jpg"
ls -l "$lot"/Films/station-alerte_3d.* "$lot"/Images/station-alerte_3d.jpg
