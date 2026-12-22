"""Exact checks for selected identities in Sections 3, 5, 6 and 8. Python >=3.9."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod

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

def elliptic_check():
    # Lagrange interpolation, two changes of coordinates, rational identities only.
    for alpha in combinations(range(1,10),4):
        d=[prod(x-y for y in alpha if x!=y) for x in alpha]
        assert prod(d)==prod((x-y)**2 for x,y in combinations(alpha,2))
        for j in range(3):
            assert sum(F(x**j,v) for x,v in zip(alpha,d))==0
        for s in (F(1,13),F(-2,7)):
            tau=F(5,9)
            t=tau/(1+s*tau)
            beta=[x/(1-s*x) for x in alpha]
            assert prod(t+y for y in beta)*(1+s*tau)**4*prod(1-s*x for x in alpha)==prod(tau+x for x in alpha)
            assert prod((tau-s)+(x+s) for x in alpha)==prod(tau+x for x in alpha)
    for signs in product((-1,1),repeat=5):
        if prod(signs)==1:
            assert sum(signs)=={0:5,2:1,4:-3}[signs.count(-1)]

def fricke_check():
    terms={(i,j,k) for i,j,k in product(range(7),repeat=3) if i+j+k<=6 and j-2*i-k==-4}
    top={v for v in terms if sum(v)==6}
    # Only h^2 s^2 e^2 may occur in weight six by the associated graded relation.
    assert (2,2,2) in top
    assert terms-top=={(3,2,0),(2,1,1),(2,0,0),(1,1,3),(1,0,2),(0,0,4)}
    assert {(i,j,k) for i,j,k in product(range(3),repeat=3) if i+j+k<3 and j-2*i-k==-2}=={(0,0,2),(1,0,0)}

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    for a in range(1,31):
        polygon_check([(0,0),(a,0),(0,1)])
        polygon_check([(0,0),(a,0),(1,1),(0,1)])
        toric_check(a)
    polygon_check([(0,0),(2,0),(0,2)])
    elliptic_check()
    fricke_check()
    print("OK: 61 polygons, 30 semigroups, 126 ordered spectra, D4 weights")
