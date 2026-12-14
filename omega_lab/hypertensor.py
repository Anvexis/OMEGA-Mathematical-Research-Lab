"""Small exact tensor examples, no large-scale search or indexing."""
def delta_tensor(n):
    return [[[[int(i==j and k==l) for l in range(n)] for k in range(n)] for j in range(n)] for i in range(n)]

def flatten_pair(T,cross=False):
    n=len(T)
    if cross:
        return [[T[i][j][k][l] for j in range(n) for l in range(n)] for i in range(n) for k in range(n)]
    return [[T[i][j][k][l] for k in range(n) for l in range(n)] for i in range(n) for j in range(n)]

def rank_gf2(rows):
    a=[sum((x%2)<<i for i,x in enumerate(row)) for row in rows]
    pivots={}
    for v in a:
        while v:
            b=v.bit_length()-1
            if b not in pivots:
                pivots[b]=v; break
            v^=pivots[b]
    return len(pivots)
