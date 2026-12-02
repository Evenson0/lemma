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
    def test_numeric_unique_scene_ids(self):
        from pipeline import EPISODES
        for path in EPISODES.glob("*.json"):
            episode=load_episode(path.stem)
            for sequence in ("beats","instagram_beats"):
                ids=[b["id"] for b in episode.get(sequence,episode["beats"])]
                self.assertTrue(all(i.isdigit() for i in ids), (path.stem,sequence,ids))
                self.assertEqual(len(ids),len(set(ids)), (path.stem,sequence,ids))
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
                self.assertEqual(sum(x*(x-1)//2 for x in wins),sum(x*(x-1)//2 for x in losses))
    def test_four_player_example(self):
        wins=[3,1,1,1];losses=[0,2,2,2]
        self.assertEqual(sum(x*x for x in wins),12)
        self.assertEqual(sum(x*x for x in losses),12)
        self.assertEqual(sum(x**3 for x in wins),30)
        self.assertEqual(sum(x**3 for x in losses),24)
    def test_fair_walk_moments(self):
        from itertools import product
        from fractions import Fraction
        for n in range(1,9):
            sums=[sum(x) for x in product((-1,1),repeat=n)]
            self.assertEqual(Fraction(sum(s*s for s in sums),len(sums)),n)
            self.assertEqual(Fraction(sum(s**4 for s in sums),len(sums)),3*n*n-2*n)
    def test_randomness_manifest(self):
        ep=load_episode("004-beauty-of-randomness")
        self.assertEqual(ep["renderer"],"randomness")
        self.assertTrue(all(b["design"] for b in ep["instagram_beats"]))
    def test_euclid_composite(self):
        self.assertEqual(2*3*5*7*11*13+1,59*509)
        for p in (2,3,5,7,11,13):self.assertEqual(30031%p,1)
    def test_monty_strategy(self):
        for n in (3,100):
            wins=[car!=0 for car in range(n)]
            self.assertEqual(sum(wins),n-1)
    def test_euclid_extension(self):
        from itertools import combinations
        import math
        primes=(2,3,5,7,11,13,17)
        for k in range(1,len(primes)+1):
            for ps in combinations(primes,k):
                m=math.prod(ps);n=m+1
                self.assertEqual(math.gcd(m,n),1)
                self.assertTrue(all(n%p==1 for p in ps))
                q=next((d for d in range(2,math.isqrt(n)+1) if n%d==0),n)
                self.assertNotIn(q,ps)
    def test_default_silent_reels(self):
        from pipeline import EPISODES
        for f in EPISODES.glob("*.json"):
            ep=load_episode(f.stem)
            self.assertIn(ep.get("instagram_audio","silent"),("silent","music","voice_and_music"))
    def test_visual_proof_short_sequences(self):
        for slug,required in [
            ("001-round-robin",{"graph","local","factor","matrix","end"}),
            ("002-infinitely-many-primes",{"regroup","rulers","general","extend","infinity"}),
            ("003-monty-hall",{"doors","cases","tree","result"}),
            ("004-beauty-of-randomness",{"walk","relative","lln","normal","end"})]:
            ep=load_episode(slug)
            self.assertTrue(required <= {b["design"] for b in ep["instagram_beats"]})
    def test_matrix_degree_counts(self):
        edges={(0,1),(0,2),(0,3),(1,2),(2,3),(3,1)}
        matrix=[[int((i,j) in edges) for j in range(4)] for i in range(4)]
        self.assertEqual([sum(row) for row in matrix],[3,1,1,1])
        self.assertEqual([sum(col) for col in zip(*matrix)],[0,2,2,2])
    def test_positivity_full_statement_first(self):
        ep=load_episode("005-polynomial-positivity")
        for sequence in ("beats","instagram_beats"):
            first=ep[sequence][0]
            self.assertEqual(first["design"],"statement")
            self.assertEqual(first["statement"],ep["proof"]["statement"])
            self.assertGreaterEqual(first["silent_seconds"],12)
            self.assertIn("polynomial with real coefficients",first["statement"]["en"])
            self.assertEqual(first["statement"]["en"].count("for all real numbers x"),2)
            self.assertIn("f(x)+f′(x)>0",first["statement"]["en"])
            self.assertIn("Prove that f(x)>0",first["statement"]["en"])
    def test_positivity_example(self):
        from fractions import Fraction
        for c in (-1,0,1,2,3):
            for x in (Fraction(-2),Fraction(-1),Fraction(0),Fraction(3,2)):
                self.assertEqual(x*x+c+2*x,(x+1)**2+c-1)
        ep=load_episode("005-polynomial-positivity")
        self.assertEqual(ep["instagram_audio"],"silent")
        self.assertTrue({"ends","touch","valley","rolle","contradiction","minimum"} <= {b["design"] for b in ep["instagram_beats"]})
if __name__=="__main__":unittest.main()
