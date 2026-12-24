#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dessine « Angle vif ou angle arrondi ? » (dessin.svg). Redessiné le 23/12/2026 : la borne coupée (sa tôle, ce qu'il y a dedans), le bras qui
arrive, la peau qui s'enfonce sur un point ou qui épouse l'arrondi. Les phrases, la voix et les étapes ne changent pas.
    python3 dessiner.py && python3 ../../../../../../_outils/animation_scenes/poser.py .
La même flèche de force des deux côtés ; la zone rouge est la zone de contact calculée par la géométrie (un sommet, ou l'arc commun aux deux cercles).
Chaque mouvement joue une fois, à l'entrée dans son étape ; sans mouvement, l'étape montre son image finale."""
import math, pathlib
ID = "angle-arrondi-pas-a-pas"; S = "#" + ID; o = []; U = math.sqrt(0.5)
RB, RC, HAUT, COTE = 33, 40, 104, 100                                   # rayon du bras, rayon de l'angle arrondi, haut et côté des bornes
C = (70, HAUT); B = (268 + RC, HAUT + RC)                               # le sommet de l'angle vif ; le centre de l'angle arrondi
pt = lambda c, r, a: (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a))); f = lambda p: "%.1f %.1f" % p
G0, G1 = (C[0] - RB * U, C[1] - RB * U), (C[0] - (RB - 11) * U, C[1] - (RB - 11) * U)               # le bras touche, puis s'enfonce de 11
D0, D1 = (B[0] - (RC + RB) * U, B[1] - (RC + RB) * U), (B[0] - (RC + RB - 7) * U, B[1] - (RC + RB - 7) * U)
# la peau autour du sommet : le bras rond, sauf un creux dont le fond est le sommet
pliG = "M%sA%d %d 0 1 1 %sQ%s %sQ%s %sZ" % (f(pt(G1, RB, 76)), RB, RB, f(pt(G1, RB, 14)), f(pt(G1, RB - 1, 32)), f(C), f(pt(G1, RB - 1, 58)), f(pt(G1, RB, 76)))
d = RC + RB - 7; a = (RB ** 2 - RC ** 2 + d ** 2) / (2 * d); h = math.sqrt(RB ** 2 - a ** 2); k1, k2 = (D1[0] + a * U - h * U, D1[1] + a * U + h * U), (D1[0] + a * U + h * U, D1[1] + a * U - h * U)
pliD = "M%sA%d %d 0 1 1 %sA%d %d 0 0 0 %sZ" % (f(k1), RB, RB, f(k2), RC, RC, f(k1)); arc = "M%sA%d %d 0 0 1 %s" % (f(k1), RC, RC, f(k2))
def borne(x, r):
    """La borne coupée : sa tôle, le vide, et ce qu'elle protège."""
    y, c = HAUT, COTE; coin = lambda e, q: "M%d %dh%dq%d 0 %d %dv%dq0 %d %d %dh%dq%d 0 %d %dv%dq0 %d %d %dZ" % (x + e + q, y + e, c - 2 * e - 2 * q, q, q, q, c - 2 * e - 2 * q, q, -q, q, -(c - 2 * e - 2 * q), -q, -q, -q, -(c - 2 * e - 2 * q), -q, q, -q)
    def rond(e, q):                                                      # rectangle arrondi exact (arcs de cercle)
        if q <= 0: return "M%d %dh%dv%dh%dZ" % (x + e, y + e, c - 2 * e, c - 2 * e, -(c - 2 * e))
        l = c - 2 * e - 2 * q; return "M%d %dh%da%d %d 0 0 1 %d %dv%da%d %d 0 0 1 %d %dh%da%d %d 0 0 1 %d %dv%da%d %d 0 0 1 %d %dZ" % (x + e + q, y + e, l, q, q, q, q, l, q, q, -q, q, -l, q, q, -q, -q, -l, q, q, q, -q)
    return ['<path d="%s%s" fill-rule="evenodd" fill="url(#anTole)" stroke="#d3e2f7" stroke-width=".8"/>' % (rond(0, r), rond(7, max(0, r - 7))), '<path d="%s" fill="#081226"/>' % rond(7, max(0, r - 7)),
            '<g transform="translate(%d %d)"><rect x="34" y="60" width="48" height="26" rx="3" fill="#22314b" stroke="#53688a"/><path d="M44 60v26M58 60v26M70 60v26" stroke="#53688a"/><rect x="46" y="28" width="34" height="22" rx="2" fill="#1f6b43"/><rect x="51" y="33" width="10" height="7" fill="#121a29" stroke="#8fa3bd" stroke-width=".6"/><rect x="66" y="33" width="9" height="4" fill="#121a29"/><path d="M50 45h25" stroke="#c9a24b" stroke-width="1.600" stroke-dasharray="2 2"/></g>' % (x, y)]
def bras(c, chemin=None):
    forme = '<path d="%s"' % chemin if chemin else '<circle cx="%.1f" cy="%.1f" r="%d"' % (c + (RB,))
    return [forme + ' fill="url(#%s)" stroke="#6f412a" stroke-width="2" stroke-linejoin="round"/>' % ("anPeauG" if c[0] < 200 else "anPeauD"), '<text class="asc-c anMot" x="%.1f" y="%.1f">bras</text>' % (c[0] - 4, c[1] - 3)]
def fleche(p, q, l, coul, cl=""):
    n = math.hypot(q[0] - p[0], q[1] - p[1]); u = ((q[0] - p[0]) / n, (q[1] - p[1]) / n); t = l * 2.6; b = (q[0] - u[0] * t, q[1] - u[1] * t); v = (-u[1], u[0])
    return '<g%s><path d="M%sL%s" stroke="%s" stroke-width="%.1f" stroke-linecap="round" fill="none"/><path d="M%sL%sL%sZ" fill="%s"/></g>' % (' class="%s"' % cl if cl else "", f(p), f(b), coul, l, f(q), f((b[0] + v[0] * l * 1.5, b[1] + v[1] * l * 1.5)), f((b[0] - v[0] * l * 1.5, b[1] - v[1] * l * 1.5)), coul)
def coureur(x, y):
    """Un enfant qui court, en pictogramme."""
    return '<g transform="translate(%d %d)" fill="none" stroke="#ffb454" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="-15" r="4.500" fill="#ffb454" stroke="none"/><path d="M5 -8L0 5M0 5L8 11L6 20M0 5L-5 13L-14 13M5 -8L14 -3L19 -8M5 -8L-5 -7L-9 1"/></g>' % (x, y)

o += ["<style>", S + " .anMot{fill:#2b150b;font-size:13.5px;font-weight:700}", S + " #anG," + S + " #anD{transition:opacity .5s}", S + '[data-scene="4"] #anD,' + S + '[data-scene="5"] #anG{opacity:.3}',
 *[S + '[data-scene="%d"] #anZG{transform:translate(101px,130px) scale(1.6) translate(%dpx,%dpx)}' % (k, -C[0], -C[1]) + S + '[data-scene="%d"] #anZD{transform:translate(299px,130px) scale(1.6) translate(%.1fpx,%.1fpx)}' % (k, -(B[0] - RC * U), -(B[1] - RC * U)) for k in (4, 5, 6)],
 S + " .anCadre{opacity:0}", *[S + '[data-scene="%d"] .anCadre{opacity:1}' % k for k in (4, 5, 6)],
 "@media (prefers-reduced-motion:no-preference){", S + " #anZG," + S + " #anZD{transition:transform .9s cubic-bezier(.3,0,.2,1)}" + S + " .anCadre{transition:opacity .6s}", S + '[data-scene="2"] .anV{animation:anVient 1.5s cubic-bezier(.45,.02,.8,.6) .5s both}', S + '[data-scene="2"] .anS{animation:anSillage 1.5s linear .5s both}',
 S + '[data-scene="4"] #anPlG,' + S + '[data-scene="5"] #anPlD{animation:anChoc .45s cubic-bezier(.2,.9,.3,1.3) .3s both}', S + '[data-scene="4"] #anRg,' + S + '[data-scene="5"] #anRd{animation:anParait .5s ease-out .8s both}', S + '[data-scene="4"] #anFlG{animation:anPousse .5s ease-out 1.1s both}', S + '[data-scene="5"] .anFlD{animation:anParait .35s ease-out both}',
 *[S + '[data-scene="5"] .anFlD:nth-of-type(%d){animation-delay:%.2fs}' % (i + 1, 1.4 + i * 0.13) for i in range(7)], S + '[data-scene="5"] #anArc{animation:anTrace 1s ease-out .8s both}', S + '[data-scene="4"] #anPoint{animation:anBat .55s ease-in-out .9s 3 both}', "}",
 "@keyframes anVient{from{transform:translate(-66px,-66px)}to{transform:none}}", "@keyframes anSillage{from{opacity:0}20%,80%{opacity:.9}to{opacity:0}}", "@keyframes anChoc{from{transform:translate(-8px,-8px)}to{transform:none}}", "@keyframes anParait{from{opacity:0}to{opacity:1}}", "@keyframes anTrace{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}",
 "@keyframes anPousse{from{opacity:0;transform:translate(10px,10px)}to{opacity:1;transform:none}}", "@keyframes anBat{0%,to{transform:scale(1)}50%{transform:scale(1.35)}}", "@media print{" + S + " #anFond{display:none}" + S + " .anCadre{fill:#fff;stroke:#333}}", "</style>"]
peau = '<radialGradient id="%s" gradientUnits="userSpaceOnUse" cx="%.0f" cy="%.0f" r="46"><stop offset="0" stop-color="#d9a27b"/><stop offset=".7" stop-color="#b9805a"/><stop offset="1" stop-color="#8f5a3b"/></radialGradient>'
o += ['<defs><linearGradient id="anTole" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dbe7f8"/><stop offset=".4" stop-color="#8ba1c0"/><stop offset="1" stop-color="#50668a"/></linearGradient>',
 '<linearGradient id="anSolG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#12284a"/><stop offset="1" stop-color="#0a1830"/></linearGradient>', peau % ("anPeauG", G1[0] - 12, G1[1] - 12), peau % ("anPeauD", D1[0] - 12, D1[1] - 12),
 '<radialGradient id="anRouge" gradientUnits="userSpaceOnUse" cx="%d" cy="%d" r="17"><stop offset="0" stop-color="#ff1f1f"/><stop offset=".35" stop-color="#ff3b30" stop-opacity=".85"/><stop offset="1" stop-color="#ff3b30" stop-opacity="0"/></radialGradient>' % C,
 '<clipPath id="anCG"><path d="%s"/></clipPath><clipPath id="anCD"><path d="%s"/></clipPath><clipPath id="anPanG"><rect x="6" y="36" width="190" height="186" rx="10"/></clipPath><clipPath id="anPanD"><rect x="204" y="36" width="190" height="186" rx="10"/></clipPath></defs>' % (pliG, pliD),
 '<g id="anFond"><rect width="400" height="300" fill="url(#anSolG)"/><path d="M0 72H400M0 138H400M0 204H400M66 44V226M133 44V226M200 44V226M266 44V226M333 44V226" stroke="#1d3a66" stroke-width="1" opacity=".55"/></g>']
for cote, x, r, c0, c1, pli, nom in (("G", 70, 0, G0, G1, pliG, "angle vif"), ("D", 268, RC, D0, D1, pliD, "angle arrondi")):
    der = 3 if cote == "G" else 4; pan = 6 if cote == "G" else 204; o += ['<g id="an%s">' % cote, '<rect class="anCadre" x="%d" y="36" width="190" height="186" rx="10" fill="#0a1830" stroke="#3f6bb5" stroke-width="1.500"/>' % pan, '<text class="asc-c asc-gras" x="%d" y="246">%s</text>' % (pan + 95, nom), '<g clip-path="url(#anPan%s)"><g id="anZ%s">' % (cote, cote)] + borne(x, r)
    m = pt(C, 0, 0) if cote == "G" else (B[0] - RC * U, B[1] - RC * U); o += ['<g data-de="1" data-a="1"><circle cx="%.1f" cy="%.1f" r="21" fill="none" stroke="#ffd66b" stroke-width="2.200" stroke-dasharray="5 4"/></g>' % m]
    v = "".join('<path d="M%.1f %.1fl-26 -26" stroke="#ffb454" stroke-width="2.200" stroke-linecap="round" opacity=".8"/>' % pt(c0, RB + 5, t) for t in (195, 225, 255))
    o += ['<g data-de="2" data-a="%d"><g class="anV">' % der, *bras(c0), '</g></g>', '<g data-de="2" data-a="2"><g class="anV"><g class="anS">%s</g></g>%s</g>' % (v, coureur(int(c0[0]) + 58, 62))]
    u = [fleche((c1[0] - (RB + 27) * U, c1[1] - (RB + 27) * U), (c1[0] - (RB + 1.5) * U, c1[1] - (RB + 1.5) * U), 5, "#ffd66b")]
    if cote == "G":
        o += ['<g data-de="4" data-a="6"><g id="anPlG">', *bras(c1, pli), '<g id="anRg" clip-path="url(#anCG)"><circle cx="%d" cy="%d" r="17" fill="url(#anRouge)"/></g></g>' % C, *u, '<g id="anFlG">%s</g>' % fleche((C[0] + 24, C[1] + 24), (C[0] + 1, C[1] + 1), 6.5, "#ff5a4f"), '<circle id="anPoint" cx="%d" cy="%d" r="3.600" fill="#fff6d6" stroke="#ff3b30" stroke-width="2" style="transform-box:fill-box;transform-origin:50%% 50%%"/></g>' % C]
    else:
        fl = "".join('<g class="anFlD">%s</g>' % fleche(pt(B, RC - 15, t), pt(B, RC - 1, t), 2.1, "#ff9a7a") for t in [225 + (i - 3) * 7.2 for i in range(7)])
        o += ['<g data-de="5" data-a="6"><g id="anPlD">', *bras(c1, pli), '<g id="anRd" clip-path="url(#anCD)"><path d="%s" stroke="#ff3b30" stroke-width="13" opacity=".34" fill="none"/></g></g>' % arc, *u, "<g>" + fl + "</g>", '<path id="anArc" pathLength="1" stroke-dasharray="1" d="%s" fill="none" stroke="#ffd66b" stroke-width="4.500" stroke-linecap="round"/></g>' % arc]
    o += ["</g></g></g>"]
o += ['<g data-de="1" data-a="3"><text class="asc-sm asc-c" x="200" y="24">la borne, coupée et vue de dessus</text></g>', '<g data-de="4" data-a="6"><text class="asc-sm asc-c asc-jaune" x="200" y="24">la même force, des deux côtés</text></g>',
      '<g data-de="4" data-a="6"><text class="asc-sm asc-c asc-jaune" x="101" y="270">tout le choc sur un point</text></g>', '<g data-de="5" data-a="6"><text class="asc-sm asc-c asc-jaune" x="299" y="270">le choc s\'étale</text></g>']
p = pathlib.Path(__file__).with_name("dessin.svg"); p.write_text("\n".join(o) + "\n", encoding="utf-8"); print("✔", p.name, len("\n".join(o)) // 1024, "Ko ; contact :", "1 sommet /", "arc de %.0f unités" % (2 * math.asin(h / RC) * RC))
