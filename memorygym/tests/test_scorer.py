import json, tempfile, unittest
from pathlib import Path
from memory_gym.scorer import score_submission, normalize
ROOT=Path(__file__).resolve().parents[1]
class ScorerTests(unittest.TestCase):
 def test_normalization(self):
  self.assertEqual(normalize('  Ａlice　 42。 '),'alice 42')
 def test_perfect_and_poor_samples_separate(self):
  good=score_submission(ROOT/'benchmark/samples/good',ROOT/'benchmark/cases.json',ROOT/'benchmark/private/answer_key.json')
  poor=score_submission(ROOT/'benchmark/samples/poor',ROOT/'benchmark/cases.json',ROOT/'benchmark/private/answer_key.json')
  self.assertEqual(good['score_pct'],100.0)
  self.assertLess(poor['score_pct'],30.0)
  self.assertGreater(good['score_pct']-poor['score_pct'],70)
 def test_five_categories_and_twenty_each(self):
  r=score_submission(ROOT/'benchmark/samples/good',ROOT/'benchmark/cases.json',ROOT/'benchmark/private/answer_key.json')
  self.assertEqual(len(r['categories']),5)
  self.assertTrue(all(x['total']==20 for x in r['categories'].values()))
 def test_missing_is_zero_and_reported(self):
  with tempfile.TemporaryDirectory() as td:
   Path(td,'answers.json').write_text('[]')
   r=score_submission(Path(td),ROOT/'benchmark/cases.json',ROOT/'benchmark/private/answer_key.json')
   self.assertEqual(r['score_pct'],0)
   self.assertEqual(len(r['missing']),100)
if __name__=='__main__':unittest.main()
