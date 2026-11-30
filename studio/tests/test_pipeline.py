import unittest
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pipeline import load_episode, stamp

class StudioTests(unittest.TestCase):
    def test_all_episodes(self):
        from pipeline import EPISODES
        for f in EPISODES.glob("*.json"):
            episode=load_episode(f.stem)
            self.assertTrue(episode["beats"])
            for beat in episode["beats"]:
                if beat["visual"]!="tournament":
                    self.assertTrue(beat["latex"])
    def test_timestamps(self):
        self.assertEqual(stamp(0),"00:00:00,000")
        self.assertEqual(stamp(61.123),"00:01:01,123")
    def test_invalid_path(self):
        with self.assertRaises(ValueError):load_episode("../README")
    def test_tournament_identity(self):
        from itertools import combinations,product
        for n in range(1,6):
            edges=list(combinations(range(n),2))
            for orientation in product((0,1),repeat=len(edges)):
                wins=[0]*n;losses=[0]*n
                for (a,b),flip in zip(edges,orientation):
                    if flip:a,b=b,a
                    wins[a]+=1;losses[b]+=1
                self.assertEqual(sum(x*x for x in wins),sum(x*x for x in losses))
if __name__=="__main__":unittest.main()
