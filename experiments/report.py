"""Print the exact witnesses documented in the research notes."""
from fractions import Fraction as F
from omega_lab.spectral import moment_matched_family, collision, retained_rank
from omega_lab.polynomial import variance, two_step_mean, exhaustive_two_step

if __name__ == '__main__':
    print('OMEGA exact spectra; relative Frobenius error 1%')
    print('m n b tail_mass stable_rank participation_rank R(P) R(Q)')
    for m in (2,9,50,289,1682,9801):
        p,q=moment_matched_family(m)
        assert max(p)==max(q) and collision(p)==collision(q)
        print(m,len(p),q[1],F(1,2)-q[1],1/max(q),1/collision(q),retained_rank(p),retained_rank(q))
    print('ACT exact two-step witness; p=43')
    for a in ((0,1,2,3),(0,1,3,7)):
        expected=two_step_mean(a,43); actual=exhaustive_two_step(a,43)
        assert expected==actual
        print(a,'variance',variance(a,43),'expected',expected,'exhaustive',actual)
