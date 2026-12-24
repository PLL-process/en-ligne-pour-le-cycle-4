"""Banc déterministe du verrou de publication. Les cas sont fictifs, pas des audits de films."""
import copy
import unittest
from gate_check import evaluate
def good():
    return {
        "scores":{"science":35,"pedagogie":20,"recit":15,"image":15,"son_accessibilite":10,"ethique_droits":5},
        "issues":[],
        "checks":{x:{"status":"PASS","evidence":"Fichier de preuve fictif pour le test"} for x in (
            "preuves","alignement","prototype","image","audio","sous_titres","droits","accessibilite","integration","regression")},
        "review":{"independent":True,"evidence":"Rapport indépendant fictif du banc"},
        "voice":{"changed":False,"approval":False,"credits_spent":0,"credits_approved":0},
        "scope":{"reserved_touched":False,"media_approved":True}
    }
class Gates(unittest.TestCase):
 def test_good(self):self.assertTrue(evaluate(good())["publish"])
 def test_major_scientific_over_85(self):
  p=good();p["issues"]=[{"severity":"MAJEUR","domain":"science","status":"OUVERT","evidence":"Faux seuil"}];self.assertFalse(evaluate(p)["publish"])
 def test_blocker_with_full_score(self):
  p=good();p["issues"]=[{"severity":"BLOQUANT","domain":"droits","status":"OUVERT","evidence":"Licence inconnue"}];self.assertFalse(evaluate(p)["publish"])
 def test_major_corrected_without_proof(self):
  p=good();p["issues"]=[{"severity":"MAJEUR","domain":"science","status":"CORRIGE","evidence":""}];self.assertFalse(evaluate(p)["publish"])
 def test_scientific_major_cannot_be_waived(self):
  p=good();p["issues"]=[{"severity":"MAJEUR","domain":"science","status":"NON_PERTINENT","evidence":"Le reste est excellent"}];self.assertFalse(evaluate(p)["publish"])
 def test_blocker_cannot_be_waived(self):
  p=good();p["issues"]=[{"severity":"BLOQUANT","domain":"droits","status":"NON_PERTINENT","evidence":"Jolie image"}];self.assertFalse(evaluate(p)["publish"])
 def test_minor_nonblocking(self):
  p=good();p["issues"]=[{"severity":"MINEUR","domain":"image","status":"OUVERT","evidence":"Typo mineure hors sens"}];self.assertTrue(evaluate(p)["publish"])
 def test_major_non_scientific_open(self):
  p=good();p["issues"]=[{"severity":"MAJEUR","domain":"pedagogie","status":"OUVERT","evidence":"Question inaccessible"}];self.assertFalse(evaluate(p)["publish"])
 def test_science_score(self):
  p=good();p["scores"]["science"]=29;self.assertFalse(evaluate(p)["publish"])
 def test_total_score(self):
  p=good();p["scores"]["recit"]=0;p["scores"]["image"]=10;self.assertFalse(evaluate(p)["publish"])
 def test_not_executed(self):
  p=good();p["checks"]["audio"]={"status":"NON_EXECUTE","evidence":"Pas de prise"};self.assertFalse(evaluate(p)["publish"])
 def test_missing_evidence(self):
  p=good();p["checks"]["sous_titres"]["evidence"]="";self.assertFalse(evaluate(p)["publish"])
 def test_na_scope(self):
  p=good();p["checks"]["audio"]={"status":"NON_APPLICABLE","evidence":"Pas de voix dans ce film"};self.assertTrue(evaluate(p)["publish"])
 def test_no_independent_review(self):
  p=good();p["review"]["independent"]=False;self.assertFalse(evaluate(p)["publish"])
 def test_voice_change_unapproved(self):
  p=good();p["voice"]["changed"]=True;self.assertFalse(evaluate(p)["publish"])
 def test_paid_budget(self):
  p=good();p["voice"]["credits_spent"]=1;self.assertFalse(evaluate(p)["publish"])
 def test_reserved_scope(self):
  p=good();p["scope"]["reserved_touched"]=True;self.assertFalse(evaluate(p)["publish"])
 def test_out_of_range(self):
  p=good();p["scores"]["science"]=36;self.assertFalse(evaluate(p)["publish"])
 def test_missing_report(self):self.assertFalse(evaluate({})["publish"])
 def test_core_cannot_na(self):
  p=good();p["checks"]["preuves"]={"status":"NON_APPLICABLE","evidence":"Sans source"};self.assertFalse(evaluate(p)["publish"])
 def test_unknown_issue_status(self):
  p=good();p["issues"]=[{"severity":"MAJEUR","domain":"science","status":"IGNORER","evidence":"x"}];self.assertFalse(evaluate(p)["publish"])
if __name__=="__main__":unittest.main()
