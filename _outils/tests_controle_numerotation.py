"""Banc de controle_numerotation.py (13 cas). python3 _outils/tests_controle_numerotation.py"""
import pathlib
import sys
import unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from controle_numerotation import audit_html, audit_mission

class AuditTests(unittest.TestCase):
    def test_double_activity_same_session(self):
        h='<main><section class="seance-panel" id="s1"><h2>Activité 1a — observation</h2><h2>Activité 1 a — test</h2><h2>Activité 1b — comparer</h2></section></main>'
        a=audit_html(h)
        self.assertEqual([x['code'] for x in a],['ACTIVITE_NUMERO_REPETE'])
        self.assertEqual(a[0]['token'],'1a')

    def test_no_false_positive_navigation_subdivision_metadata(self):
        h='<main><nav><h2>Activité 1a — observation</h2><a href="#a1">Activité 1a</a></nav><section id="s1" class="seance-panel"><section id="a1" class="activite"><h2>Activité 1 — observation</h2><header><span class="num">Activité 1</span></header><h3>Activité 1a — lire</h3><h3>Activité 1b — noter</h3></section></section><section id="s2" class="seance-panel"><h2>Activité 1a — autre séance</h2></section></main>'
        a=audit_html(h)
        self.assertEqual([x['code'] for x in a],['ACTIVITE_REPRISE_INTER_SEANCES'])
        self.assertEqual(a[0]['niveau'],'A_VERIFIER')

    def test_bis_ter_quater_not_base_number(self):
        h='<section class="seance-panel" id="s2"><h2>Activité 2 — analyser</h2></section><section class="seance-panel" id="s3"><h2>Activité 2 bis — simuler</h2><h2>Activité 2 ter — protocole</h2><h2>Activité 2 quater — vérifier</h2></section>'
        self.assertEqual(audit_html(h),[])

    def test_bare_subactivity_number_same_parent(self):
        h='<section class="seance-panel" id="s1"><h2>Activité 1 — Protocole</h2><h4>1a — Trier</h4><h4>1a — Contrôler</h4><h4>1b — Décrire</h4></section>'
        self.assertEqual([x['code'] for x in audit_html(h)],['SOUS_ACTIVITE_REPETEE'])
    
    def test_duplicate_question_number_and_text_inside_exo(self):
        h='<main><section class="activite"><h2>Activité 2</h2><div class="exo"><fieldset id="q1"><legend>1. Que constates-tu ?</legend></fieldset><fieldset id="q2"><legend>1) Que proposes-tu ?</legend></fieldset><fieldset id="q3"><legend>3. Que constates-tu ?</legend></fieldset></div><div class="exo"><fieldset id="q4"><legend>1. Que constates-tu ?</legend></fieldset></div></section></main>'
        codes=[x['code'] for x in audit_html(h)]
        self.assertCountEqual(codes,['QUESTION_NUMERO_REPETE','QUESTION_TEXTE_REPETE'])

    def test_numeric_measure_is_not_question_number(self):
        h='<div class="exo"><fieldset id="q1"><legend>40 km/h : quel état ?</legend></fieldset><fieldset id="q2"><legend>40 °C : quelle observation ?</legend></fieldset></div>'
        self.assertEqual(audit_html(h),[])

    def test_spaced_retrieval_correction_and_template_not_duplicates(self):
        h='<main><div class="exo"><fieldset id="q1"><legend>1. Que signifie une mesure ?</legend></fieldset><details class="correction"><fieldset id="corr"><legend>1. Que signifie une mesure ?</legend></fieldset></details></div><div class="reprise"><fieldset id="q2"><legend>1. Que signifie une mesure ?</legend></fieldset></div><template><fieldset id="q1"><legend>1. Que signifie une mesure ?</legend></fieldset></template></main>'
        self.assertEqual(audit_html(h),[])

    def test_duplicate_id_even_hidden(self):
        self.assertEqual([x['code'] for x in audit_html('<main><div id="x"></div><div id="x" hidden></div></main>')],['ID_DOM_REPETE'])

    def test_mission_repeated_screen_not_intentional_phase(self):
        rows=[{'screen_index':1,'screen_key':'u1','activity':'1a','questions':[{'canonical_id':'q1','phase':'prediction'}]},
              {'screen_index':2,'screen_key':'u2','activity':'1a','questions':[{'canonical_id':'q1','phase':'essai'}]},
              {'screen_index':3,'screen_key':'u3','activity':'1a','questions':[{'canonical_id':'q1','phase':'prediction'}]},
              {'screen_index':4,'screen_key':'u3','activity':'1a','questions':[]},
              {'screen_index':5,'screen_key':'u5','activity':'1b','questions':[{'canonical_id':'q2','phase':'restitution'}]}]
        self.assertCountEqual([x['code'] for x in audit_mission(rows)],['MISSION_QUESTION_REPETEE','MISSION_ECRAN_REPETE'])

    def test_mission_mirror_only_not_duplicate_activity_or_question(self):
        rows=[{'screen_index':1,'screen_key':'rang-A','activity':'1a','toolbar_title':'Activité 1a — Étudier · 1 sur 5','body_headings':[{'text':'Activité 1a — Étudier','visible':True,'role':'heading'}],'questions':[{'canonical_id':'rangA','phase':'restitution'}]},
              {'screen_index':2,'screen_key':'rang-B','activity':'1a','toolbar_title':'Activité 1a — Étudier · 2 sur 5','body_headings':[{'text':'Activité 1a — Étudier','visible':False,'role':'heading'},{'text':'Rang B','visible':True,'role':'heading'}],'questions':[{'canonical_id':'rangB','phase':'restitution'}]}]
        self.assertEqual([x['code'] for x in audit_mission(rows)],['MISSION_TITRE_MIROIR'])

    def test_missing_phase_is_candidate_not_proof(self):
        rows=[{'screen_index':1,'screen_key':'a','questions':[{'canonical_id':'q1'}]},
              {'screen_index':2,'screen_key':'b','questions':[{'canonical_id':'q1'}]}]
        f=audit_mission(rows)
        self.assertEqual(f[0]['niveau'],'A_VERIFIER')

    def test_numeros_a_deux_rangs(self):
        h='<section class="seance-panel" id="s1"><h2>Activité 1.1 — lire</h2><h2>Activité 1.2 — noter</h2><h2>Activité 1.2 — essayer</h2></section>'
        a=audit_html(h)
        self.assertEqual([(x['code'],x['token']) for x in a],[('ACTIVITE_NUMERO_REPETE','1.2')])

    def test_question_a_deux_rangs(self):
        h='<div class="exo"><fieldset id="q1"><legend>1.1 Étanchéité</legend></fieldset><fieldset id="q2"><legend>1.2 Réglage</legend></fieldset></div>'
        self.assertEqual(audit_html(h),[])

if __name__=='__main__':unittest.main()
