# -*- coding: utf-8 -*-
"""Lit commande.json et partage les images entre les machines (voir .github/workflows/films-realistes.yml).
commande.json : {"films": ["mbot"], "ech": 16, "w": 960, "h": 676, "par_lot": 60} ; "de" et "a" (facultatifs) : seulement ces images, pour un essai sans film.
"reprise" (facultatif) : {"jardin": {"run": 51443319837, "faits": [0, 60]}} : ces lots de ce film ont déjà été calculés par cet essai-là, on les y reprend
(« "faits": "tous" » : aucune image à calculer, seulement les étiquettes, la voix et la vidéo)."""
import json, pathlib, re
D = pathlib.Path(__file__).resolve().parent; C = json.loads((D / "commande.json").read_text(encoding="utf-8")); lots, films, sources = [], C["films"], {}
for f in films:
    if not re.fullmatch(r"[a-z_]{2,30}", f): raise SystemExit("nom de film refusé : " + f)
    sources[f] = json.loads((D.parent / "films" / f / "film.json").read_text(encoding="utf-8")).get("images_de", f)
    if sources[f] != f: continue                                  # mêmes images qu'un autre film, autres étiquettes : rien à recalculer
    T = json.loads((D / f / "temps.json").read_text(encoding="utf-8")); n = round(T.get("video", T["duree"] + T.get("accroche", 0)) * 25); p = int(C.get("par_lot", 60))
    lots += [{"film": f, "de": i, "a": min(i + p, n), "ech": int(C.get("ech", 16)), "w": int(C.get("w", 960)), "h": int(C.get("h", 676))} for i in range(0, n, p)]
rep = C.get("reprise") or {}; deja = lambda f: rep.get(f, {}).get("faits", []); lots = [l for l in lots if deja(l["film"]) != "tous" and l["de"] not in deja(l["film"])]
if len(lots) > 250: raise SystemExit("trop de lots (%d) : augmenter par_lot" % len(lots))
print("films=" + json.dumps(films)); print("sources=" + json.dumps(sources)); print("lots=" + json.dumps(lots)); print("reprise=" + json.dumps({f: str(int(rep[f]["run"])) if f in rep else "" for f in sorted(set(sources.values()))}))
