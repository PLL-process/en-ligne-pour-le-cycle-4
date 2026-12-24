#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dessine « La pluie sur deux têtes de borne » (dessin.svg). Redessiné le 23/12/2026 : une vraie averse, le lecteur en coupe, l'eau qui monte
puis entre, l'eau qui glisse et tombe. Les phrases, la voix et les étapes ne changent pas.
    python3 dessiner.py && python3 ../../../../../../_outils/animation_scenes/poser.py .
Chaque mouvement joue un nombre fini de fois, à l'entrée dans son étape (attribut data-scene posé par le lecteur). Sans mouvement (réglage du système,
impression), chaque étape montre son image finale : les formes sont dessinées dans leur état final, les animations partent d'ailleurs."""
import math, pathlib, random
ID = "pluie-borne-inclinee-pas-a-pas"; R = random.Random(7); o = []
P1, P2 = (236, 126), (356, 182); PENTE = (P2[1] - P1[1]) / (P2[0] - P1[0]); A = math.degrees(math.atan(PENTE)); SOL = 300
def sol(x, cote):
    """La hauteur où la goutte touche : la tête de la borne, ou le sol."""
    if cote == "g": return (141 if 62 < x < 148 else 150) if 40 <= x <= 170 else SOL + 4
    return P1[1] + (x - P1[0]) * PENTE - (9 if 253 < x < 339 else 1) if P1[0] <= x <= P2[0] else SOL + 4
def averse(etape, cote, n, tours):
    """n traits de pluie et leur éclaboussure, même période (0,9 s), départs au hasard, `tours` passages."""
    a, b = ((14, 196) if cote == "g" else (212, 392)); g = ['<g class="plA" data-de="%d" data-a="%d">' % (etape, etape)]
    for i in range(n):
        x = a + (b - a) * (i + R.random()) / n; y = sol(x, cote); l = R.uniform(9, 15); s = 'style="animation-delay:%.2fs;animation-iteration-count:%d"' % (R.uniform(0, 0.9), tours)
        g.append('<line class="plT" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke-width="%.1f" %s/>' % (x, x, y - l, y, R.uniform(1.1, 1.9), s))
        g.append('<path class="plE" d="M%.1f %.1fq-3.4 -1.2 -4.6 -5m4.6 5q3.4 -1.2 4.6 -5m-4.6 4v-6" %s/>' % (x, y, s))
    return g + ["</g>"]
def perle(x, y, r=3.1, cl="", st=""):
    return '<g%s%s><ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="url(#plEau)"/><ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#fff" opacity=".85"/></g>' % (' class="%s"' % cl if cl else "", ' style="%s"' % st if st else "", x, y, r * 1.15, r * 0.82, x - r * 0.35, y - r * 0.3, r * 0.3, r * 0.2)
def lecteur(p):
    """Le lecteur en coupe, centré sur le dessus de la tête : une vitre, son joint, et la carte dessous."""
    return ['<rect x="-39" y="1" width="78" height="27" rx="3" fill="#071022" stroke="#53688a" stroke-width="1"/>',
            '<rect x="-34" y="17" width="68" height="4" rx="1" fill="#2c8a57"/><rect x="-24" y="11" width="14" height="6" rx="1" fill="#1b2230" stroke="#8fa3bd" stroke-width=".7"/><rect x="4" y="12.500" width="9" height="4.500" rx="1" fill="#1b2230" stroke="#8fa3bd" stroke-width=".7"/><circle cx="24" cy="14.500" r="2.500" fill="#c9a24b"/>',
            '<rect x="-43" y="-8" width="86" height="9" rx="3" fill="url(#plVitre)" stroke="#ffd66b" stroke-width="1.600"/><path d="M-37 -5.500h40" stroke="#fff" stroke-width="1.200" stroke-linecap="round" opacity=".55"/>',
            '<rect x="-46" y="-3" width="3" height="6" rx="1" fill="#0d1526"/><rect x="43" y="-3" width="3" height="6" rx="1" fill="#0d1526"/>']
def temoin(x, y, bon):
    c, m = ("#81fba1", '<path d="M-4 .3L-1.200 3.200L4.200 -3.200" fill="none" stroke="#0a2a16" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>') if bon else ("#ff7b88", '<path d="M-3.200 -3.200L3.200 3.200M3.200 -3.200L-3.200 3.200" fill="none" stroke="#3a0710" stroke-width="2.200" stroke-linecap="round"/>')
    return '<g transform="translate(%s %s)"><circle r="13" fill="%s" opacity=".22"/><circle r="8" fill="%s"/>%s</g>' % (x, y, c, c, m)
def etiquette(x, l1, l2, coul="asc-jaune"):
    return ['<rect class="plC" x="%d" y="8" width="172" height="46" rx="9" fill="#050f24" fill-opacity=".9"/>' % (x - 86), '<text class="asc-sm asc-c %s" x="%d" y="27">%s</text>' % (coul, x, l1), '<text class="asc-sm asc-c %s" x="%d" y="45">%s</text>' % (coul, x, l2)]

S = "#" + ID
o += ["<style>",
 S + " .plT{stroke:#bfe9ff;stroke-linecap:round;opacity:0}", S + " .plE{fill:none;stroke:#dff5ff;stroke-width:1.1;stroke-linecap:round;opacity:0;transform-box:fill-box;transform-origin:50% 100%}",
 S + " #plG," + S + " #plD{transition:opacity .5s}", S + '[data-scene="4"] #plD,' + S + '[data-scene="5"] #plG{opacity:.28}', S + " #plGris{opacity:0}",
 "@media (prefers-reduced-motion:no-preference){",
 *[S + '[data-scene="%d"] .plA[data-de="%d"] .plT{animation:plChute .9s linear both}' % (k, k) + S + '[data-scene="%d"] .plA[data-de="%d"] .plE{animation:plEclat .9s linear both}' % (k, k) for k in (2, 4, 5)],
 S + '[data-scene="2"] .plP{animation:plPose 1.5s cubic-bezier(.5,0,.9,.6) .7s both}', S + '[data-scene="4"] #plFlaque{animation:plMonte 3.4s cubic-bezier(.3,.6,.4,1) .5s both}', S + '[data-scene="4"] #plEntre{animation:plTrait 1.5s ease-in 3.6s both}', S + '[data-scene="4"] #plFond2{animation:plParait .7s ease-out 4.9s both}', S + '[data-scene="4"] #plPanne{animation:plParait .3s ease-out 5.4s both}', S + '[data-scene="4"] #plMarche{animation:plPart .3s ease-out 5.4s both}',
 S + '[data-scene="5"] .plB{animation:plGlisse 1.9s cubic-bezier(.45,.05,.75,.6) both}', S + '[data-scene="5"] #plMare{animation:plEtale 4.6s ease-out 1.6s both}', S + '[data-scene="5"] #plFleche{animation:plTrait .9s ease-out .3s both}', S + '[data-scene="5"] #plPointe{animation:plParait .3s ease-out 1.1s both}',
 "}",
 "@keyframes plPose{from{transform:translateY(-160px)}85%{transform:none}92%{transform:translateY(-3px)}to{transform:none}}", "@keyframes plChute{0%{transform:translateY(-190px);opacity:0}8%{opacity:.8}44%{transform:none;opacity:.8}45%,to{transform:none;opacity:0}}",
 "@keyframes plEclat{0%,44%{opacity:0;transform:scale(.2)}50%{opacity:.95;transform:scale(.55)}80%,to{opacity:0;transform:scale(1.15)}}",
 "@keyframes plMonte{from{transform:scale(.55,.06)}40%{transform:scale(1,.3)}to{transform:none}}", "@keyframes plTrait{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}", "@keyframes plParait{from{opacity:0}to{opacity:1}}", "@keyframes plPart{from{opacity:1}to{opacity:0}}",
 "@keyframes plGlisse{0%{transform:none;opacity:0}8%{opacity:1}66%{transform:translate(var(--x),var(--y));opacity:1}96%{transform:translate(calc(var(--x) + 5px),calc(var(--y) + 116px));opacity:1}to{transform:translate(calc(var(--x) + 5px),calc(var(--y) + 116px));opacity:0}}",
 "@keyframes plEtale{from{transform:scaleX(.08);opacity:0}15%{opacity:1}to{transform:none;opacity:1}}",
 "@media print{" + S + " #plNuit{display:none}" + S + " .plC{fill:#fff;stroke:#999}}", "</style>"]
o += ['<defs><linearGradient id="plCiel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a35"/><stop offset=".85" stop-color="#1c3a58"/></linearGradient>',
 '<linearGradient id="plSol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a4560"/><stop offset="1" stop-color="#0b1729"/></linearGradient>',
 '<linearGradient id="plMetal"><stop offset="0" stop-color="#18243a"/><stop offset=".12" stop-color="#8ba1c0"/><stop offset=".3" stop-color="#4c6183"/><stop offset=".72" stop-color="#30425f"/><stop offset="1" stop-color="#131d30"/></linearGradient>',
 '<linearGradient id="plTete" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d95b6"/><stop offset=".18" stop-color="#4a5f82"/><stop offset="1" stop-color="#22314b"/></linearGradient>',
 '<linearGradient id="plVitre" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d7ba3"/><stop offset=".5" stop-color="#16243d"/><stop offset="1" stop-color="#31486b"/></linearGradient>',
 '<linearGradient id="plEau" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d6f4ff"/><stop offset=".45" stop-color="#61cdf5"/><stop offset="1" stop-color="#2585c7"/></linearGradient>',
 '<radialGradient id="plLueur"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".5"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></radialGradient></defs>',
 '<g id="plNuit"><rect width="400" height="340" fill="url(#plCiel)"/>' + "".join('<circle cx="%d" cy="%d" r="%d" fill="url(#plLueur)" opacity="%.2f"/>' % c for c in ((18, 238, 15, .7), (31, 252, 9, .9), (199, 232, 13, .7), (212, 250, 19, .55), (188, 262, 8, .9), (224, 226, 7, .8), (384, 236, 17, .65), (393, 262, 10, .8))) + '',
 '<rect y="%d" width="400" height="%d" fill="url(#plSol)"/><path d="M0 %dH400" stroke="#7d9bd6" stroke-width="1.500" opacity=".7"/><rect x="62" y="%d" width="86" height="34" fill="#8ba1c0" opacity=".10"/><rect x="254" y="%d" width="86" height="34" fill="#8ba1c0" opacity=".10"/></g>' % (SOL - 2, 42, SOL - 2, SOL, SOL)]
# les deux bornes
o += ['<g id="plG">', '<rect x="66" y="190" width="78" height="%d" fill="url(#plMetal)"/><rect x="60" y="%d" width="90" height="7" rx="2" fill="#5a7092"/>' % (SOL - 194, SOL - 6), '<rect x="40" y="150" width="130" height="46" rx="7" fill="url(#plTete)" stroke="#a9bcd8" stroke-width="1.200"/>',
      '<g transform="translate(105 149)">', *lecteur("g"), "</g>",
      '<g data-de="4" data-a="6"><path id="plFlaque" d="M58 141Q60 130 76 128.500Q105 126 134 128.500Q150 130 152 141Q105 144.500 58 141Z" fill="url(#plEau)" fill-opacity=".9" stroke="#e6f9ff" stroke-width="1" style="transform-box:fill-box;transform-origin:50% 100%"/><path id="plEntre" pathLength="1" stroke-dasharray="1" d="M149.500 141V150Q149 156 143 158L128 163" fill="none" stroke="#61cdf5" stroke-width="3" stroke-linecap="round"/><path id="plFond2" d="M72 176.500V171Q90 168.500 105 170.500T138 170V176.500Z" fill="#61cdf5" fill-opacity=".85"/></g>',
      '<g data-de="1" data-a="4" id="plMarche">%s</g>' % temoin(155, 184, True), '<g data-de="4" data-a="6"><g id="plPanne">%s</g></g>' % temoin(155, 184, False), "</g>"]
b1 = [P1, P2, (P2[0], 206), (P1[0], 206)]
o += ['<g id="plD">', '<rect x="258" y="200" width="78" height="%d" fill="url(#plMetal)"/><rect x="252" y="%d" width="90" height="7" rx="2" fill="#5a7092"/>' % (SOL - 204, SOL - 6), '<path d="M%d %dQ%d %d %d %dL%d %dQ%d %d %d %dV200Q%d 206 %d 206H242Q%d 206 %d 200Z" fill="url(#plTete)" stroke="#a9bcd8" stroke-width="1.200"/>' % (P1[0], P1[1] + 6, P1[0], P1[1], P1[0] + 5, P1[1] + 2, P2[0] - 5, P2[1] - 2, P2[0], P2[1], P2[0], P2[1] + 6, P2[0], P2[0] - 6, P1[0], P1[0]),
      '<g transform="translate(%.1f %.1f) rotate(%.2f)">' % ((P1[0] + P2[0]) / 2, (P1[1] + P2[1]) / 2 - 1, A), *lecteur("d"), "</g>",
      temoin(252, 192, True)]
o += ['<g data-de="5" data-a="6"><g id="plMare" style="transform-box:fill-box;transform-origin:50% 50%"><ellipse cx="364" cy="306" rx="31" ry="5.500" fill="url(#plEau)" fill-opacity=".85"/><ellipse cx="357" cy="304.500" rx="12" ry="1.300" fill="#fff" opacity=".6"/></g></g>']
g = ['<g data-de="5" data-a="5">']
for i in range(13):                                                  # treize gouttes glissent sur la pente, quittent le bord bas et tombent au sol
    u = [0.10, 0.45, 0.72, 0.25, 0.6, 0.02, 0.38, 0.8, 0.18, 0.52, 0.3, 0.66, 0.08][i]; x, y = P1[0] + u * 120, P1[1] + u * 56 - 8; g.append(perle(x, y, 2.6 + (i % 3) * 0.5, "plB", "opacity:0;--x:%.0fpx;--y:%.0fpx;animation-delay:%.2fs" % ((1 - u) * 120 + 4, (1 - u) * 56 + 2, 0.35 + i * 0.36)))
o += g + ["</g>", "</g>"]
for k, tours in ((2, 5), (4, 7), (5, 7)):
    if k != 5: o += averse(k, "g", 38, tours)
    if k != 4: o += averse(k, "d", 38, tours)
o += ['<g data-de="2" data-a="2">', perle(105, 138, 4.6, "plP"), perle(300, 144, 4.6, "plP"), "</g>"]      # la goutte de la phrase : une sur chaque lecteur
# étape 3 : les gouttes posées, l'image est arrêtée
o += ['<g data-de="3" data-a="3">'] + [perle(x, 139.5, r) for x, r in ((70, 2.6), (84, 3.4), (101, 2.8), (116, 3.6), (133, 2.7))] + [perle(x, 148.6, r) for x, r in ((48, 2.5), (160, 2.8))] + [perle(P1[0] + u * 120 + 3.4, P1[1] + u * 56 - 8.4, r) for u, r in ((0.2, 2.7), (0.35, 3.5), (0.5, 2.8), (0.64, 3.5), (0.8, 2.6))] + ["</g>"]
# les mots
o += ['<g data-de="1" data-a="1"><path d="M105 116V137M306 108L300 140" stroke="#ffd66b" stroke-width="1.500"/><text class="asc-sm asc-c asc-jaune" x="105" y="110">lecteur</text><text class="asc-sm asc-c asc-jaune" x="308" y="102">lecteur</text></g>',
      '<text class="asc-c asc-gras" x="105" y="329">tête plate</text><text class="asc-c asc-gras" x="296" y="329">tête inclinée</text>',
      '<g data-de="4" data-a="6">', *etiquette(103, "l'eau reste sur", "le lecteur : panne"), "</g>",
      '<g data-de="5" data-a="6"><path id="plFleche" pathLength="1" stroke-dasharray="1" d="M262 108L336 142.500" fill="none" stroke="#ffd66b" stroke-width="3" stroke-linecap="round"/><path id="plPointe" d="M346 147L333.500 147.500L338.500 136.500Z" fill="#ffd66b"/>', *etiquette(296, "l'eau s'écoule,", "le lecteur reste sec"), "</g>"]
sortie = pathlib.Path(__file__).with_name("dessin.svg"); sortie.write_text("\n".join(o) + "\n", encoding="utf-8"); print("✔", sortie.name, len("\n".join(o)) // 1024, "Ko")
