import unittest
import numpy as np
from train_experiment import extract_features,WORKS,PARAMETERS

class ExperimentTests(unittest.TestCase):
 def test_feature_vector_is_finite(self):
  self.assertTrue(np.isfinite(extract_features('A character makes a choice. What happens next? '*20)).all())
 def test_short_input_rejected(self):
  with self.assertRaises(ValueError):extract_features('short')
 def test_label_shape(self):
  self.assertEqual(len(WORKS),5)
  self.assertTrue(all(len(w['scores'])==len(PARAMETERS)==10 for w in WORKS))
