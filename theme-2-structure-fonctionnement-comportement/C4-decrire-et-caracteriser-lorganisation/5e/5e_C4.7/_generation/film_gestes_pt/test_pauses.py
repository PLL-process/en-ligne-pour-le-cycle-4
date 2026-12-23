import array,unittest
from nouvelle_narration import joindre_phrases
class Pauses(unittest.TestCase):
 def test_completer(self):
  a=array.array('h',[1000]*400+[0]*200).tobytes()
  b=array.array('h',[0]*100+[1000]*400).tobytes()
  self.assertEqual(joindre_phrases([a,b],1000), a+bytes(2*700)+b)
 def test_preserver_pause_longue(self):
  a=array.array('h',[1000]*100+[0]*900).tobytes()
  b=array.array('h',[0]*300+[1000]*100).tobytes()
  self.assertEqual(joindre_phrases([a,b],1000),a+b)
 def test_une_phrase(self):
  a=array.array('h',[1000]*50+[0]*100).tobytes()
  self.assertEqual(joindre_phrases([a],1000),a)
if __name__=='__main__':unittest.main()
