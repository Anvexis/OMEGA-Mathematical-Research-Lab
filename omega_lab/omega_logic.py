"""Educational finite relations: preserve shared variables explicitly."""
from itertools import product

def parity_relation(n):
    if n<1:
        raise ValueError('positive n required')
    return {x for x in product((0,1),repeat=n) if sum(x)%2==0}

def project(relation, indices):
    return {tuple(x[i] for i in indices) for x in relation}
