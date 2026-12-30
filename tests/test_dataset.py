import unittest
from dataset.validate import validate
from evaluator import PARAMETERS

class DatasetTests(unittest.TestCase):
 def row(self,author='a',split='train'):
  return {'excerpt_id':'e','story_id':'s','author_id':author,'reviewer_id':'r','split':split,'excerpt':'text','rights_record':'private record','ratings':dict.fromkeys(PARAMETERS,None)}
 def test_detects_author_leak_and_bool_score(self):
  a=self.row();b=self.row(split='test');b['excerpt_id']='e2';b['story_id']='s2';b['ratings']['tension']=True
  errors,_=validate([a,b]);self.assertTrue(any('author_id' in e for e in errors));self.assertTrue(any('tension' in e for e in errors))
 def test_valid_record(self):
  self.assertEqual(validate([self.row()])[0],[])
