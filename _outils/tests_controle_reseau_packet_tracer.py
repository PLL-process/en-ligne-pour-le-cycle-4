# -*- coding: utf-8 -*-
"""tests_controle_reseau_packet_tracer.py — le banc de la clé de voûte n°389.

Usage : python3 _outils/tests_controle_reseau_packet_tracer.py
Sortie : 0 tous les cas passent · 1 un cas échoue.
"""
import contextlib, io, os, pathlib, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import controle_reseau_packet_tracer as C  # noqa: E402

PNG = (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x02\x00\x00\x00"
       b"\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc\xf8\xff\xff?\x00\x05\xfe\x02\xfe\xa7\x9a\xa0\xa0"
       b"\x00\x00\x00\x00IEND\xaeB`\x82")
ALT = "Le réseau dans Packet Tracer : deux PC reliés par câble au commutateur, une tablette en Wi-Fi."
DECL = ("| `Images/reseau_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2, 11/12/2026, sur "
        "l'arrière-plan du plan du collège | image-objet | interface © Cisco Systems, Inc. | 1 Ko |\n")
CREDIT = '<p class="capture-pt-credit">Capture : Cisco Packet Tracer 8.2 · © Cisco Systems, Inc.</p>'
PKT = '<a href="reseau.pkt" download>📦 Le fichier Packet Tracer</a>'


def jouer(racine, registre=None, gardes=None):
    s, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(s), contextlib.redirect_stderr(e):
        code = C.main(racine=str(racine), registre={} if registre is None else registre,
                      gardes={} if gardes is None else gardes)
    return code, s.getvalue() + e.getvalue()


def main():
    echecs, n = [], 0

    def cas(titre, fichiers, attendu_code, attendu="", registre=None, gardes=None):
        nonlocal n
        n += 1
        with tempfile.TemporaryDirectory() as tmp:
            for rel, contenu in fichiers.items():
                p = pathlib.Path(tmp, rel)
                p.parent.mkdir(parents=True, exist_ok=True)
                if isinstance(contenu, bytes):
                    p.write_bytes(contenu)
                else:
                    p.write_text(contenu, encoding="utf-8")
            code, texte = jouer(tmp, registre, gardes)
        if code != attendu_code:
            echecs.append("%s : sort à %d, attendu %d\n     %s" % (titre, code, attendu_code, texte.strip()[:400]))
        elif attendu and attendu not in texte:
            echecs.append("%s : message sans « %s »\n     %s" % (titre, attendu, texte.strip()[:400]))

    page = lambda corps: "<!doctype html><html><body>%s</body></html>" % corps
    img = lambda nom="reseau_packet_tracer.png", alt=ALT: (
        '<img class="figure capture-pt" src="Images/%s" width="1100" height="922" alt="%s">' % (nom, alt))
    bonne = {"sequence_x.html": page(img() + CREDIT + PKT), "Images/reseau_packet_tracer.png": PNG,
             "reseau.pkt": b"pkt", "SOURCES_MEDIAS.md": DECL}

    # Règle n°299 : rien lu, c'est une panne.
    cas("une racine sans page est en panne", {"notes.md": "rien"}, 2)

    # R1 — les dessins de réseau
    cas("une page sans réseau passe", {"s.html": page("<p>Le commutateur relie les appareils.</p>")}, 0,
        "0 dessin(s) en attente")
    cas("un écran de Packet Tracer reconstitué hors registre est refusé",
        {"s.html": page('<img src="Images/pt_ip_configuration.svg" alt="x">')}, 1, "1 dessin(s) de réseau hors registre")
    cas("une topologie dessinée hors registre est refusée",
        {"s.html": page('<object data="Images/serre_topologie_etoile.svg"></object>')}, 1, "n°389")
    cas("un dessin cité par un script de QCM compte aussi",
        {"q.html": page('<script>const Q=[{img:{src:"Images/reseau_local_schema.svg"}}]</script>')}, 1, "hors registre")
    cas("un dessin en attente, au bon compte, passe",
        {"s.html": page('<img src="Images/pt_ping.svg" alt="x"><img src="Images/reseau_a.svg" alt="y">')}, 0,
        "2 dessin(s) en attente", registre={"s.html": 2})
    cas("un registre au mauvais compte est refusé",
        {"s.html": page('<img src="Images/pt_ping.svg" alt="x">')}, 1, "registre périmé", registre={"s.html": 2})
    cas("une page du registre disparue est refusée", {"t.html": page("<p>rien</p>")}, 1, "n'existe plus",
        registre={"s.html": 1})
    cas("un dessin justifié dans GARDES passe",
        {"s.html": page('<img src="Images/reseau_zigbee_maillage.svg" alt="x">')}, 0,
        gardes={"reseau_zigbee_maillage.svg": "concept"})
    cas("un dessin en commentaire ne compte pas",
        {"s.html": page('<!-- <img src="Images/pt_ping.svg"> -->')}, 0)
    cas("un nom sans mot de réseau n'est pas un dessin de réseau",
        {"s.html": page('<img src="Images/table_routage_jeu.svg" alt="x"><img src="Images/plan_adressage.svg" alt="y">')}, 0)

    # R2 — la capture bien déclarée
    cas("une capture bien faite passe", bonne, 0, "1 capture(s) de Packet Tracer")
    cas("une capture introuvable est refusée", {k: v for k, v in bonne.items() if not k.startswith("Images/")}, 1,
        "fichier introuvable")
    cas("un alt trop court est refusé", dict(bonne, **{"sequence_x.html": page(img(alt="réseau") + CREDIT + PKT)}), 1,
        "texte alt")
    cas("une capture non déclarée est refusée", dict(bonne, **{"SOURCES_MEDIAS.md": "| autre | rien |\n"}), 1,
        "Capture d'écran réelle")
    cas("une déclaration sans Cisco est refusée",
        dict(bonne, **{"SOURCES_MEDIAS.md": DECL.replace("Cisco Packet Tracer", "Packet Tracer")
                                                .replace("© Cisco Systems, Inc.", "CC0")}), 1, "SOURCES_MEDIAS")
    cas("une capture sans arrière-plan déclaré est refusée (R4)",
        dict(bonne, **{"SOURCES_MEDIAS.md": DECL.replace(", sur l'arrière-plan du plan du collège", "")}), 1, "R4")
    cas("une page sans crédit © Cisco est refusée", dict(bonne, **{"sequence_x.html": page(img() + PKT)}), 1,
        "© Cisco")
    cas("une capture trop lourde est refusée",
        dict(bonne, **{"Images/reseau_packet_tracer.png": PNG + b"0" * (301 * 1024)}), 1, "plus de 300 Ko")
    cas("le nom *_packet_tracer.png suffit à la reconnaître",
        dict(bonne, **{"sequence_x.html": page('<img src="Images/reseau_packet_tracer.png" alt="court">' + CREDIT + PKT)}),
        1, "texte alt")

    # R3 — le fichier suit l'image
    cas("une séquence sans lien .pkt est refusée", dict(bonne, **{"sequence_x.html": page(img() + CREDIT)}), 1,
        "fichier .pkt")
    cas("un lien .pkt vers un fichier absent est refusé", {k: v for k, v in bonne.items() if k != "reseau.pkt"}, 1,
        "fichier .pkt introuvable")
    cas("un QCM n'a pas à proposer le .pkt",
        {"qcm_x.html": page(img() + CREDIT), "Images/reseau_packet_tracer.png": PNG, "SOURCES_MEDIAS.md": DECL}, 0)
    cas("une synthèse n'a pas à proposer le .pkt",
        {"synthese_x.html": page(img() + CREDIT), "Images/reseau_packet_tracer.png": PNG, "SOURCES_MEDIAS.md": DECL}, 0)

    # Le dépôt lui-même : le registre est à jour.
    n += 1
    s, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(s), contextlib.redirect_stderr(e):
        code = C.main(muet=True)
    if code != 0:
        echecs.append("le dépôt lui-même : sort à %d\n     %s" % (code, (s.getvalue() + e.getvalue()).strip()[:600]))

    for x in echecs:
        print("✗ " + x)
    print("%d / %d cas passent" % (n - len(echecs), n))
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
