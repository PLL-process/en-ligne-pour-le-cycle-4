"""Rejouer les 74 parcours dans un profil de test temporaire, hors du navigateur de l’élève."""  # Playwright et Chromium.
import json, tempfile, shutil  # Préparer une copie isolée.
from pathlib import Path  # Résoudre tous les chemins depuis ce fichier.
from playwright.sync_api import sync_playwright  # Lancer le navigateur de test.
ici = Path(__file__).resolve().parent  # Dossier de la banque.
pages = list(json.loads((ici/'cas.json').read_text(encoding='utf-8')))  # Ordre du manifeste.
with tempfile.TemporaryDirectory() as dossier, sync_playwright() as navigateur:  # Ne jamais ouvrir un profil utilisateur.
    base = Path(dossier)  # Racine de test isolée.
    for nom in pages:  # Reproduire les chemins relatifs.
        cible = base / nom  # Fichier de test.
        cible.parent.mkdir(parents=True, exist_ok=True)  # Maintenir l’arborescence.
        shutil.copyfile(ici.parent/nom,cible)  # Copier seulement le HTML à examiner.
    shutil.copyfile(ici/'tests_parcours.js',base/'banc.js')  # Utiliser les mêmes assertions.
    banc = base/'banc.html'  # Créer la page de test hors du dépôt.
    banc.write_text('<meta charset=utf-8><title>Banc local du thème 1</title><h1>Essais</h1><pre>Écarts</pre><iframe height=824></iframe><script>const pages='+json.dumps(pages)+'</script><script src=banc.js></script>',encoding='utf-8')  # Uniquement les copies locales.
    chrome = navigateur.chromium.launch(args=['--allow-file-access-from-files'])  # Autoriser les cadres du banc hors ligne.
    page = chrome.new_page()  # Aucune donnée sauvegardée en amont.
    page.context.set_offline(True)  # Aucune connexion requise.
    page.goto(banc.as_uri())  # Démarrer les essais.
    page.wait_for_function('document.querySelector("pre").textContent.includes("FIN ")', timeout=240000)  # Attendre le dernier cas.
    rapport = page.locator("pre").text_content()  # Lire tous les écarts.
    print(rapport)  # Conserver la synthèse.
    chrome.close()  # Fermer le profil temporaire.
    if not pages or not rapport.endswith(f"FIN {2*len(pages)}/{2*len(pages)}"): raise SystemExit(1)  # Échec au moindre écart.
