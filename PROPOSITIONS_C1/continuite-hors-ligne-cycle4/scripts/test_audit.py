import pathlib,tempfile,unittest
from audit_dependances import inspect
class AuditTest(unittest.TestCase):
 def test_red_green_and_fail_closed(self):
  with tempfile.TemporaryDirectory() as d:
   r=pathlib.Path(d);folder='theme-2/5e/';page=folder+'sequence_test.html';(r/page).parent.mkdir(parents=True)
   (r/page).write_text('<a href="depart.PKT?x=3#t">Projet</a><a href="exercice.sb3">Scratch</a><a href="missing.csv">Manquant</a><a href="../synthese.html#x">Synthèse</a><img src="visuel.png"><a href="https://ext.invalid/f.pkt">Externe</a><a href="depart.PKT">Doublon</a><iframe src="labo.html"></iframe>')
   tree={page:1,folder+'depart.PKT':1,folder+'exercice.sb3':1,folder+'visuel.png':1,'theme-2/synthese.html':1,folder+'labo.html':1}
   old=r'var EXTENSIONS = /\.(?:png|pdf)$/i;';new=r'var EXTENSIONS = /\.(?:png|pdf|pkt)$/i;'
   red=inspect(r,tree,{},old);green=inspect(r,tree,{},new)
   a={x.get('target',x['ref']):x['status'] for x in red['pages'][0]['references']}
   b={x.get('target',x['ref']):x['status'] for x in green['pages'][0]['references']}
   self.assertEqual(a[folder+'depart.PKT'],'NOT_DISCOVERED')
   self.assertEqual(b[folder+'depart.PKT'],'DISCOVERABLE_NOT_TESTED')
   self.assertEqual(b[folder+'exercice.sb3'],'NOT_DISCOVERED')
   self.assertEqual(b[folder+'missing.csv'],'MISSING')
   self.assertEqual(b['theme-2/synthese.html'],'PAGE_CROSS_FOLDER_REVIEW')
   self.assertEqual(b[folder+'visuel.png'],'DISCOVERABLE_NOT_TESTED')
   self.assertEqual(b['https://ext.invalid/f.pkt'],'REVIEW_EXTERNAL')
   self.assertEqual(b[folder+'labo.html'],'PAGE_SAME_FOLDER_REVIEW')
   self.assertEqual(len(b),7)
   c=inspect(r,tree,{folder:[folder+'exercice.sb3']},new)
   self.assertEqual(next(x for x in c['pages'][0]['references'] if x.get('target')==folder+'exercice.sb3')['status'],'DISCOVERABLE_NOT_TESTED')
   with self.assertRaises(ValueError):inspect(r,tree,{},'no allowlist')
if __name__=='__main__':unittest.main()
