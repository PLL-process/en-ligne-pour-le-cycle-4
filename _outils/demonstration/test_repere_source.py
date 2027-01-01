#!/usr/bin/env python3
"""Régression du lot A : un repère de lecture ne remplace jamais sa preuve."""
import json
import hashlib
import pathlib
import tempfile
import unittest
from PIL import Image
import poser


class RepereSource(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dossier = pathlib.Path(self.tmp.name)
        Image.new('RGB', (400, 200), 'white').save(self.dossier / 'preuve.png')
        self.rep = self.dossier / 'preuve_repere_b14.svg'
        self.rep.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="632" viewBox="0 0 760 632"/>', encoding='utf-8')
        self.im = {'src': 'preuve.png', 'alt': 'Capture originale, un cadre indique le champ à lire.',
                   'legende': 'La preuve.', 'zoom': [0, 0, 84, 100], 'vise': [1, 2, 3, 4],
                   'repere': 'preuve_repere_b14.svg'}

    def tearDown(self):
        self.tmp.cleanup()

    def test_repere_distinct_de_la_preuve(self):
        h = poser.figure(self.im, self.dossier, 'test')
        self.assertIn('href="preuve.png"', h)
        self.assertIn('<img src="preuve_repere_b14.svg" width="760" height="632" loading="lazy"', h)
        self.assertIn('data-b14-repere="1"', h)
        self.assertNotIn('dm-vise', h)
        self.assertNotIn('aspect-ratio', h)
        self.assertIn('<figcaption>La preuve.</figcaption>', h)

    def test_original_seul_reste_le_rendu_historique(self):
        im = {k: v for k, v in self.im.items() if k != 'repere'}
        h = poser.figure(im, self.dossier, 'test')
        self.assertIn('href="preuve.png"', h)
        self.assertIn('src="preuve.png" width="400" height="200"', h)
        self.assertIn('dm-vise', h)
        self.assertIn('aspect-ratio', h)
        self.assertNotIn('data-b14-repere', h)

    def test_repere_absent_ou_incoherent_refuse(self):
        for path in ('preuve_repere_b15.svg', 'https://example.org/repere.svg', '../preuve_repere_b14.svg'):
            with self.subTest(path=path), self.assertRaises(SystemExit):
                poser.figure(dict(self.im, repere=path), self.dossier, 'test')

    def test_repere_dimensions_invalides_refuse(self):
        self.rep.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="0" height="632"/>', encoding='utf-8')
        with self.assertRaises(SystemExit):
            poser.figure(self.im, self.dossier, 'test')

    def test_typographie_espaces_non_semantiques_ne_regenere_pas(self):
        debut = '<!-- demonstration-394 « test » : début (poser.py, donnée demonstrations_*.json) -->'
        fin = '<!-- demonstration-394 « test » : fin -->'
        page = debut + '\n<p>Une durée donnée ; elle expire.</p>\n' + fin
        self.assertEqual(poser.placer(page, {'id': 'test'}, '<p>Une durée donnée&nbsp;; elle expire.</p>', 'test'), page)
        self.assertNotEqual(poser.placer(page, {'id': 'test'}, '<p>Une durée inconnue&nbsp;; elle expire.</p>', 'test'), page)

    def test_deux_pages_publiees_strictement_identiques(self):
        dossiers = [
          ('5e', 'sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html', 9),
          ('4e', 'sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html', 8),
        ]
        root = poser.RACINE / 'theme-2-structure-fonctionnement-comportement' / 'C4-decrire-et-caracteriser-lorganisation'
        for niveau, nom, nombre in dossiers:
            fiche = root / niveau / (niveau + '_C4.7') / ('demonstrations_' + niveau + '_C4.7.json')
            with self.subTest(niveau=niveau):
                j = json.loads(fiche.read_text(encoding='utf-8'))
                reperes = [e['image'] for b in j.get('demonstrations', []) + j.get('methodes', []) for e in b['etapes'] if e.get('image', {}).get('repere')]
                self.assertEqual(len(reperes), nombre, 'Toutes les occurrences de repères doivent être décrites dans la source')
                page, avant, apres, _, _ = poser.rendre(fiche)
                self.assertEqual(page.name, nom)
                self.assertTrue(avant == apres, 'Une régénération ne doit changer aucun octet du HTML')

    def test_manifest_hors_ligne_sources_exactes(self):
        root = poser.RACINE
        manifest = json.loads((root / '_ressources-communes/hors-ligne/seances.json').read_text(encoding='utf-8'))
        count = 0
        for path, lots in manifest['pages'].items():
            if not ('reseau_local_packet_tracer' in path or 'sos_serre_packet_tracer' in path):
                continue
            for key, lot in lots.items():
                for f in lot['files']:
                    if f['path'] != path and not pathlib.PurePosixPath(f['path']).name.startswith('demonstrations_'):
                        continue
                    with self.subTest(path=f['path'], lot=key):
                        b = (root / f['path']).read_bytes()
                        sha = hashlib.sha1(f'blob {len(b)}\0'.encode() + b).hexdigest()
                        self.assertEqual((f['sha'], f['size']), (sha, len(b)))
                    count += 1
        self.assertEqual(count, 14)


if __name__ == '__main__':
    unittest.main()
