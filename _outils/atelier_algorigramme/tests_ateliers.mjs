// Exécuter avec Node et Playwright depuis une copie du dépôt. CHROMIUM_PATH accepte un Chromium local.
import assert from "node:assert/strict"; // Interrompre la recette sur une incohérence.
import { execFileSync } from "node:child_process"; // Recenser les pages suivies par Git.
import { fileURLToPath, pathToFileURL } from "node:url"; // Ouvrir les pages sans serveur.
import path from "node:path"; // Construire les chemins du dépôt.
import { chromium } from "playwright"; // Piloter les formulaires dans un vrai navigateur.

const racine = fileURLToPath(new URL("../../", import.meta.url)); // Retourner à la racine depuis _outils.
const pages = execFileSync("git", ["grep", "-l", "<!-- atelier-algorigramme : moteur -->", "--", "theme-*/*.html"], {cwd: racine, encoding: "utf8"}).trim().split("\n"); // Suivre également les nouvelles poses.
const navigateur = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || undefined}); // Lancer Chromium sans service distant.
const totaux = {pages: 0, ateliers: 0, essais: 0}; // Résumer les épreuves réellement traversées.
try { // Fermer le navigateur même si une assertion échoue.
  for (const fichier of pages) { // Vérifier chaque insertion dans sa page hôte.
    const page = await navigateur.newPage(); // Isoler les sauvegardes entre pages.
    const erreurs = []; // Recueillir aussi les erreurs levées par la séance hôte.
    page.on("pageerror", erreur => erreurs.push(erreur.message)); // Garder le diagnostic lié à la page.
    await page.route(/^https?:/, route => route.abort()); // Éprouver le mode hors connexion.
    await page.goto(pathToFileURL(path.resolve(racine, fichier)).href); // Ouvrir le fichier distribué.
    for (const atelier of await page.locator(".ag-atelier").all()) { // Une page peut présenter plusieurs situations.
      const compte = await atelier.evaluate(racineAtelier => { // Actionner les formes et leurs véritables commandes.
        const lire = selecteur => racineAtelier.querySelector(selecteur); // Cibler exclusivement cet atelier.
        const modele = JSON.parse(lire('script[type="application/json"]').textContent); // Charger ses scénarios.
        if (!racineAtelier.agPret) throw Error("Atelier non initialisé"); // Vérifier le branchement avec la page.
        for (const forme of racineAtelier.querySelectorAll("[data-place]")) { // Compléter dans chaque symbole.
          forme.dispatchEvent(new KeyboardEvent("keydown", {key: "Enter", bubbles: true})); // Ouvrir la palette au clavier.
          const attendu = modele.etiquettes[modele.noeuds[forme.dataset.place].texte][0]; // Prendre la construction de référence.
          const choix = Array.from(racineAtelier.querySelectorAll(".ag-options button")); // Lire les étiquettes proposées.
          choix.find(bouton => bouton.textContent === attendu).click(); // Fermer la palette avec la réponse.
        } // Toutes les formes sont renseignées.
        for (const [indice, essai] of modele.essais.entries()) { // Inclure les bornes, refus et reprises.
          const radio = racineAtelier.querySelectorAll(".ag-cas input")[indice]; // Changer le capteur du scénario.
          radio.checked = true; // Choisir même sur un onglet de séance initialement masqué.
          radio.dispatchEvent(new Event("change", {bubbles: true})); // Demander une nouvelle prévision.
          lire(".ag-prevision").value = "Je prévois le résultat avant de suivre les flèches."; // Saisir une hypothèse.
          lire(".ag-prevision").dispatchEvent(new Event("input", {bubbles: true})); // Sauver la réponse.
          for (let pas = 0; pas <= 66 && !lire(".ag-bilan").textContent; pas++) lire(".ag-pas").click(); // Atteindre la sortie ou le retour du tour.
          if (!lire(".ag-bilan").textContent.startsWith("Ce trajet respecte")) throw Error(modele.code + " · " + essai.titre); // Identifier le scénario en défaut.
        } // Chaque essai a montré son effet à l'élève.
        lire(".ag-verifier").click(); // Vérifier toute la construction dans la séance.
        if (!lire(".ag-bilan").textContent.startsWith("Tous les essais")) throw Error(modele.code + " · bilan"); // Contrôler la validation globale.
        return modele.essais.length; // Compter les exécutions effectuées.
      }); // Fin de la vérification d'un atelier.
      totaux.essais += compte; // Additionner les situations testées.
      totaux.ateliers++; // Compter cette insertion.
    } // Fin des ateliers de la page.
    assert.deepEqual(erreurs, [], fichier); // Révéler les erreurs de l'atelier comme de son intégration.
    await page.close(); // Libérer le document terminé.
    totaux.pages++; // Comptabiliser les pages effectivement vérifiées.
  } // Fin du contrôle des thèmes.
  console.log(totaux); // Rendre les chiffres de la recette.
} finally { await navigateur.close(); } // Fermer Chromium.
