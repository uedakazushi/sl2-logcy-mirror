from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, prod

def polygon_check(vertices):
    normals = []
    area2 = 0
    for (x,y),(u,v) in zip(vertices, vertices[1:]+vertices[:1]):
        length = gcd(u-x, v-y)
        normals.append(((y-v)//length, (u-x)//length, length))
        area2 += x*v-y*u
    assert area2 > 0
    assert all(sum(n[j]*n[2] for n in normals)==0 for j in [0,1])
    # Denominator 101. Cross each wall away from the other walls.
    def signature(a,b):
        return sum(k*(2*((a*i+b*j)%1)-1) for i,j,k in normals)
    for x,y,_ in normals:
        a,b = F(y,101), F(-x,101)
        on_wall = [(i,j,k) for i,j,k in normals if (a*i+b*j)%1==0]
        assert all((i,j) in [(x,y),(-x,-y)] for i,j,k in on_wall)
        h = F(1,10**8)
        plus,minus=signature(a+h*x,b+h*y),signature(a-h*x,b-h*y)
        assert abs(plus)<=area2 and abs(minus)<=area2
        total = sum(k for i,j,k in on_wall)
        assert (total-(plus-minus)/2)/2 == sum(k for i,j,k in normals if (i,j)==(x,y))

def toric_check(a):
    # Cone over Q_{a,1}, dual semigroup decomposition and relation.
    b,c,z,w=(1,0,0),(-1,1-a,a),(0,-1,1),(0,1,0)
    assert all(b[i]+c[i] == a*z[i]+w[i] for i in range(3))
    for m,n,t in product(range(-4,5),range(-6,7),range(11)):
        if min(t,t+a*m,t+n,t+n+m) < 0:
            continue
        k,l=t-max(0,-a*m),n+t-max(0,-m)
        assert min(k,l)>=0
        assert tuple(max(0,m)*b[j]+max(0,-m)*c[j]+k*z[j]+l*w[j] for j in range(3))==(m,n,t)
    for h in range(4*a+1):
        exps = [(i,max(0,h-i*a)) for i in range((h+a-1)//a+1)]
        assert all(i<j and k>l for (i,k),(j,l) in combinations(exps,2))
        assert (len(exps)<=2)==(h<=a)

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    for a in range(1,31):
        polygon_check([(0,0),(a,0),(0,1)])
        polygon_check([(0,0),(a,0),(1,1),(0,1)])
        toric_check(a)
    polygon_check([(0,0),(2,0),(0,2)])
    print("OK: scripts/check.py")
