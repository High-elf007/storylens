import io,json,unittest
from unittest.mock import patch
import evaluator

class ReferenceCardsTest(unittest.TestCase):
 def test_card_ids_and_criterion_coverage(self):
  cards=evaluator.REFERENCES
  self.assertEqual(len(cards),25)
  self.assertEqual(len(set(c['id'] for c in cards)),25)
  self.assertEqual({tag for card in cards for tag in card['tags']},set(evaluator.PARAMETERS))
  self.assertEqual(len({card['work'] for card in cards}),5)
 def test_reference_id_must_exist_and_match_criterion(self):
  rows=[]
  for i,key in enumerate(evaluator.PARAMETERS):
   card=next(c for c in evaluator.REFERENCES if key in c['tags'])
   rows.append({'id':key,'score':7,'observation':'Example', 'evidence':'a clear example','suggestion':'Try this','intended_effect':'Clarify','reference_id':card['id'],'comparison':'A difference.'})
  rows[1]['reference_id']='fake-id'
  rows[2]['reference_id']=next(c['id'] for c in evaluator.REFERENCES if rows[2]['id'] not in c['tags'])
  body={'choices':[{'message':{'content':json.dumps({'summary':'Review','criteria':rows,'limitations':'Limited.'})}}]}
  with patch.dict('os.environ',{'MADEYE_BASE_URL':'https://api.example.test','MADEYE_API_KEY':'test','MADEYE_KEY':'account','MADEYE_EMAIL':'example@example.com'}),patch('urllib.request.urlopen') as opener:
   opener.return_value.__enter__.return_value=io.BytesIO(json.dumps(body).encode())
   report=evaluator.call_ai('Here is a clear example from the story.','')
  self.assertTrue(report['criteria'][0]['reference_observation'])
  self.assertEqual(report['criteria'][1]['reference_id'],'')
  self.assertEqual(report['criteria'][2]['reference_id'],'')
  self.assertIn('25',report['limitations'])
