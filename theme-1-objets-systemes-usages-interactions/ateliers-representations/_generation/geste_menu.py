#!/usr/bin/env python3
"""Le geste « choisir dans un menu », joué comme un élève — pour les bancs des ateliers.

Depuis le 21/12/2026 (`reserve_choix.js`, n°385–386), un menu déroulant d'un schéma ou d'un cahier des charges guidé
est remplacé à l'écran par une case à toucher et une réserve d'étiquettes : le `<select>` garde sa valeur, ses
événements et ses vérifications, mais il n'est plus visible. Un banc qui appelle `page.select_option` attend alors
trente secondes un menu que personne ne voit, et s'arrête (25/12/2026 : `banc_ateliers.py` après 4 contrôles,
`banc_rappels_cdc.py` après 40).

`choisir(page, selecteur, valeur)` fait ce que fait l'élève :
- le menu est visible : il choisit dans le menu ;
- le menu est remplacé : il touche la case, puis l'étiquette qui porte le texte de l'option (ou « Vider la case »
  pour la valeur vide), et il vérifie que le menu a bien pris la valeur — sinon il lève `AssertionError`.
Il ne pose jamais la valeur par script : un geste qui ne marche plus à l'écran doit faire échouer le banc.
"""

_ETIQUETTE = """([b, t]) => { let e = b; while (e && !e.querySelector('.re-reserve')) e = e.parentElement;
  if (!e) return null;
  const propre = x => x.textContent.replace(/\\s+/g, ' ').trim();
  return [...e.querySelectorAll('.re-reserve .re-etiquette')].find(x => !x.hidden && x.offsetParent !== null && propre(x) === t) || null; }"""
_VIDER = """b => { let e = b; while (e && !e.querySelector('.re-reserve')) e = e.parentElement;
  const v = e && e.querySelector('.re-reserve .re-effacer'); return v && !v.hidden && v.offsetParent !== null ? v : null; }"""


def choisir(page, selecteur, valeur):
    menu = page.locator(selecteur).first
    if menu.is_visible():
        page.select_option(selecteur, value=valeur)
        return "menu"
    ident = menu.evaluate("s => s.id || s.dataset.reserveCle || ''")
    case = page.locator('.re-cible[data-reserve-cible="%s"]' % ident).first
    assert ident and case.count(), "menu invisible et sans case à toucher : %s" % selecteur
    if menu.evaluate("s => s.value") == valeur:
        return "déjà"
    case.scroll_into_view_if_needed()
    case.click()
    if valeur == "":
        bouton = page.evaluate_handle(_VIDER, case.element_handle()).as_element()
        assert bouton, "« Vider la case » introuvable pour %s" % selecteur
    else:
        texte = menu.evaluate("(s, v) => { const o = [...s.options].find(o => o.value === v); return o ? o.textContent.replace(/\\s+/g, ' ').trim() : null; }", valeur)
        assert texte is not None, "aucune option de valeur « %s » dans %s" % (valeur, selecteur)
        bouton = page.evaluate_handle(_ETIQUETTE, [case.element_handle(), texte]).as_element()
        assert bouton, "étiquette « %s » introuvable dans la réserve de %s" % (texte, selecteur)
    bouton.click()
    pris = menu.evaluate("s => s.value")
    assert pris == valeur, "la case a pris « %s » au lieu de « %s » (%s)" % (pris, valeur, selecteur)
    return "étiquette"


def remplace(page, selecteur):
    """Vrai si le menu est remplacé à l'écran par une case à toucher (réserve d'étiquettes)."""
    menu = page.locator(selecteur).first
    return (not menu.is_visible()) and page.locator('.re-cible[data-reserve-cible="%s"]' % menu.evaluate("s => s.id || s.dataset.reserveCle || ''")).count() > 0


_QUI = """() => { const a = document.activeElement; return a ? {cible: a.dataset.reserveCible || '', classe: a.className || '',
    texte: (a.textContent || '').replace(/\\s+/g, ' ').trim(), contour: getComputedStyle(a).outlineStyle} : null; }"""


def clavier_cases(page, premier, second):
    """Le tableau à étiquettes, au clavier seulement. Rend (Tab mène à la case suivante ?, le choix change ?, la case
    l'écrit ?, style du contour de la case qui a le focus). Tab, Entrée, Tab, Entrée : aucun clic."""
    ids = [page.locator(s).first.evaluate("s => s.id || s.dataset.reserveCle") for s in (premier, second)]
    page.focus('.re-cible[data-reserve-cible="%s"]' % ids[0])
    page.keyboard.press("Tab")
    q = page.evaluate(_QUI)
    tab = bool(q) and q["cible"] == ids[1]
    avant = page.locator(second).first.evaluate("s => s.value")
    page.focus('.re-cible[data-reserve-cible="%s"]' % ids[1])
    page.keyboard.press("Enter")          # la case s'ouvre : ses étiquettes s'offrent
    page.wait_for_timeout(80)
    atteinte = None
    for _ in range(30):                   # jusqu'à une étiquette qui n'est pas le choix en cours
        q = page.evaluate(_QUI)
        if q and "re-etiquette" in q["classe"]:
            texte_en_cours = page.locator(second).first.evaluate("s => s.value ? s.options[s.selectedIndex].textContent.replace(/\\s+/g, ' ').trim() : ''")
            if q["texte"] != texte_en_cours:
                atteinte = q["texte"]
                break
        page.keyboard.press("Tab")
    if atteinte is None:
        return tab, False, False, "aucune étiquette atteinte au clavier"
    page.keyboard.press("Enter")
    page.wait_for_timeout(80)
    apres, ecrit = page.locator(second).first.evaluate(
        "s => [s.value, s.value ? s.options[s.selectedIndex].textContent.replace(/\\s+/g, ' ').trim() : '']")
    q = page.evaluate(_QUI) or {}
    return tab, apres != avant and ecrit == atteinte, q.get("cible") == ids[1] and q.get("texte") == ecrit, q.get("contour", "")


_PAPIER = """([n1, n2]) => { const a = document.getElementsByName(n1)[0], b = document.getElementsByName(n2)[0];
  const cache = e => !e || getComputedStyle(e).display === 'none';
  const racine = (() => { let e = a; while (e && !e.querySelector('.re-papier')) e = e.parentElement; return e; })();
  const papier = racine && racine.querySelector('.re-papier'), txt = papier ? papier.textContent.replace(/\\s+/g, ' ') : '';
  const options = [...new Set([a, b].flatMap(s => [...s.options].filter(o => o.value).map(o => o.textContent.replace(/\\s+/g, ' ').trim())))];
  const cellule = s => s.closest('td') || s.closest('.menu-case') || s.parentElement;
  const vide = s => { const c = cellule(s), r = c.getBoundingClientRect(); const dit = s.value ? s.options[s.selectedIndex].textContent.trim() : null;
    return r.height >= 24 && r.width >= 40 && !(dit && c.innerText.includes(dit)); };
  const vu = s => { const c = cellule(s), r = c.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height), s.value ? s.options[s.selectedIndex].textContent.trim() : '', c.innerText.replace(/\\s+/g, ' ').slice(0, 70)]; };
  return { vu: [vu(a), vu(b)], menus: cache(a) && cache(b), cases: [a, b].every(s => cache(s.parentElement.querySelector('.re-cible'))),
           reserve: [...(racine ? racine.querySelectorAll('.re-reserve') : [])].every(cache),
           place: vide(a) && vide(b), liste: !!papier && getComputedStyle(papier).display !== 'none' && papier.getBoundingClientRect().height > 0,
           manquent: options.filter(o => !txt.includes(o)),
           // 26/12/2026 : une réponse longue réserve 2 lignes (17 mm, 64 px) ou 3 (25 mm, 94 px) à l'impression.
           courtes: [...(racine ? racine.querySelectorAll('td.case-menu') : [])].filter(td => { const h = td.getBoundingClientRect().height;
             const longue = Math.max(0, ...[...td.querySelectorAll('select option')].filter(o => o.value).map(o => o.textContent.trim().length));
             return h > 0 && h < (longue > 38 ? 92 : longue > 18 ? 62 : 24); }).map(td => [td.dataset.col || '', Math.round(td.getBoundingClientRect().height)]) }; }"""


def papier_vierge(page, premier, second):
    """À l'impression, un tableau à étiquettes sort vierge pour le travail écrit (préférence de Pascal) : ni menu, ni
    case à toucher, ni réserve ; chaque case laisse la place d'écrire (2 ou 3 lignes quand la réponse est longue), même celle où l'élève avait choisi à l'écran ;
    la liste des étiquettes s'imprime sous le tableau. Rend (tout est bon ?, le détail)."""
    d = page.evaluate(_PAPIER, [premier, second])
    return d["menus"] and d["cases"] and d["reserve"] and d["place"] and d["liste"] and not d["manquent"] and not d["courtes"], d
