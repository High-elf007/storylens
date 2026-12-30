import json,threading,unittest
from http.server import ThreadingHTTPServer
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from unittest.mock import patch
import evaluator

def valid():
 return {'summary':'Review','limitations':'Limited excerpt.','criteria':[{'id':p,'score':8,'observation':'An observation.','evidence':'a clear example','suggestion':'Try a different structure.','intended_effect':'Clarify the goal.'} for p in evaluator.PARAMETERS]}

class EvaluatorTests(unittest.TestCase):
 def test_verified_evidence_and_withheld_hallucination(self):
  obj=valid();obj['criteria'][0]['evidence']='invented quotation'
  result=evaluator.validate_report(obj,'Here is a clear example from the story.')
  self.assertIsNone(result['criteria'][0]['score']);self.assertFalse(result['criteria'][0]['evidence_verified']);self.assertEqual(result['criteria'][1]['score'],8)
 def test_rejects_invalid_or_duplicate_criteria(self):
  obj=valid();obj['criteria'][1]['id']=obj['criteria'][0]['id']
  with self.assertRaises(ValueError):evaluator.validate_report(obj,'a clear example')
 def test_ai_adapter_parses_and_verifies_mock_response(self):
  import io
  body={'choices':[{'message':{'content':json.dumps(valid())}}]}
  with patch.dict('os.environ',{'MADEYE_BASE_URL':'https://api.example.test','MADEYE_API_KEY':'test-only','MADEYE_KEY':'account','MADEYE_EMAIL':'test@example.org'}), patch('urllib.request.urlopen') as opener:
   opener.return_value.__enter__.return_value=io.BytesIO(json.dumps(body).encode())
   result=evaluator.call_ai('Here is a clear example from the story.','')
   self.assertEqual(len(result['criteria']),10)
   self.assertTrue(result['criteria'][0]['evidence_verified'])
   request=opener.call_args.args[0]; payload=json.loads(request.data)
   self.assertEqual(request.full_url,'https://api.example.test/v1/chat/completions')
   self.assertEqual(payload['metadata']['madeye_key'],'account')
   self.assertEqual(payload['model'],'gemini-3.8-flash')
   self.assertEqual(request.get_header('X-madeye-key'),'account')
 def test_missing_key_returns_clear_error(self):
  with patch.dict('os.environ',{'MADEYE_BASE_URL':'https://api.example.test','MADEYE_API_KEY':''}):
   with self.assertRaisesRegex(ValueError,'MADEYE_API_KEY'):evaluator.call_ai('text','')
 def test_demo_returns_no_scores(self):
  self.assertTrue(all(x['score'] is None for x in evaluator.demo(evaluator.SAMPLE)['criteria']))
 def test_demo_http(self):
  server=ThreadingHTTPServer(('127.0.0.1',0),evaluator.Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
  try:
   req=Request(f'http://127.0.0.1:{server.server_port}/api/evaluate',data=json.dumps({'text':evaluator.SAMPLE,'mode':'demo'}).encode(),headers={'Content-Type':'application/json'})
   with urlopen(req) as r:self.assertEqual(len(json.load(r)['criteria']),10)
  finally:server.shutdown();server.server_close()
