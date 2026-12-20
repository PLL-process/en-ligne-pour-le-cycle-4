"""Banc : le document près des questions, et l'épinglé « 📌 Revoir le cas et le document » (règle d'or n°375, 28/11/2026).

Pascal, le 28/11/2026 : « quand je regarde les questions, je ne me souviens plus du contexte… parce que ce n'est pas dans
la même fenêtre ». Dans une page d'atelier ou un cahier, le document d'un exercice se pose juste au-dessus de ses
questions, et la situation et le document s'épinglent en haut de l'écran pendant les questions (`moteur.epingle`).
Une séquence n'en reçoit rien : son mode mission montre la ressource à chaque question (n°331).

    python3 tests_epingle.py      # sortie 0 si tout passe, 1 sinon, 2 si l'outil ou le navigateur ne se charge pas
"""
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
try:
    import moteur as M
    M.epingle, M.suffixer_ids
    from playwright.sync_api import sync_playwright
except Exception as err:  # noqa: BLE001
    print("⛔ EN PANNE : moteur.epingle, moteur.suffixer_ids ou Playwright introuvable (%s)" % err)
    raise SystemExit(2)

RES = []


def t(nom, ok, detail=""):
    RES.append(bool(ok))
    print(("✔ " if ok else "✘ ") + nom + ("" if ok else "\n   " + str(detail)[:300]))


# ── la copie ne partage aucun identifiant avec l'original ────────────────────────────────────────────────────────
svg = ('<svg aria-labelledby="t1 d1"><title id="t1">T</title><desc id="d1">D</desc><defs><marker id="m" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8"/></defs>'
       '<path marker-end="url(#m)"/><use href="#m"/><a href="#ailleurs">x</a></svg><label for="c">c</label>')
s = M.suffixer_ids(svg, "-ep")
t("suffixer_ids : chaque id et chaque renvoi à lui prennent le suffixe",
  all(x in s for x in ('id="t1-ep"', 'id="d1-ep"', 'id="m-ep"', 'url(#m-ep)', 'href="#m-ep"', 'aria-labelledby="t1-ep d1-ep"')), s)
t("suffixer_ids : un renvoi vers un id qui n'est pas dans la copie ne change pas", 'href="#ailleurs"' in s and 'for="c"' in s, s)

# ── l'ordre et l'épinglé, à la source ────────────────────────────────────────────────────────────────────────────
EX = dict(id="x", titre="Essai", code="5e_C2.1", duree=5, objectif="o", production="p",
          intro="<p>Le cas.</p>", consigne="<p>La consigne.</p>", critere="c",
          documents=[dict(svg='<svg class="schema" aria-labelledby="sv-t"><title id="sv-t">S</title></svg>', legende="L")],
          widgets=[dict(type="choix", name="r", legende="Ta réponse", bonne="a", options=[("a", "A"), ("b", "B")])], correction=["c"])
h_at, _ = M.exercice(EX, 1, "u", "k", rapprocher=True)
h_seq, _ = M.exercice(EX, 1, "u", "k")
i = lambda h, x: h.find(x)  # noqa: E731
t("atelier : le document vient après la situation, la consigne et le critère, juste avant les questions",
  i(h_at, "La consigne") < i(h_at, '<figure') < i(h_at, 'class="epingle"') < i(h_at, "Ta réponse"), h_at[:400])
t("atelier : l'épinglé porte data-cas=\"epingle\", « 📌 Revoir le cas et le document », et une copie aux ids suffixés",
  'data-cas="epingle"' in h_at and "📌 Revoir le cas et le document" in h_at and 'id="sv-t-epingle"' in h_at
  and h_at.count('id="sv-t"') == 1)
t("séquence (sans rapprocher) : l'ordre d'avant, sans épinglé",
  i(h_seq, '<figure') < i(h_seq, "Le cas.") and "epingle" not in h_seq, h_seq[:300])
sans_doc = dict(EX, documents=[])
sans_rien = dict(EX, documents=[], intro="")
t("sans document : « 📌 Revoir le cas » ; sans document ni situation : « 📌 Revoir la consigne »",
  "📌 Revoir le cas<" in M.epingle(sans_doc, "u") and "📌 Revoir la consigne" in M.epingle(sans_rien, "u"))

# ── dans une vraie page ──────────────────────────────────────────────────────────────────────────────────────────
PAGE = ICI.parent / "fast" / "atelier_4e_fast.html"
if not PAGE.exists():
    print("⛔ EN PANNE : %s absente (lancer build.py)" % PAGE)
    raise SystemExit(2)
html = PAGE.read_text(encoding="utf-8")
ids = re.findall(r'\bid="([^"]+-epingle)"', html)
t("page : les ids de la copie épinglée sont uniques", ids and len(ids) == len(set(ids)), len(ids))

JS_LOIN = """() => { document.documentElement.style.scrollBehavior = 'auto';
  const s = [...document.querySelectorAll('section.exercice')].find(x => x.querySelector('details.epingle')
    && x.querySelectorAll('fieldset').length > 4);
  const fs = [...s.querySelectorAll('fieldset')].filter(f => f.getClientRects().length); const q = fs[fs.length - 1];
  scrollTo({ top: q.getBoundingClientRect().bottom + scrollY - innerHeight + 10, behavior: 'instant' });
  const e = s.querySelector('details.epingle'), n = document.getElementById('navharm');
  const re = e.getBoundingClientRect(), rq = q.getBoundingClientRect(), rn = n.getBoundingClientRect();
  return { haut: Math.round(re.top), sousNav: re.top >= rn.bottom - 1, auDessus: re.bottom <= rq.top + 1,
           loin: Math.round(rq.top - s.querySelector('figure.figure').getBoundingClientRect().top) }; }"""
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, hgt in ((390, 664), (1024, 576)):
            ctx = b.new_context(viewport={"width": w, "height": hgt}, is_mobile=w < 600)
            pg = ctx.new_page()
            err = []
            pg.on("pageerror", lambda e: err.append(str(e)))
            pg.goto(PAGE.as_uri())
            pg.wait_for_timeout(200)
            r = pg.evaluate(JS_LOIN)
            t("%d px : la dernière question, loin du document (%s px), a l'épinglé au-dessus d'elle, sous la navigation"
              % (w, r["loin"]), r["loin"] > hgt and r["sousNav"] and r["auDessus"], r)
            pg.evaluate("() => { const e = [...document.querySelectorAll('details.epingle')].find(x => x.getBoundingClientRect().top < 120); e.open = true; }")
            v = pg.evaluate("() => { const e = [...document.querySelectorAll('details.epingle')].find(x => x.open);"
                            " const f = e.querySelector('figure'), c = e.querySelector('.epingle-corps');"
                            " return { fig: !!f && f.getClientRects().length > 0, max: c.getBoundingClientRect().height <= innerHeight * .5 + 2,"
                            " clavier: c.tabIndex === 0 }; }")
            t("%d px : ouvert, il montre le document, dans une boîte de la moitié de l'écran au plus, prise au clavier" % w,
              all(v.values()), v)
            pg.emulate_media(media="print")
            imp = pg.evaluate("() => [...document.querySelectorAll('details.epingle')].every(e => getComputedStyle(e).display === 'none')")
            pg.emulate_media(media="screen")
            t("%d px : à l'impression, aucun épinglé" % w, imp)
            pg.evaluate("() => document.body.classList.add('ms')")
            ms = pg.evaluate("() => [...document.querySelectorAll('details.epingle')].every(e => getComputedStyle(e).display === 'none')")
            t("%d px : en mode mission (la ressource est à chaque écran, n°331), aucun épinglé" % w, ms)
            t("%d px : zéro erreur JavaScript" % w, not err, err)
            ctx.close()
        b.close()
except Exception as err:  # noqa: BLE001
    print("⛔ EN PANNE : le navigateur n'a pas pu jouer la page (%s)" % err)
    raise SystemExit(2)

n = sum(RES)
print("%d / %d" % (n, len(RES)))
raise SystemExit(0 if n == len(RES) else 1)
