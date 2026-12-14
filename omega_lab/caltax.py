"""Educational exact upper-triangular 2x2 algebra and Hadamard matrices."""
def triangular_product(a,b):
    x,y,z=a; u,v,w=b
    return x*u,x*v+y*w,z*w

def hadamard(n):
    if n<1 or n&(n-1):
        raise ValueError('power of two required')
    return [[(-1)**((i&j).bit_count()%2) for j in range(n)] for i in range(n)]
