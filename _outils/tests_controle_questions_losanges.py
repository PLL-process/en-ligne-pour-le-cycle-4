import unittest
from controle_questions_losanges import audit, question

class TestLosanges(unittest.TestCase):
    def test_decision_toute_proposition_et_pas_rectangle(self):
        src='''<div data-sac='{"cases":{"a":"qa","b":"qb"}}'><svg><polygon id="a" points="100,10 160,50 100,90 40,50"/><rect id="b" x="0" y="0" width="100" height="30"/></svg>
        <input type="radio" name="qa" id="r1" value="stable"><label for="r1">H &lt; 35 % ?</label>
        <input type="radio" name="qa" id="r2" value="faux" data-texte="H ≥ 35 %"><label for="r2">autre ?</label>
        <input type="radio" name="qb" id="r3" value="on"><label for="r3">Allumer</label></div>'''
        self.assertEqual(audit('x.html',src),[('a:r1','H < 35 % ?'),('a:r2','H ≥ 35 %')])
        self.assertTrue(question('H < 35 % ?'));self.assertFalse(question('H ≥ 35 %'))
    def test_graph_et_toulouse(self):
        src='''<script type="application/json">{"code":"x","noeuds":{"d":{"forme":"diamond","choix":["a","b"]}},"etiquettes":{"a":["Présence ?"],"b":["Hall vide"]}}</script>'''
        self.assertEqual(audit('x.html',src),[('x:d:a','Présence ?'),('x:d:b','Hall vide')])
        self.assertEqual(audit('atelier_toulouse_algorigrammes.html',"T('a','Présence ?', 1, 0, f); {label:'Emprunter Oui',kind:'test'}"),[('test:1','Présence ?'),('test:2','Emprunter Oui')])
    def test_decision_native(self):
        src='q: {forme: "decision", cx: 95, texte: ["H < 35", "?"]}'
        self.assertEqual(audit('sequence_4e_C9_jardin-programme.html',src),[('decision-native:1','H < 35 ?')])
if __name__=='__main__': unittest.main()
