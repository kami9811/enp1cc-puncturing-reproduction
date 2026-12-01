"""Explicit all-Type-C ENP1CC on 17 coordinates, by a minimum trade."""
from collections import Counter
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import struct


def gf_mul(a,b):
    out=0
    while b:
        if b & 1:
            out ^= a
        b>>=1
        a<<=1
        if a & 8:
            a ^= 0b1011
    return out


def nonlinear_labels():
    inverse=[0]+[next(y for y in range(1,8) if gf_mul(x,y)==1) for x in range(1,8)]
    return [(inverse[x] << 1) | (b ^ (x==0)) for x in range(8) for b in (0,1)]


def syndrome(x,labels):
    s=0
    while x:
        bit=x&-x
        s^=labels[bit.bit_length()-1]
        x^=bit
    return s


def code():
    labels=nonlinear_labels()
    normal=list(range(16))
    witnesses=((0,2,4,6,8,10,12,14),(2,6,10,14),(8,10,12,14),(4,6,12,14))
    for target,support in zip((1,2,4,8),witnesses):
        v=sum(1<<i for i in support)
        assert len(support)%2==0 and syndrome(v,normal)==0 and syndrome(v,labels)==target
    print("labels",labels)
    r,j,t=16,0,1
    even= set()
    for x in range(1<<16):
        parity=bin(x).count("1")%2
        if not parity and syndrome(x,normal)==0:
            even.add(x)
        if parity and syndrome(x,labels)==labels[t]:
            even.add(x|(1<<r))
    assert len(even)==4096
    blocks=[(1<<r)|(1<<j)]+[(1<<k)|(1<<(k+1)) for k in range(2,16,2)]
    deletions=set()
    additions=set()
    for b in range(256):
        x=0
        for k in range(8):
            if b&(1<<k):
                x^=blocks[k]
        (deletions if bin(b).count("1")%2==0 else additions).add(x)
    assert len(deletions)==len(additions)==128
    assert deletions<=even and not additions & even
    return (even-deletions)|additions


def verify(c):
    assert len(c)==4096
    assert all(bin(x).count("1")%2==0 for x in c)
    ds=[(1<<j)|(1<<k) for j,k in combinations(range(17),2)]
    pairs=Counter()
    for x in c:
        p=[d for d in ds if (x^d) in c]
        assert len(p)==1,(x,p)
        if x<x^p[0]:
            pairs[p[0]]+=1
    print("partner supports (zero-based)",{tuple(i for i in range(17) if d>>i&1):v for d,v in sorted(pairs.items())})
    one=[1<<k for k in range(16)]
    two=[(1<<j)|(1<<k) for j,k in combinations(range(16),2)]
    for j in range(17):
        low=(1<<j)-1
        punctured={(x&low)|((x>>(j+1))<<j) for x in c}
        assert len(punctured)==4096
        covered=bytearray(1<<16)
        count=Counter()
        for x in punctured:
            covered[x]+=1
            for d in one:
                covered[x^d]+=1
            n=sum((x^d) in punctured for d in one)
            m=sum((x^d) in punctured for d in two)
            assert n+m==1
            count[n]+=1
        assert min(covered)>0 and 0<count[1]<4096
        print("coordinate",j+1,"I",count[1]//2,"II",count[0]//2,"C","coverage histogram",dict(Counter(covered)))
    data=b"".join(struct.pack("<I",x) for x in sorted(c))
    print("SHA256 sorted 32-bit little-endian words",sha256(data).hexdigest())


if __name__=="__main__":
    verify(code())
