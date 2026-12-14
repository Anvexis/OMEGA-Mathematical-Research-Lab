import unittest
from fractions import Fraction as F
from itertools import combinations, product
from omega_lab.spectral import *
from omega_lab.polynomial import *
from omega_lab.caltax import *
from omega_lab.omega_logic import *
from omega_lab.hypertensor import *

class MathTests(unittest.TestCase):
    def test_spectral_family(self):
        for m in (2,9,50,289,1682,9801):
            P,Q=moment_matched_family(m)
            self.assertEqual(sum(P),sum(Q)); self.assertEqual(sum(P),1)
            self.assertEqual(max(P),max(Q)); self.assertEqual(max(P),F(1,2))
            self.assertEqual(collision(P),collision(Q)); self.assertEqual(collision(Q),F(3,8))
            self.assertEqual(retained_rank(P),3)
            self.assertGreaterEqual(retained_rank(Q),2+F(9,10)*m)
    def test_dimension_bound(self):
        for n in range(2,6):
            for a in product(range(4), repeat=n):
                if not sum(a): continue
                p=[F(x,sum(a)) for x in a]
                for k in range(1,n): self.assertTrue(topk_bound_squared(p,k))
    def test_quadratic_exact(self):
        for p in (3,5,7,11):
            for s in range(1,p+1):
                for A in combinations(range(p),s):
                    a=[len(image(A,t,p)) for t in range(p)]
                    mu=F(sum(a),p)
                    self.assertEqual(mu,drift(s,p))
                    self.assertEqual(F(sum(x*x for x in a),p)-mu*mu,variance(A,p))
                    self.assertEqual(exhaustive_two_step(A,p),two_step_mean(A,p))
    def test_caltax(self):
        for a,b,c in product(product(range(-1,2),repeat=3),repeat=3):
            self.assertEqual(triangular_product(triangular_product(a,b),c),triangular_product(a,triangular_product(b,c)))
        for n in (1,2,4,8,16):
            h=hadamard(n)
            self.assertTrue(all(sum(x*y for x,y in zip(h[i],h[j]))==n*(i==j) for i in range(n) for j in range(n)))
    def test_omega(self):
        for n in range(2,9):
            r=parity_relation(n)
            self.assertEqual(len(r),2**(n-1))
            for k in range(n):
                for indices in combinations(range(n),k): self.assertEqual(len(project(r,indices)),2**k)
    def test_tensor(self):
        for n in (2,3,4,8):
            T=delta_tensor(n)
            self.assertEqual(rank_gf2(flatten_pair(T)),1)
            self.assertEqual(rank_gf2(flatten_pair(T,True)),n*n)

if __name__=='__main__': unittest.main()
