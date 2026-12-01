"""Check the two parity-check matrices of the all-Type-C construction, without constructing the large codes."""
def remainder(a,b):
    while a.bit_length()>=b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a

def irreducible(deg):
    for f in range((1<<deg)|1, (1<<(deg+1)), 2):
        if not any(remainder(f,g)==0 for g in range(2,1<<((deg//2)+1))):
            return f
    raise AssertionError('no irreducible polynomial')

def multiply(x,y,poly):
    z=0
    while y:
        if y&1:z^=x
        x<<=1
        if x.bit_length()==poly.bit_length(): x^=poly
        y>>=1
    return z

def power(x,k,poly):
    z=1
    while k:
        if k&1:z=multiply(z,x,poly)
        x=multiply(x,x,poly)
        k>>=1
    return z

def rank(values):
    pivots={}
    for x in values:
        while x:
            p=x.bit_length()-1
            if p not in pivots:
                pivots[p]=x
                break
            x^=pivots[p]
    return len(pivots)

for m in range(4,13):
    q=1<<(m-1)
    poly=irreducible(m-1)
    inverse=[power(u,q-2,poly) for u in range(q)]
    phi=[2*inverse[u]+(t^(u==1)) for u in range(q) for t in (0,1)]
    assert sorted(phi)==list(range(2*q))
    assert all(phi[v^1]==phi[v]^1 for v in range(2*q))
    r=rank((v << m) ^ phi[v] for v in range(1,2*q))
    assert r==2*m
    print('m',m,'extension length',2*q+1,'polynomial',poly,'check rank',r)
