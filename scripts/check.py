"""Exact checks for selected identities for SL2 log CY mirrors. Python >=3.9."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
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

def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in rows[1:]])
               for j,x in enumerate(rows[0]) if x)

def model_check():
    # Row lattices in Z^6. Subscripts of e run from 0 to 5.
    def root(i,j,sign=-1):
        return [int(k==i)+sign*int(k==j) for k in range(6)]
    spheres=[root(0,1,1)]+[root(0,i) for i in range(1,6)]
    d5=[root(i,i+1) for i in range(1,5)]+[root(4,5,1)]
    j=root(0,0,1)
    assert abs(determinant(spheres))==2
    assert abs(determinant(d5+[j]))==4
    assert abs(determinant(d5+[root(0,5,1)]))==2
    cartan=[[sum(a*b for a,b in zip(x,y)) for x in d5] for y in d5]
    assert determinant(cartan)==4
    for i in range(6):
        assert j[i]+d5[4][i]-d5[3][i]==2*root(0,5,1)[i]
        assert j[i]-d5[4][i]+d5[3][i]==2*root(0,5)[i]
    # Convolution in t. Each checked coefficient is a polynomial in a
    # of degree at most four, so five different evaluation points suffice.
    def multiply(x,y):
        r=[0]*(len(x)+len(y)-1)
        for i,v in enumerate(x):
            for k,u in enumerate(y):
                r[i+k]+=v*u
        return r
    for a in range(-4,4):
        f=[-3,-3*a,-3]
        g=[2,3+F(3,4)*a*a,3*a,2]
        delta=[4*u+27*v for u,v in zip(multiply(multiply(f,f),f),multiply(g,g))]
        assert delta[4:]==[0,0,0] and delta[3]==F(27,2)*(a-2)**2*(a+4)
        if a==-4:
            assert delta==[0,2916,-729,0,0,0,0]
        if a==2:
            assert not any(delta)
    # Binomial coordinate changes, and both charts at each of three centers.
    vals=range(-2,4)
    for p,q,x in product(vals,repeat=3):
        t=p*q*q
        z=t-2
        old=3*x+p*z
        assert old**3-3*p*p*(z*z-3)*old+p**3*(2*z**3-9*z)==27*(x*(x-p)**2+(p*q*x)**2)
    def eq0(u,v,y,q):
        return y*y-v*u*u-v*v*(v-u)**2*q*q
    def eq1(v,U,Y,q):
        return Y*Y-v*U*U-v*v*(1-U)**2*q*q
    def eq2(v,w,h,q):
        return h*h-v*w*w-(1-v*w)**2*q*q
    for x,a,b,q in product(vals,repeat=4):
        assert eq0(x,x*a,x*b,q)==x*x*(b*b-x*a-x*x*a*a*(a-1)**2*q*q)
        assert eq0(x*a,x,x*b,q)==x*x*eq1(x,a,b,q)
        assert eq1(x*a,x,x*b,q)==x*x*(b*b-x*a-a*a*(1-x)**2*q*q)
        assert eq1(x,x*a,x*b,q)==x*x*eq2(x,a,b,q)
        assert eq2(x,a,a*b,a*q)==a*a*(b*b-x-(1-x*a)**2*q*q)
        assert eq2(x,q*a,q*b,q)==q*q*(b*b-x*a*a-(1-x*q*a)**2)

def three_spheres_check():
    # Angles and phase lifts in units of pi, with the middle arc shifted by one.
    phi,theta=F(5,8),F(3,4)
    for end in [1,-1]:
        phases = [0, end*(1-3*phi/2), end*(3*theta/2-1)]
        planes = [0, -end*phi/2, end*theta/2]
        def degree(i,j):
            return 3+phases[j]-phases[i]-3*((planes[j]-planes[i])%1)
        order = (0,1,2) if end == 1 else (0,2,1)
        for i,j,k in zip(order,order[1:]+order[:1],order[2:]+order[:2]):
            assert degree(i,j)==degree(j,k)==1 and degree(i,k)==2
    # Winding weights and the three distal charts.
    axes = (1,-2,1)
    assert sum(axes)==0
    assert [axes[i]+axes[j] for i,j in combinations(range(3),2)]==[-1,2,-1]
    for r,s,w in product(map(F,(-3,-2,-1,1,2,3)),repeat=3):
        v=r*s
        U=v*w
        if U==1:
            continue
        H,B=(s+r)/2,(s-r)/(2*(1-U))
        q=w*B
        assert H*H==v+(1-U)**2*B*B
        for x,y,z in permutations((r,s,w)):
            a,b,c=1/x,x*y,x*z
            assert a*b*c==U and (1/a,a*b,a*c)==(x,y,z)
        a,ell=1/w,w*H
        assert a*(ell**2-(1-U)**2*q*q)==U
        assert (ell-(1-U)*q,ell+(1-U)*q)==(w*r,w*s)
    # Minors for the invariant coordinates (x_i^2, x_1 x_2 x_3).
    for x,y,z in product(range(-3,4),repeat=3):
        rows=[(2*x,0,0),(0,2*y,0),(0,0,2*z),(y*z,x*z,x*y)]
        def minor(u,v,w):
            return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3])
                       for i in range(3))
        assert [minor(*t) for t in combinations(rows,3)]==[
            8*x*y*z,4*x*x*y*y,-4*x*x*z*z,4*y*y*z*z]
    # A cyclic word using all vertices contains two sides of a triangle.
    for n in range(3,15):
        for steps in product((-1,1),repeat=n):
            vertices=[0]
            for step in steps:
                vertices.append((vertices[-1]+step)%3)
            if vertices[-1]!=0:
                continue
            turns=any(steps[j-1]==steps[j] for j in range(n))
            assert turns==(len(set(vertices))==3)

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
    model_check()
    three_spheres_check()
    fricke_check()
    print("OK: 61 polygons, 30 semigroups, 126 ordered spectra, D6 and D5, elliptic model, blowups, three spheres, vertex charts, minors, cyclic words through length 14, D4 weights")
