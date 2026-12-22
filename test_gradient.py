import json
from pathlib import Path
import unittest

import gradient as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_endpoints(self):
        self.assertEqual(model.distance([3,4],[0,0],[0,0]),5)
        self.assertEqual(model.distance([3,4],[0,0],[3,0]),4)

    def test_boundaries(self):
        self.sample["cells"]=[[1500000,2000000+y,1,2001] for y in [1000,5000,10000,10001]]
        self.assertEqual([r["loss_ha"] for r in model.analyze(self.sample)], [.09]*3)

    def test_empty(self):
        self.sample["cells"]=[]
        self.assertIsNone(model.analyze(self.sample)[0]["loss_fraction"])


if __name__ == "__main__":
    unittest.main()
