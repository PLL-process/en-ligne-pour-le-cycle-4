#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cuire.py — étape 2 de l'objet 3D réaliste : la lumière indirecte, calculée une fois pour toutes, rangée dans les sommets.
    python3 cuire.py <sortie> [--rayons 384] [--max 150000] [--finesse 0.10]      (pip install embreex numpy scipy pillow)
Lit <sortie>/brut.json et brut.bin (exporter.mjs) ; écrit cuit.json, cuit.bin, sol.png, que lit emballer.mjs.

Ce qui est fait :
 1. les sommets sont soudés ; chaque pièce de bois reçoit son fil dans sa longueur, et son morceau de photo à elle ;
 2. les faces se découpent là où la lumière change (près des contacts), nulle part ailleurs : on compare la lumière au
    milieu de chaque arête à la moyenne de ses deux bouts ; les arêtes communes se coupent ensemble, sans fente ;
 3. par sommet : la part de ciel et de sol qu'il voit, et un premier rebond coloré (la terre rougit le bas du bois) → COLOR_0,
    RVB = lumière indirecte reçue ÷ ce qu'elle serait à découvert, en racine carrée ; A = la part de soleil (pour les
    postes lents, qui n'ont pas d'ombre calculée) ;
 4. l'ombre au sol (contact net, bord doux) → sol.png ;
 5. pour chaque numéro : de quelles directions on le voit (la vue n'a plus rien à calculer).
 6. si la figure a une coupe (`coupe` dans l'objet) : une seconde lumière, COLOR_1, l'objet ouvert en son milieu — sans elle, l'intérieur
    d'une borne serait noir —, et les morceaux fermés, seuls capables d'être bouchés et hachurés par la vue.
Une couche posée sur une autre ne se noircit pas : un rayon ignore ce qu'il rencontre avant `peau`. Un sommet enfoui dans une
autre pièce prend la lumière de ses voisins. Ce qui est transparent (verre, coque, eau) ne fait pas d'ombre."""
import argparse, base64, json, sys, time
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from embreex import rtcore_scene as rtcs
from embreex.mesh_construction import TriangleMesh

ICI = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
ap.add_argument("sortie", type=Path); ap.add_argument("--rayons", type=int); ap.add_argument("--max", type=int)
ap.add_argument("--finesse", type=float, help="écart de lumière qui fait couper une arête"); ap.add_argument("--sol-px", type=int)
a = ap.parse_args()
B = json.loads((a.sortie / "brut.json").read_text(encoding="utf-8"))
for k, v in {"rayons": 384, "max": 150000, "finesse": 0.10, "sol_px": 512, **(B.get("cuisson") or {})}.items():      # ce que l'objet demande (`cuisson`), sauf si la commande dit autre chose
    if getattr(a, k) is None: setattr(a, k, v)
BIN = (a.sortie / "brut.bin").read_bytes()
TABLE = json.loads((ICI / "matieres.json").read_text(encoding="utf-8")); FAM, GEN = TABLE["familles"], TABLE["genres"]
ECH = float(B.get("echelle") or 1); t0 = time.time()
lire = lambda q, t, n: None if q is None else np.frombuffer(BIN, t, q[1], q[0]).reshape(-1, n)
norme = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)
dire = lambda *x: print("  ", *x, flush=True)


# ───────────── les matières : une famille par vraie matière, la teinte dans les sommets ─────────────
def moyenne_image(k):
    from PIL import Image
    im = np.asarray(Image.open(a.sortie / "images" / (k + ".png")).convert("RGBA").resize((64, 64)), np.float32) / 255; c = im[..., :3]; c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return (c * im[..., 3:]).sum((0, 1)) / max(1e-6, im[..., 3].sum())


def ranger(k, m):
    """Le nom de la famille (une matière du .glb), et ce qu'elle a de propre."""
    g = m["genre"]; f = GEN.get(g, "grain"); d = {"base": f, "cote": 2 if m["s"] == 2 else 1}; rg = m.get("reglage") or {}
    if g == "eau" and rg.get("plein"): f = "verni"; d.update(base=f); m = dict(m, o=1, t=0, r=max(m["r"], 0.12))
    if f in ("clair", "eau"):
        d.update(o=m["o"], r=m["r"], ordre=m["ordre"], centre=rg.get("centre", m["o"] * 0.6), bord=rg.get("bord", min(1.0, m["o"] * 2.2 + 0.25)), p=rg.get("p", 2.0), c=m["c"]); return "%s-%s" % (f, k), d
    if f == "lueur":
        if m.get("i_map"): d["image"] = m["i_map"]["i"]; d["force"] = rg.get("gain", 0.9); return "ecran-" + m["i_map"]["i"], d
        d["e"] = m["e"]; return "lueur-" + "-".join("%.2f" % x for x in m["e"]), d
    if f == "terre" and rg.get("photo"): d["photo"] = rg["photo"]
    if "photo" in FAM[f]: return f + ("-" + d["photo"] if d.get("photo") and d["photo"] != FAM[f]["photo"] else "") + ("" if d["cote"] == 1 else "-2"), d
    if m.get("i_map") or m.get("i_bump") or m.get("i_normal"):                              # une image dessinée (carte, étiquette)
        for q in ("i_map", "i_bump", "i_normal", "i_rug", "i_met", "i_alpha"):
            if m.get(q): d[q] = m[q]["i"]
        d.update(bs=m["bs"], at=m["at"], o=m["o"], t=m["t"], ordre=m["ordre"], **({"px": rg["px"]} if rg.get("px") else {})); return "%s-%s" % (f, m.get("i_map", m.get("i_bump", m.get("i_normal")))["i"]), d
    return f + ("" if d["cote"] == 1 else "-2"), d


familles, lots = {}, []
for nom, q in B["pieces"].items():
    for l in q["lots"]:
        m = B["matieres"][l["m"]]; f, d = ranger(l["m"], m); base = FAM[d["base"]]
        P, N, U, C, I = lire(l["p"], np.float32, 3).astype(np.float64), lire(l["n"], np.float32, 3).astype(np.float64), lire(l["u"], np.float32, 2), lire(l["c"], np.float32, 3), lire(l["i"], np.uint32, 3).astype(np.int64)
        if l.get("plat"):                                                     # à facettes (cailloux, mottes) : la vue les calcule, les sommets restent partagés
            f += "-plat"; familles.setdefault(f, dict(d, plat=1)); d = familles[f]; pr, inv = np.unique(np.round(P / 1e-6).astype(np.int64), axis=0, return_index=True, return_inverse=True)[1:]; P, U, C, I = P[pr], None if U is None else U[pr], None if C is None else C[pr], inv.ravel()[I]
            n = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); N = np.zeros_like(P); [np.add.at(N, I[:, j], n) for j in range(3)]; N = norme(N)
        else: familles.setdefault(f, d)
        lots.append({"piece": nom, "f": f, "m": m, "d": d, "base": base, "P": P, "N": N, "U": U if U is not None else np.zeros((len(P), 2), np.float32), "C": C if C is not None else np.ones((len(P), 3), np.float32), "I": I, "propre": bool(d.get("image") or d.get("i_map") or d.get("i_bump") or d.get("i_normal") or base.get("feuille"))})
tout = np.concatenate([l["P"] for l in lots]); lo, hi = tout.min(0), tout.max(0); R = float(np.linalg.norm(hi - lo) / 2); PEAU = 0.0016 * R; SOL = B.get("sol"); del tout


def unique_lignes(*cols):
    """Numéro de chaque ligne distincte (les colonnes sont déjà des entiers)."""
    M = np.concatenate([c.reshape(len(c), -1).astype(np.int64) for c in cols], 1); h = np.zeros(len(M), np.uint64)
    for j in range(M.shape[1]): h = (h ^ M[:, j].astype(np.uint64)) * np.uint64(0x9E3779B97F4A7C15); h ^= h >> np.uint64(29)
    _, premier, inv = np.unique(h, return_index=True, return_inverse=True); return premier, inv.ravel()


# ───────────── soudure, et coordonnées de texture en dizaines de centimètres ─────────────
def repere_morceau(P, I):
    """Les trois directions d'un morceau (une planche tournée garde les siennes), la plus longue d'abord."""
    n = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); s = np.linalg.norm(n, axis=1); n = n / np.maximum(s[:, None], 1e-12); k = np.round(np.where((n[:, :1] < -0.02) | ((np.abs(n[:, :1]) <= 0.02) & (n[:, 1:2] < -0.02)) | ((np.abs(n[:, :1]) <= 0.02) & (np.abs(n[:, 1:2]) <= 0.02) & (n[:, 2:] < 0)), -n, n) * 20).astype(np.int64)
    u, inv = np.unique(k, axis=0, return_inverse=True); w = np.bincount(inv.ravel(), s); o = np.argsort(-w); e1 = norme(u[o[0]].astype(float)); e2 = next((norme(u[i].astype(float)) for i in o[1:] if abs(norme(u[i].astype(float)) @ e1) < 0.08 and w[i] > 0.02 * w[o[0]]), None)
    if e2 is None: e2 = norme(np.cross(e1, [0, 1, 0] if abs(e1[1]) < 0.9 else [1, 0, 0]))
    A = np.array([e1, norme(e2 - e1 * (e2 @ e1)), np.zeros(3)]); A[2] = np.cross(A[0], A[1]); L = np.ptp(P[np.unique(I)] @ A.T, axis=0); return A[np.argsort(-L)]


rng = np.random.default_rng(5); VP, VN, VU, VW, VT, VR, T, TL, avant = [], [], [], [], [], [], [], [], 0
for k, l in enumerate(lots):
    P, N, U, C, I = l["P"], l["N"], l["U"], l["C"], l["I"]; propre = l["propre"]
    pr, inv = unique_lignes(np.round(P / (R * 2e-6)), np.round(N * 100), np.round(U * 4096) if propre else np.zeros((len(P), 1)), np.round(C * 255)); P, N, U, C, I = P[pr], N[pr], U[pr], C[pr], inv[I]
    s = np.linalg.norm(np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]), axis=1); I = I[(I[:, 0] != I[:, 1]) & (I[:, 1] != I[:, 2]) & (I[:, 2] != I[:, 0]) & (s > 1e-10 * R * R)]
    if not len(I): continue
    W, varie = np.zeros((len(P), 2)), np.ones(len(P))
    if not l["base"].get("feuille") and l["d"]["base"] not in ("lueur", "clair", "eau"):
        # projection à plat : chaque triangle regarde l'axe qui lui fait face ; un sommet partagé entre deux axes se dédouble
        _, pos = unique_lignes(np.round(P / (R * 2e-5))); ng = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); W3 = np.zeros((len(I), 3, 2))
        if l["base"].get("sens"):
            e = np.concatenate([I[:, [0, 1]], I[:, [1, 2]]]); nc, comp = connected_components(coo_matrix((np.ones(len(e)), (pos[e[:, 0]], pos[e[:, 1]])), (pos.max() + 1,) * 2), directed=False); ct = comp[pos[I[:, 0]]]; ordre = np.argsort(ct, kind="stable"); bornes = np.searchsorted(ct[ordre], np.arange(nc + 1)); axe = np.zeros(len(I), np.int64)
            for c in range(nc):
                tr = ordre[bornes[c]:bornes[c + 1]]
                if not len(tr): continue
                varie[I[tr]] = 1 + l["base"].get("varie", 0) * (rng.random() - 0.6); A = repere_morceau(P, I[tr]); x = np.argmax(np.abs(ng[tr] @ A.T), 1); q = P[I[tr]] @ A.T; dec = rng.random(2) * 9; axe[tr] = x + 3 * c
                W3[tr] = np.where((x == 0)[:, None, None], q[:, :, [1, 2]], np.where((x == 1)[:, None, None], q[:, :, [0, 2]], q[:, :, [0, 1]])) / ECH + dec
        elif l["d"].get("plat"): axe = np.ones(len(I), np.int64); W3 = P[I][:, :, [0, 2]] / ECH
        else:
            nm = N[I].sum(1); nm = np.where(np.linalg.norm(nm, axis=1, keepdims=True) > 0.3, nm, ng); axe = np.argmax(np.abs(nm), 1); q = P[I]; W3 = np.where((axe == 0)[:, None, None], q[:, :, [2, 1]], np.where((axe == 1)[:, None, None], q[:, :, [0, 2]], q[:, :, [0, 1]])) / ECH
        pr, inv = unique_lignes(I.reshape(-1, 1), np.repeat(axe, 3).reshape(-1, 1)); src = I.reshape(-1)[pr]; P, N, U, C, W = P[src], N[src], U[src], C[src] * varie[src, None], W3.reshape(-1, 2)[pr]; I = inv.reshape(-1, 3)
    m = l["m"]; te = np.array(m["c"]) * C * np.array(l["base"].get("teinte", (1, 1, 1))); VP.append(P); VN.append(norme(N)); VU.append(U); VW.append(W); VT.append(te); VR.append(np.full(len(P), m["r"])); T.append(I + avant); TL.append(np.full(len(I), k)); avant += len(P)
VP, VN, VU, VW, VT, VR, T, TL = map(np.concatenate, (VP, VN, VU, VW, VT, VR, T, TL))
_, VPOS = unique_lignes(np.round(VP / (R * 2e-5))); dire("soudé : %d sommets, %d triangles, %d lots" % (len(VP), len(T), len(lots)))

COUPE = B.get("coupe")


def fermes():
    """Les morceaux fermés (chaque arête a exactement deux faces), par pièce et par couleur : ce que la vue bouche et hachure quand elle coupe."""
    r = {}
    for k, l in enumerate(lots):
        tr = np.where(TL == k)[0]
        if l["d"]["base"] in ("clair", "eau", "lueur") or l["d"]["cote"] == 2 or not len(tr): continue
        q = VPOS[T[tr]]; e = np.sort(np.concatenate([q[:, [0, 1]], q[:, [1, 2]], q[:, [2, 0]]]), 1); _, inv, nb = np.unique(e, axis=0, return_inverse=True, return_counts=True); ok = (nb[inv.ravel()] == 2).reshape(3, -1).all(0)
        nc, comp = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (VPOS.max() + 1,) * 2), directed=False); c = comp[q[:, 0]]; faux = np.unique(c[~ok]); bon = ~np.isin(c, faux)
        for i in np.unique(c[bon]):
            t3 = T[tr[c == i]]; t = VT[t3.ravel()].mean(0); s = np.where(t <= 0.0031308, 12.92 * t, 1.055 * np.maximum(t, 0) ** (1 / 2.4) - 0.055); r.setdefault((l["piece"], tuple(np.round(np.clip(s, 0, 1) * 12).astype(int))), []).append(t3)
    return [{"piece": p, "couleur": "#" + "".join("%02x" % round(v / 12 * 255) for v in c), "t": np.concatenate(x)} for (p, c), x in r.items()]


SOLIDES = [dict(s, p=VP[s["t"]].reshape(-1, 3)) for s in fermes()] if COUPE else []
if COUPE:                                                                     # le même plan de départ que la vue : au milieu, le long de la normale
    NC = norme(np.array(COUPE, float)); co = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]) @ NC; DC = (co.min() + co.max()) / 2; dire("coupe : %d morceaux fermés" % len(SOLIDES))

# ───────────── la scène d'embree : ce qui fait de l'ombre ─────────────
transp = np.array([l["d"]["base"] in ("clair", "eau") or bool(l["d"].get("t")) for l in lots]); double = np.array([l["d"]["cote"] == 2 for l in lots]); rho = np.array([np.clip(np.array(l["m"]["c"]) * (moyenne_image(l["d"].get("i_map") or l["d"].get("image")) if l["d"].get("i_map") or l["d"].get("image") else 1), 0, 0.92) for l in lots])
rho[[l["d"]["base"] == "lueur" and not l["d"].get("image") for l in lots]] = 0.3
occ = ~transp[TL]; OT, OL = T[occ].copy(), TL[occ]; OP = VP.copy(); ORHO = np.clip(VT[OT].mean(1), 0, 0.92); img = np.array([bool(l["d"].get("i_map") or l["d"].get("image")) for l in lots])[OL]; ORHO[img] = rho[OL][img]; ONG = norme(np.cross(OP[OT[:, 1]] - OP[OT[:, 0]], OP[OT[:, 2]] - OP[OT[:, 0]])); ON = VN.copy(); ODB = double[OL]


def scene(tri):
    s = rtcs.EmbreeScene(); TriangleMesh(s, OP.astype(np.float32), tri.astype(np.int32)); return s


SC = scene(OT); ENTIER = OT
# la lumière : un ciel de studio (clair en haut, une grande boîte à lumière du côté de la principale), un sol clair, et la principale
D0 = norme(np.array(B["direction"], float)); az = np.array([D0[0], 0, D0[2]]); az = norme(az) if np.linalg.norm(az) > 1e-3 else np.array([0, 0, 1.0])
if B.get("lumiere"): LUM = norme(np.array(B["lumiere"], float))
else: g = np.radians(-42); c_, s_ = np.cos(g), np.sin(g); h = np.array([az[0] * c_ + az[2] * s_, 0, -az[0] * s_ + az[2] * c_]); LUM = norme(h * np.cos(np.radians(50)) + np.array([0, np.sin(np.radians(50)), 0]))
SOLEIL, RHO_SOL = 1.55, 0.50                                                 # éclairement de la principale ÷ π (le ciel vaut environ 1) ; ce que le sol renvoie
ciel = lambda d: 0.62 + 0.38 * np.maximum(d[..., 1], 0) + 1.1 * np.clip((d @ norme(LUM + np.array([0, 0.35, 0])) - 0.62) / 0.3, 0, 1)


def disque(n): i = np.arange(n) + 0.5; r, f = np.sqrt(i / n), i * 2.399963229728653; return np.stack([r * np.cos(f), r * np.sin(f)], 1)


def hemisphere(n): d = disque(n); return np.c_[d, np.sqrt(np.maximum(0, 1 - (d ** 2).sum(1)))]


def base(n):
    """Deux tangentes par normale, sans saut (Duff et coll., 2017)."""
    s = np.where(n[:, 2] >= 0, 1.0, -1.0); k = -1 / (s + n[:, 2]); b = n[:, 0] * n[:, 1] * k; return np.stack([1 + s * n[:, 0] ** 2 * k, s * b, -s * n[:, 0]], 1), np.stack([b, s + n[:, 1] ** 2 * k, -n[:, 1]], 1)


H_CIEL = float(ciel(hemisphere(512)[:, [0, 2, 1]]).mean()); E_SOL_LIBRE = H_CIEL + SOLEIL * max(0.0, LUM[1])       # sur le sol, loin de tout
marge = 0.75 * (hi[1] - lo[1]) + 0.12 * R; G0, G1 = np.array([lo[0] - marge, lo[2] - marge]), np.array([hi[0] + marge, hi[2] + marge]); pas = max(G1 - G0) / a.sol_px; GX, GZ = [int(np.ceil(v / pas)) for v in (G1 - G0)]; GRILLE = LIBRE = None


def lit_sol(p):
    """La lumière reçue par le sol au point (x, z), lue dans la grille ; au-delà, le sol est à découvert."""
    if GRILLE is None: return np.full((len(p), 3), E_SOL_LIBRE)
    i, j = np.floor((p[:, 0] - G0[0]) / pas).astype(int), np.floor((p[:, 1] - G0[1]) / pas).astype(int); ok = (i >= 0) & (j >= 0) & (i < GX) & (j < GZ); r = np.full((len(p), 3), E_SOL_LIBRE); r[ok] = GRILLE[j[ok], i[ok]]; return r


def eclairer(P, N, n, rebond=None, fond=False):
    """→ (E, L, enfoui) : lumière indirecte reçue (RVB), ce qu'elle serait à découvert, part des rayons partis de l'intérieur d'une autre pièce.
    LIBRE garde la part des rayons qui sortent de l'objet : zéro, et personne ne verra jamais ce point."""
    global LIBRE
    h = hemisphere(n); m = max(1, 1500000 // n); E, Li, En, LIBRE = np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros(len(P))
    for d0 in range(0, len(P), m):
        p, q = P[d0:d0 + m], N[d0:d0 + m]; u, v = base(q); d = (h[None, :, 0, None] * u[:, None] + h[None, :, 1, None] * v[:, None] + h[None, :, 2, None] * q[:, None]); o = p[:, None] + q[:, None] * (0.25 * PEAU) + d * PEAU; bas = (d[..., 1] < -1e-4) & (SOL is not None)
        rad = np.repeat(ciel(d)[..., None], 3, 2); libre = np.where(d[..., 1] < 0, RHO_SOL * E_SOL_LIBRE if SOL is not None else 0.45, rad[..., 0]); Li[d0:d0 + m] = libre.mean(1)
        if SOL is None: rad[d[..., 1] < 0] = 0.45
        else:
            k = np.where(bas); t = (SOL - o[k][:, 1]) / d[k][:, 1]; x = o[k] + d[k] * np.maximum(t, 0)[:, None]; rad[k] = RHO_SOL * lit_sol(x[:, [0, 2]]); rad[k] *= (t > 0)[:, None]
        fo, fd = o.reshape(-1, 3).astype(np.float32), d.reshape(-1, 3).astype(np.float32); r = SC.run(fo, fd, output=1); pr = r["primID"]; LIBRE[d0:d0 + m] = (pr.reshape(len(p), n) < 0).mean(1); hit = np.where(pr >= 0)[0]; rad = rad.reshape(-1, 3)
        if SOL is not None: hit = hit[(fo[hit, 1] + fd[hit, 1] * r["tfar"][hit]) > SOL - PEAU]
        tr = pr[hit]; dos = np.einsum("ij,ij->i", fd[hit], ONG[tr]) > 0; L = np.zeros((len(hit), 3))
        if rebond is not None:                                                # ce que la surface touchée renvoie : sa couleur × la lumière qu'elle reçoit
            w1, w2 = r["u"][hit], r["v"][hit]; w = np.stack([1 - w1 - w2, w1, w2], 1); L = ORHO[tr] * np.einsum("ij,ijk->ik", w, rebond[OT[tr]])
            L[dos & ~ODB[tr]] = 0
        rad[hit] = L; E[d0:d0 + m] = rad.reshape(len(p), n, 3).mean(1); e = np.zeros(len(pr)); e[hit[dos & ~ODB[tr]]] = 1; En[d0:d0 + m] = e.reshape(len(p), n).mean(1)
    return E, Li, En


def soleil(P, N, n=24, rayon=0.055):
    """La part de la lumière principale (un disque, pas un point) que voit chaque point."""
    u, v = (x[0] for x in base(LUM[None])); d = norme(LUM + rayon * (disque(n)[:, :1] * u + disque(n)[:, 1:] * v)); r = np.zeros(len(P)); m = 2000000 // n
    for d0 in range(0, len(P), m):
        p, q = P[d0:d0 + m], N[d0:d0 + m]; o = p[:, None] + q[:, None] * (0.5 * PEAU) + d[None] * PEAU; h = SC.run(o.reshape(-1, 3).astype(np.float32), np.broadcast_to(d[None], o.shape).reshape(-1, 3).astype(np.float32), query="OCCLUDED"); r[d0:d0 + m] = (h.reshape(len(p), n) < 0).mean(1)
    return r


def sol_grille(rebond, n):
    x, z = G0[0] + (np.arange(GX) + 0.5) * pas, G0[1] + (np.arange(GZ) + 0.5) * pas; X, Z = np.meshgrid(x, z); P = np.c_[X.ravel(), np.full(X.size, SOL), Z.ravel()]; N = np.tile([0.0, 1, 0], (len(P), 1)); E, _, _ = eclairer(P, N, n, rebond); s = soleil(P, N, 48); return (E + (SOLEIL * max(0, LUM[1]) * s)[:, None]).reshape(GZ, GX, 3)


if SOL is not None: GRILLE = sol_grille(None, 96); dire("sol : %d × %d, %.0f s" % (GX, GZ, time.time() - t0))

# ───────────── découpe : là où la lumière change ─────────────
feu = np.array([l["d"]["base"] in ("clair", "eau", "lueur") for l in lots]); fixe = feu | np.array([l["base"].get("feuille", 0) == 1 for l in lots])      # le verre, les voyants et les feuilles gardent leurs triangles
f_ = lambda E, L, En: np.sqrt(np.clip(E.mean(1) / np.maximum(L, 1e-6), 0, 1.4)) * (En < 0.45)
val = f_(*eclairer(VP, VN, 128)); LMIN, LMAX = 0.013 * R, 0.2 * R
for tour in range(9):
    ar = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); E2, inv = np.unique(np.sort(ar, 1), axis=0, return_inverse=True); inv = inv.ravel().reshape(3, -1).T; lg = np.linalg.norm(VP[E2[:, 0]] - VP[E2[:, 1]], axis=1); pe, pinv = np.unique(np.sort(VPOS[E2], 1), axis=0, return_inverse=True); pinv = pinv.ravel()
    libre = np.zeros(len(E2), bool); libre[inv[~fixe[TL]].ravel()] = True; mp = np.zeros(len(pe), bool); cand = np.where(libre & (lg > 2 * LMIN))[0]
    if not len(cand): break
    M, NM = (VP[E2[cand, 0]] + VP[E2[cand, 1]]) / 2, norme(VN[E2[cand, 0]] + VN[E2[cand, 1]]); vm = f_(*eclairer(M, NM, 128)); ecart = np.abs(vm - (val[E2[cand, 0]] + val[E2[cand, 1]]) / 2); grand = lg[cand] > LMAX; mp[pinv[cand[(ecart > a.finesse) | grand]]] = True
    # une grande face peut cacher une ombre en son milieu : on regarde aussi trois points au-dedans
    s = np.linalg.norm(np.cross(VP[T[:, 1]] - VP[T[:, 0]], VP[T[:, 2]] - VP[T[:, 0]]), axis=1) / 2; gt = np.where(~fixe[TL] & (s > (6 * LMIN) ** 2 / 2))[0]
    if len(gt):
        bar = np.array([[0.34, 0.33, 0.33], [0.6, 0.2, 0.2], [0.2, 0.6, 0.2], [0.2, 0.2, 0.6]]); q = np.einsum("kc,tcx->tkx", bar, VP[T[gt]]).reshape(-1, 3); nq = norme(np.einsum("kc,tcx->tkx", bar, VN[T[gt]]).reshape(-1, 3)); vq = f_(*eclairer(q, nq, 96)).reshape(len(gt), -1); at = np.einsum("kc,tc->tk", bar, val[T[gt]]); g = gt[(np.abs(vq - at) > 1.3 * a.finesse).any(1)]; L3 = lg[inv[g]]; mp[pinv[inv[g][L3 > 0.5 * L3.max(1, keepdims=True)]]] = True
    if COUPE: cote = VP @ NC > DC; mp[pinv[libre & (cote[E2[:, 0]] != cote[E2[:, 1]]) & (lg > 4 * LMIN)]] = True      # le bord de la coupe : de petites faces
    lgp = np.zeros(len(pe)); np.maximum.at(lgp, pinv, lg)
    for _ in range(12):                                                       # pas d'éclats : si l'on coupe un triangle, on coupe aussi son plus long côté
        m3 = mp[pinv[inv]]; l3 = lg[inv]; long = np.argmax(l3, 1); r_ = np.arange(len(T)); besoin = m3.any(1) & ~m3[r_, long] & (l3[r_, long] > 1.25 * np.where(m3, l3, 0).max(1))
        if not besoin.any(): break
        mp[pinv[inv[r_[besoin], long[besoin]]]] = True
    m3 = mp[pinv[inv]]; ajout = int(m3.sum())
    if not ajout: break
    if len(T) + ajout > a.max: dire("découpe arrêtée au tour %d : %d triangles demandés pour %d permis" % (tour, len(T) + ajout, a.max)); break
    coupe = mp[pinv]; mil = np.full(len(E2), -1); mil[coupe] = len(VP) + np.arange(coupe.sum()); e = E2[coupe]; moy = lambda x: (x[e[:, 0]] + x[e[:, 1]]) / 2; nv = f_(*eclairer(moy(VP), norme(moy(VN)), 128)); rang = np.cumsum(mp) - 1; npos = VPOS.max() + 1
    VPOS = np.concatenate([VPOS, npos + rang[pinv[coupe]]]); val = np.concatenate([val, nv]); VP, VN, VU, VW, VT, VR = np.concatenate([VP, moy(VP)]), np.concatenate([VN, norme(moy(VN))]), np.concatenate([VU, moy(VU)]), np.concatenate([VW, moy(VW)]), np.concatenate([VT, moy(VT)]), np.concatenate([VR, moy(VR)])
    n3 = m3.sum(1); nouv, nl = [T[n3 == 0]], [TL[n3 == 0]]; me = mil[inv]
    k = np.where(n3 == 3)[0]; A, Bb, C_ = T[k].T; ab, bc, ca = me[k].T; nouv += [np.stack(x, 1) for x in ((A, ab, ca), (ab, Bb, bc), (ca, bc, C_), (ab, bc, ca))]; nl += [TL[k]] * 4
    k = np.where(n3 == 1)[0]; j = np.argmax(m3[k], 1); A, Bb, C_ = T[k, j], T[k, (j + 1) % 3], T[k, (j + 2) % 3]; ab = me[k, j]; nouv += [np.stack((A, ab, C_), 1), np.stack((ab, Bb, C_), 1)]; nl += [TL[k]] * 2
    k = np.where(n3 == 2)[0]; j = (np.argmin(m3[k], 1) + 1) % 3; A, Bb, C_ = T[k, j], T[k, (j + 1) % 3], T[k, (j + 2) % 3]; ab, bc = me[k, j], me[k, (j + 1) % 3]; d1, d2 = np.linalg.norm(VP[A] - VP[bc], axis=1), np.linalg.norm(VP[ab] - VP[C_], axis=1); w = (d1 < d2)[:, None]
    nouv += [np.stack((ab, Bb, bc), 1), np.where(w, np.stack((A, ab, bc), 1), np.stack((A, ab, C_), 1)), np.where(w, np.stack((A, bc, C_), 1), np.stack((ab, bc, C_), 1))]; nl += [TL[k]] * 3; T, TL = np.concatenate(nouv), np.concatenate(nl)
dire("découpé : %d sommets, %d triangles, %.0f s" % (len(VP), len(T), time.time() - t0))

# ───────────── lumière finale : le ciel, puis un premier rebond coloré ─────────────
VS = soleil(VP, VN); db = np.zeros(len(VP), bool); db[T[double[TL]].ravel()] = True


def complet(n, rebond):
    global VUES
    E, L, En = eclairer(VP, VN, n, rebond); VUES = LIBRE.copy()
    if db.any(): E2, L2, _ = eclairer(VP[db], -VN[db], n, rebond); E[db] = (E[db] / L[db, None] + E2 / L2[:, None]) / 2 * L[db, None]; En[db] = 0        # une feuille se voit des deux côtés
    return E, L, En


# les surfaces touchées par les rayons gardent leurs sommets d'avant la découpe : les premiers de la liste
E, L, En = complet(max(96, a.rayons // 3), None); n0 = len(OP); cosl = np.maximum(0, VN @ LUM); recu = E + (SOLEIL * cosl * VS)[:, None]
if SOL is not None: GRILLE = sol_grille(recu[:n0], 160)
E, L, En = complet(a.rayons, recu[:n0]); lum = E / np.maximum(L, 1e-6)[:, None]; ko = En > 0.45
ar = np.unique(np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1), axis=0)
for _ in range(60):                                                           # un sommet enfoui prend la lumière de ses voisins
    e = ar[ko[ar[:, 0]] != ko[ar[:, 1]]]
    if not len(e): break
    s, t = np.where(ko[e[:, 0]], e[:, 1], e[:, 0]), np.where(ko[e[:, 0]], e[:, 0], e[:, 1]); so, nb = np.zeros((len(VP), 4)), np.zeros(len(VP)); np.add.at(so, t, np.c_[lum[s], VS[s]]); np.add.at(nb, t, 1); q = nb > 0; lum[q] = so[q, :3] / nb[q, None]; VS[q] = so[q, 3] / nb[q]; ko[q] = False
# un contact plus fin que les triangles ferait des dents de scie : chaque sommet se mêle un peu à ses voisins proches, de même face
_, face = unique_lignes(VPOS[:, None], np.round(VN * 12)); la_ = np.linalg.norm(VP[ar[:, 0]] - VP[ar[:, 1]], axis=1); pr_ = (la_ < 5 * LMIN) & (np.einsum("ij,ij->i", VN[ar[:, 0]], VN[ar[:, 1]]) > 0.85); vois, pds = ar[pr_], 1 / (la_[pr_] + 0.4 * LMIN)


def adoucir(x, tours=3):
    x = x.reshape(len(x), -1).copy(); nf = np.bincount(face)
    for _ in range(tours):
        s, w = np.zeros_like(x), np.zeros(len(x)); np.add.at(s, vois[:, 0], x[vois[:, 1]] * pds[:, None]); np.add.at(s, vois[:, 1], x[vois[:, 0]] * pds[:, None]); np.add.at(w, vois[:, 0], pds); np.add.at(w, vois[:, 1], pds); q = w > 0; x[q] = 0.5 * x[q] + 0.5 * s[q] / w[q, None]
        x = np.stack([np.bincount(face, x[:, j]) / nf for j in range(x.shape[1])], 1)[face]      # une couture de texture ne se voit pas dans la lumière
    return x


lum, VS = adoucir(lum), adoucir(VS)[:, 0]

# ───────────── ce que personne ne peut voir s'en va (l'intérieur du bac contre la terre, le dessous d'une vis) ─────────────
if not COUPE:
    garde = transp[TL] | double[TL] | (VUES[T] > 0).any(1); k = np.where(~garde)[0]
    if len(k):
        bar = np.array([[0.34, 0.33, 0.33], [0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.1, 0.1, 0.8]]); eclairer(np.einsum("kc,tcx->tkx", bar, VP[T[k]]).reshape(-1, 3), norme(np.einsum("kc,tcx->tkx", bar, VN[T[k]]).reshape(-1, 3)), 160); garde[k[(LIBRE.reshape(-1, 4) > 0).any(1)]] = True
        v = np.zeros(VPOS.max() + 1, bool); v[VPOS[T[garde]].ravel()] = True; garde |= v[VPOS[T]].any(1); dire("jamais vus : %d triangles sur %d" % ((~garde).sum(), len(T))); T, TL = T[garde], TL[garde]      # on garde les voisins immédiats de ce qui se voit
LUM2 = VS2 = None
if COUPE:                                                                     # la même lumière, l'objet ouvert : la moitié retirée ne fait plus d'ombre
    ct = VP[T].mean(1) @ NC <= DC; oc = ~transp[TL] & ct; OP, OT = VP.copy(), T[oc]; ORHO = np.clip(VT[OT].mean(1), 0, 0.92); im_ = np.array([bool(l["d"].get("i_map") or l["d"].get("image")) for l in lots])[TL[oc]]; ORHO[im_] = rho[TL[oc]][im_]; ONG = norme(np.cross(OP[OT[:, 1]] - OP[OT[:, 0]], OP[OT[:, 2]] - OP[OT[:, 0]])); ODB = double[TL[oc]]; SC = scene(OT)
    VS2 = soleil(VP, VN); E1, L1, _ = complet(max(96, a.rayons // 3), None); E1, L1, En1 = complet(a.rayons, E1 + (SOLEIL * cosl * VS2)[:, None]); LUM2 = E1 / np.maximum(L1, 1e-6)[:, None]; k = (VP @ NC > DC) | (En1 > 0.45); LUM2[k], VS2[k] = lum[k], VS[k]; LUM2, VS2 = adoucir(LUM2), adoucir(VS2)[:, 0]; dire("lumière de l'objet ouvert, %.0f s" % (time.time() - t0))
K_LUM = 1.25; dire("lumière : moyenne %.2f, de %.2f à %.2f, %.0f s" % (lum.mean(), *np.percentile(lum.mean(1), [1, 99]), time.time() - t0))

# ───────────── l'ombre au sol, et d'où l'on voit chaque numéro ─────────────
sortie = {"pieces": {}, "vues": B.get("vues"), "familles": familles, "direction": B["direction"], "lumiere": [round(float(x), 4) for x in LUM], "k": K_LUM, "dessous": B.get("dessous", 1), "echelle": ECH, "rayon": round(R, 4)}
if SOL is not None:
    from PIL import Image
    ombre = np.clip(GRILLE.mean(2) / E_SOL_LIBRE, 0, 1); ombre = ombre ** (1 / 2.2)                          # le navigateur mélange les couleurs telles qu'on les voit, pas en lumière
    x, z = np.meshgrid(np.linspace(-1, 1, GX), np.linspace(-1, 1, GZ)); bord = np.clip((1 - np.maximum(np.abs(x), np.abs(z))) / 0.12, 0, 1); ombre = 1 - (1 - ombre) * bord * bord * (3 - 2 * bord)
    Image.fromarray(np.round(255 * (1 - ombre)).astype(np.uint8)).save(a.sortie / "sol.png"); sortie["sol"] = {"y": SOL, "x": [float(G0[0]), float(G0[0] + GX * pas)], "z": [float(G0[1]), float(G0[1] + GZ * pas)]}
NLA, NLO = 32, 64; la = (np.arange(NLA) + 0.5) / NLA * np.pi; lo_ = (np.arange(NLO) + 0.5) / NLO * 2 * np.pi - np.pi; DIR = np.stack([np.sin(la)[:, None] * np.cos(lo_), np.repeat(np.cos(la)[:, None], NLO, 1), np.sin(la)[:, None] * np.sin(lo_)], -1).reshape(-1, 3).astype(np.float32); piece_tri = np.array([l["piece"] for l in lots])[OL]


def vu(nom, p):
    """Un bit par direction (32 hauteurs × 64 tours) : 1 = une autre pièce cache ce numéro."""
    autres = ENTIER[piece_tri != nom]                                            # l'objet entier, même si la figure a une coupe
    if not len(autres): return base64.b64encode(bytes(NLA * NLO // 8)).decode()
    r = scene(autres).run((np.array(p, np.float32) + DIR * np.float32(0.012 * R)), DIR, query="OCCLUDED"); return base64.b64encode(np.packbits(r >= 0).tobytes()).decode()


# ───────────── écriture : une maille par pièce et par famille ─────────────
srgb = lambda c: np.where(c <= 0.0031308, 12.92 * c, 1.055 * np.maximum(c, 0) ** (1 / 2.4) - 0.055); mor, poids = [], 0


def range_(x):
    global poids; b = np.ascontiguousarray(x).tobytes(); b += b"\0" * (-len(b) % 4); q = [poids, int(x.size)]; mor.append(b); poids += len(b); return q


for f, d in familles.items():                                                 # une photo est ramenée à une moyenne de 0,5 : la teinte peut dépasser 1, `gain` le rend
    v = np.unique(T[np.isin(TL, [k for k, l in enumerate(lots) if l["f"] == f])]); g = 2.0 if "photo" in FAM[d["base"]] else 1.0; d["gain"] = round(float(max(1.0, g * VT[v].max())) if len(v) else 1.0, 4); d["fois"] = g
total = dessins = 0
for nom, q in B["pieces"].items():
    P_ = {"repere": q["repere"], "mailles": []}; sortie["pieces"][nom] = P_
    if q["repere"]: P_["cache"] = vu(nom, q["repere"])
    for f in dict.fromkeys(l["f"] for l in lots if l["piece"] == nom):
        tr = T[np.isin(TL, [k for k, l in enumerate(lots) if l["piece"] == nom and l["f"] == f])]
        if not len(tr): continue
        d = familles[f]; v, inv = np.unique(tr, return_inverse=True); propre = bool(d.get("image") or d.get("i_map") or d.get("i_bump") or d.get("i_normal") or d["base"] == "feuille"); te = np.clip(VT[v] * d["fois"] / d["gain"], 0, 1)
        P_["mailles"].append({"f": f, "p": range_(VP[v].astype(np.float32)), "n": None if d.get("plat") else range_(VN[v].astype(np.float32)), "u": range_((VU if propre else VW)[v].astype(np.float32)), "w": range_(VW[v].astype(np.float32)) if propre and d["base"] not in ("feuille", "lueur") else None,
            "l": range_(np.round(255 * np.c_[np.sqrt(np.clip(lum[v] / K_LUM, 0, 1)), np.clip(VS[v], 0, 1)]).astype(np.uint8)), "t": range_(np.round(255 * np.c_[srgb(te), np.clip(VR[v], 0, 1)]).astype(np.uint8)), **({"l2": range_(np.round(255 * np.c_[np.sqrt(np.clip(LUM2[v] / K_LUM, 0, 1)), np.clip(VS2[v], 0, 1)]).astype(np.uint8))} if COUPE else {}), "i": range_(inv.reshape(-1).astype(np.uint32))}); total += len(tr); dessins += 1
if COUPE: sortie["solides"] = [{"piece": s["piece"], "couleur": s["couleur"], "p": range_(s["p"].astype(np.float32))} for s in SOLIDES]
(a.sortie / "cuit.bin").write_bytes(b"".join(mor)); (a.sortie / "cuit.json").write_text(json.dumps(sortie), encoding="utf-8")
print("✔ cuit : %d triangles, %d mailles, %d matières, %.0f s → %s" % (total, dessins, len(familles), time.time() - t0, a.sortie))
