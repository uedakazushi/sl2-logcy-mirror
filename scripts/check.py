"""Exact checks for selected identities for SL2 log CY mirrors. Python >=3.9."""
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

def compactification_check():
    # Exact samples on the torus and its inverse, including q = 0.
    nz = [F(j) for j in (-3,-2,-1,1,2,3)]
    saw_zero = False
    for p,u,v in product(nz+[F(1,2)],nz,nz):
        if u==1:
            continue
        q=(v+1/(p*u*(1-u)*v))/2
        saw_zero |= (q==0)
        x=p*(1-1/u)
        y=-p*x*(v-q)
        assert y*y==x*(x-p)**2+(p*q*x)**2
        assert (p/(p-x),q-y/(p*x))==(u,v)
        # Jacobian times the two residue denominators, without dividing by y.
        assert -(v-q)/v*p/u**2 * p*u*(1-u)*v == -y
        d=1/(1-u)
        A,B,C=(1-d)*(2*q-v),-(1-d)*v,p/(1-d)
        assert d*d==A*B*C and C==x
        assert (C*(1-d),(A-B)/(2*(1-d)))==(p,q)
    assert saw_zero
    # Central chart, including the three axes, and all cyclic permutations.
    for r,s,w in product(range(-2,3),repeat=3):
        A,B,C,d=s*w,r*w,r*s,r*s*w
        assert (B*C,A*C,A*B)==(r*d,s*d,w*d)
        assert A*B*C==d*d
        if r:
            T=F(1,r)
            assert (T*C*B,T*T*C*B)==(d,A)
    # The two charts over finite z of the common blow-up of the flop.
    for a,b,z in product(range(-2,3),repeat=3):
        R=a*b
        A,B,C,d=z*b,b,a*a*z*b*b,a*z*b*b
        assert (R*R*z,R*z*B,z*B)==(C,d,A)
        assert d*d==A*B*C
    # The canonical quadric charts extend across both coordinate divisors.
    for a,b,c in product(nz+[F(0)],nz+[F(0)],nz):
        delta=a*b-c
        if not delta:
            continue
        d=a*b/delta
        h=1-d
        assert h==-c/delta
        for axis,p,v,u,R,z,B in [
            ("C",b*b/delta,a,a/c,-b,-1/c,c*a/delta),
            ("A",a,a/c,b*b/delta,-b*c/delta**2,-delta**2/c,a/delta),
        ]:
            assert R*z*B==d and z and p+u+v==a+a/c+b*b/delta
            A,C=(z*B,R*R*z) if axis=="C" else (R*R*z,z*B)
            assert (A,B,C)==(h*u,-h*v,p/h) and A*B*C==d*d
            if axis=="C":
                assert (-B/h,-R,-1/z)==(a,b,c)
            else:
                assert (z*B*h,R*z,-z*h*h)==(a,b,c)
                assert (-B,-A,C)==(h*v,-h*u,p/h)  # B-first chart
            if a*b:
                lam=c/(a*b)
                assert p*lam*(1-lam)*v*u==1
            if (a,b,c)==(0,0,-1):
                assert (R,z,B)==(0,1,0)
    # Independent Laurent expansion of the sum of the two potentials.
    P={(1,0,0):1,(0,1,0):1,(-1,-1,1):1,(-1,-1,0):2,(-1,-1,-1):1}
    origin=(0,0,0)
    second=dict(P)
    del second[(1,0,0)]
    def multiply(left,right):
        acc={}
        for i,c in left.items():
            for j,e in right.items():
                h=tuple(x+y for x,y in zip(i,j))
                acc[h]=acc.get(h,0)+c*e
        return acc
    power=terms={origin:1}
    for k in range(19):
        for a in range(19-k):
            assert terms.get((-a,0,0),0)==(comb(2*a,a)**2 if k==2*a else 0)
        m=k//3
        expected=0 if k%3 else factorial(k)*factorial(2*m)//factorial(m)**5
        assert power.get(origin,0)==expected
        terms=multiply(terms,second)
        power=multiply(power,P)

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


def generators_check():
    # Morse indices, signs of all the diagonal quadratic coefficients.
    for alpha in combinations(range(1,10),4):
        counts=[0]*4
        for i,a in enumerate(alpha):
            counts[sum(k>a for k in alpha)]+=2
            for j,b in enumerate(alpha):
                if j<=i:
                    continue
                r2=2+F(3*a,b-a)
                assert a-(b-a)*r2==-2*b
                assert r2>1 and 3*(1-r2)/(1+r2)**2<0
                coeff=[v for c in alpha if c not in (a,b)
                       for v in (F(c-a,b),F(b-c,b))]
                assert 0 not in coeff
                counts[1+sum(v<0 for v in coeff)]+=4
        assert counts==[2,6,10,14]
    disks={'A+','1++','1+-','1-+','2-+','2--','3-+','3--'}
    for i,s,t in [(1,'+','+'),(1,'+','-'),(1,'-','+'),(2,'-','+'),(2,'-','-')]:
        ends={str(i)+s+k for k in '+-'}|{str(i+1)+k+t for k in '+-'}
        assert len(ends-disks)==1
        disks.update(ends)
    assert len(disks)==13
    # With C3^{+tau} instead, the same last two relations recover C3^{-tau}.
    alt={'A+','1++','1+-','1-+','2-+','2--','3++','3+-'}
    for i,s,t in [(1,'+','+'),(1,'+','-'),(1,'-','+'),(2,'-','+'),(2,'-','-')]:
        ends={str(i)+s+k for k in '+-'}|{str(i+1)+k+t for k in '+-'}
        assert len(ends-alt)==1
        alt.update(ends)
    assert disks==alt
    actual={'A+','1--','1+-','1-+','2-+','2--','3++','3+-'}
    for i,s,t in [(1,'-','+'),(1,'+','+'),(1,'+','-'),(2,'-','+'),(2,'-','-')]:
        ends={str(i)+s+k for k in '+-'}|{str(i+1)+k+t for k in '+-'}
        assert len(ends-actual)==1
        actual.update(ends)
    assert disks==actual
    # Rows are multidegrees on C0, F1, E1, F2, E2, L+, L-.
    O,T,H,P,E,S1,S2=tuple(tuple(int(i==j) for i in range(7)) for j in range(7))
    def add(*rows):
        return tuple(map(sum,zip(*rows)))
    def neg(row):
        return tuple(-x for x in row)
    def sub(x,y):
        return add(x,neg(y))
    D=[(i,*v) for i,v in enumerate((
        (-2,0,1,0,0,0,0),(0,-2,1,0,0,0,0),(1,1,-2,1,0,0,0),
        (0,0,1,-2,1,0,0)))]
    U,V,W,X,Y,Z1,Z2=lines=[(0,)*7,add(H,neg(T),neg(O)),sub(P,H),
        sub(P,O),sub(P,T),add(P,neg(O),neg(S1)),add(P,neg(O),neg(S2))]
    assert sub(X,V)==add(O,D[0][1:],D[2][1:])
    assert sub(X,U)==add(T,*(D[i][1:] for i in range(3)))
    assert add(V,D[2][1:])==W
    assert add(X,Y)==add(W,P,V)
    mult=(1,1,2,2,2,1,1)
    assert [sum(x*y for x,y in zip(row,mult)) for row in lines]==[0,0,0,1,1,0,0]
    assert [row[3] for row in lines]==[0,0,1,1,1,1,1]
    assert [row[4:] for row in lines]==[(0,0,0)]*5+[(0,-1,0),(0,0,-1)]
    L=add(*(D[i][1:] for i in range(3)))
    assert L==sub(sub(P,O),T)==add(V,W)
    assert L[:3]==(-1,-1,0) and L[3:]==(1,0,0,0)
    # Sections on C0--E1--F1. Remove negative degree components first
    # and impose vanishing on adjacent components at the separating nodes.
    def no_sections_on_chain(line):
        adj={0:{2},1:{2},2:{0,1}}
        remaining=set(adj)
        while remaining:
            killed={i for i in remaining if line[i]<len(adj[i]-remaining)}
            if not killed:
                return False
            remaining-=killed
        return True
    for row in (V,W,X,Y,Z1,Z2):
        assert sum(row[:3])==-1 and no_sections_on_chain(row)
    # After contracting E2, the four degree tests differ on every leaf.
    for i in [0,1,3]:
        assert len({line[i] for line in (U,W,X,Y)})>1
    assert [line[3] for line in (U,W,X,Y)]==[0,1,1,1]
    # Euler tests on C0, F1, E1, F2 and the remaining two curves.
    for c,d,e,h,l1,l2,chi in product(range(-1,2),repeat=7):
        def chi_test(line):
            return chi-sum(x*y for x,y in zip(line,(c,d,e,h,0,l1,l2)))
        vanishing=all(chi_test(line)==0 for line in (W,X,Y,Z1,Z2))
        assert vanishing==(c==d==e and l1==l2==0 and chi==h-e)
        if vanishing:
            assert chi_test(V)==h
        if all(chi_test(line)==-1 for line in (X,W,L,V)):
            assert e==c and d==0 and h==e and chi_test(Y)==-1-c
            if c>=0 and chi_test(Y)>=-1:
                assert c==d==e==h==0
        if all(chi_test(line)==0 for line in (W,X,Y)):
            assert chi_test(V)==h and chi_test(L)==e
            assert (chi_test(Z1),chi_test(Z2))==(l1,l2)
            if chi_test(V)==chi_test(L)==0:
                assert c==d==e==h==chi==0
    # The upper bounds for H come from sections supported on one branch.
    valency=(1,1,3,1)
    bounds=tuple(min(line[i]+valency[i]-1 for line in (U,W,X,Y))
                 for i in range(4))
    assert bounds==(-1,-1,1,0) and sum(bounds)==-1
    # The extra class O_D3[-1] contributes c1 = -D3.
    def determinant_for(vertices):
        matrix=[[F(x) for x in row] for row in
                [(1,)+row for row in vertices]+[(0,)+neg(D[3][1:])]]
        det=1
        for i in range(8):
            j=next(k for k in range(i,8) if matrix[k][i])
            matrix[i],matrix[j]=matrix[j],matrix[i]
            pivot=matrix[i][i]
            det*=pivot if i==j else -pivot
            for k in range(i+1,8):
                ratio=matrix[k][i]/pivot
                matrix[k]=[x-ratio*y for x,y in zip(matrix[k],matrix[i])]
        return det
    assert abs(determinant_for(lines))==1
    assert determinant_for([L,*lines[1:]])==-determinant_for(lines)
    def reflect(a,b,indices,target,sign=1):
        v=sub(a,b)
        for i in indices:
            axis,*d=D[i]
            assert v[axis]==sign
            v=add(v,d if sign==1 else neg(d))
        assert v==target
    reflect(U,V,[1],sub(O,T))
    reflect(U,W,[2,1],sub(O,T))
    for Z,S in [(Z1,S1),(Z2,S2)]:
        reflect(Z,U,[0,2,1],sub(T,S),-1)
        reflect(Z,V,[2,0],sub(O,S),-1)
        reflect(Z,W,[0],sub(O,S),-1)
        assert sub(Z,X)==neg(S) and sub(Z,Y)==add(T,neg(O),neg(S))
    assert sub(Z1,Z2)==sub(S2,S1) and sub(X,Y)==sub(T,O)
    for a,b,steps,target in [(U,X,[0,2,1],T),(U,Y,[1,2,0],O),
                              (V,X,[2,0],O),(V,Y,[2,1],T),
                              (W,X,[0],O),(W,Y,[1],T)]:
        reflect(a,b,steps,neg(target))

def marked_check():
    # Exact identities in independently chosen A,B,C,k and b=BC-AB.
    for A,B,C,k in product(range(-3,4),repeat=4):
        b=B*(C-A)
        x=B*C
        y=x*(F(k,2)-A)
        rel=A*(C-B)-k*C
        assert A*B**2-(A*A*B-k*A*B+b*A-k*b)==-B*rel
        assert y*y-x*(x-b)**2-(F(k,2)*x)**2==x*A*B*rel
        if rel==0 and x*(x-b)!=0:
            assert A==F(k,2)-y/x
            assert B==-(y+k*x/F(2))/(x-b) and C==-(y-k*x/F(2))/(x-b)
    # Change of coordinates at the singular line, including the divisor d=0.
    for A,r,C,q in product(map(F,range(-3,4)),repeat=4):
        d=1+2*q*r
        u=d*C-r
        v=(d*d*A-2*q*r*(u+2*r))/2
        p=r*(C-A)
        assert d*d*(A*(C-r)-2*p*q*C)==2*(u*v-q*r**3)
        if d:
            assert C==(u+r)/d and A==(2*v+2*q*r*(u+2*r))/(d*d)
        else:
            assert u==-r and u
    # The two sign changes on the four leaves after inverting p.
    leaves=[(1,-1),(1,1),(3,-1),(3,1)]  # (i, product of the two signs)
    for j,perm in [(1,[1,0,2,3]),(4,[0,1,3,2])]:
        assert [leaves.index((i,-s if j in (i,i+1) else s))
                for i,s in leaves]==perm

    # Half-lines measured in counterclockwise quarters. The flow is clockwise.
    def winding(start,end):
        turns=(start-end)%4
        assert turns in (1,3)
        return (1-turns)//2
    a=[winding(3,2),winding(1,2),winding(2,3),winding(0,3)]
    b=[winding(3,2),winding(1,2),winding(2,1),winding(0,1)]
    assert a==[0,-1,-1,0] and b==[0,-1,0,-1]
    for j in [0,1]:
        assert [-1-a[j]+b[j]+a[i]-b[i] for i in (2,3)]==[-2,0]
    assert -1+a[3]-a[2]==0 and -1+b[3]-b[2]==-2

def node_check():
    for r,s,w in product(map(F,range(-3,4)),repeat=3):
        u,v=w*r,w*s
        assert r*v==s*u
        if 1-s*u:
            p=r*s*(1-s*u)
            q=(v-u)/(2*(1-s*u))
            assert p==r*s*(1-r*s*w) and 2*q*(1-r*s*w)==w*(s-r)
            if w:
                a=1/w
                assert (a*u,a*v)==(r,s)
                assert p==a*a*u*v*(1-a*u*v)
                assert 2*q*(1-a*u*v)==v-u

def mckay_check():
    # Equivariant universal multiplication table. The first component
    # is a character of the Klein group, the tuple is a monomial in r,s,w.
    zero=(0,0,0)
    def multiply(left,right):
        i,a=left
        j,b=right
        if i==0 or j==0:
            shift=zero
        elif i==j:
            shift=tuple(int(k!=i) for k in (1,2,3))
        else:
            shift=tuple(int(k==(i^j)) for k in (1,2,3))
        return (i^j,tuple(x+y+z for x,y,z in zip(a,b,shift)))
    basis=[(i,zero) for i in range(4)]
    for x,y,z in product(basis,repeat=3):
        assert multiply(multiply(x,y),z)==multiply(x,multiply(y,z))
    assert multiply(multiply(basis[1],basis[2]),basis[3])==(0,(1,1,1))
    for i in (1,2,3):
        j,k=[l for l in (1,2,3) if l!=i]
        assert multiply(basis[j],basis[k])==(i,tuple(int(l==i) for l in (1,2,3)))
        # At the three vertices, every product with two different colors
        # meets 0 in one order (including its last vertex).
        for start in (1,2,3):
            assert 0 in (start^i,start^j,start^i^j)
    for i in (1,2,3):
        # xi_i on an alternating path shifts by one; its square gives
        # p or +/-2q. Work modulo the fifth power of this shift.
        def act(vec):
            return (0,)+vec[:-1]
        v=(1,0,0,0,0)
        factor={1:F(1,2),2:F(-1,2),3:F(1)}[i]
        for _ in range(2):
            v=tuple(factor*a for a in act(act(v)))
        assert v==(0,0,0,0,factor**2)
        for j in (1,2,3):
            if i==j:
                continue
            walk=[i,j]
            for step in range(2,31):
                walk.append(walk[-1]^walk[-2])
                assert (walk[-1]==i)==(step%3==0)


def fricke_check():
    terms={(i,j,k) for i,j,k in product(range(7),repeat=3) if i+j+k<=6 and j-2*i-k==-4}
    top={v for v in terms if sum(v)==6}
    # Only h^2 s^2 e^2 may occur in weight six by the associated graded relation.
    assert (2,2,2) in top
    assert terms-top=={(3,2,0),(2,1,1),(2,0,0),(1,1,3),(1,0,2),(0,0,4)}
    assert {(i,j,k) for i,j,k in product(range(3),repeat=3) if i+j+k<3 and j-2*i-k==-2}=={(0,0,2),(1,0,0)}

    # Nonzero curve degrees allowed by the punctured three-point constraint.
    def classes(total):
        return {(n,r) for n in range(1+sum(total)//2) for r in range(1+sum(total))
                if n+r and all(x>=y for x,y in zip(total,(r,n+r,n-r)))}
    assert classes((0,1,1)) == {(1,0)}
    assert classes((1,1,1)) == {(1,0),(0,1)}
    assert {d for d in classes((2,2,2)) if d[0]>=2} == {(2,0)}
    # Symmetric torus; traces, inverse chart, branch polynomial and Fricke cubic.
    values = [F(-3,2),F(-1),F(1,2),F(1),F(2)]
    for x,a,c in product(values,repeat=3):
        h,e,s = 1/(x*a*c),1/(a*c),x+c*(1+a)**2
        P,z = e*(s*h-e),h*(a-1/a)
        assert (P-2*h+z)/(2*h)==a and (P-2*h-z)/(2*h)==1/a
        assert 1/(a*e)==c and e/h==x
        assert z**2 == P*(P-4*h) == (s**2*e**2-4*s*e)*h**2+e**2*(-2*s*e+4)*h+e**4
        H,E,Z = s**2*h,s*e,s**2*z
        u,v = -E,E-H
        w = (Z-u*v)/2-u-v
        assert (u+v+w)**2+u*v*w == 0
        r,t = e/h,h/e
        assert (z/h)**2 == h*r*(s-r)*(h*r*(s-r)-4)
        assert (z/e)**2 == e*(t*s-1)*(e*(t*s-1)-4*t)
        for q1,q2 in product(values,repeat=2):
            total=h*s*e-2*q1*h-q2*e**2
            assert total**2-4*q1**2*h**2==(h*s*e-q2*e**2)*(h*s*e-q2*e**2-4*q1*h)
    # Columns C, W, a, b, c. Rows are degrees on the two transverse resolutions.
    specialize=[[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,1],[0,0,0,1,1],[0,0,1,1,0]]
    assert abs(determinant(specialize))==2
    vectors=[]
    for j,rank in zip([None,2,3,1,0,4],[1,1,1,1,2,2]):
        d4,arm3,arm1,arm2,a1=[row[j] if j is not None else 0 for row in specialize]
        row=[rank-arm1-arm2-arm3-2*d4,arm1,arm2,arm3,d4,a1,rank-a1]
        assert min(row)>=0
        vectors.append(row)
    assert abs(determinant([v[:-1] for v in vectors]))==2
    gram=[[sum(x*y for x,y in zip(u,v)) for v in vectors] for u in vectors]
    assert gram==[[2,0,0,1,2,2],[0,2,1,0,0,1],[0,1,2,0,0,1],
                  [1,0,0,2,2,2],[2,0,0,2,5,4],[2,1,1,2,4,6]]
    assert determinant(gram)==40

def d4_modules_check():
    # The four independent tube rows, a lift and the last tube.
    for signs in product([-1,1],repeat=6):
        cols=[[signs[j]*int(i==j) for i in range(4)]+[j-1,0] for j in range(4)]
        negative=[0,0,0,0,signs[4],0]
        fminus=[x-y-z for x,y,z in zip(negative,cols[2],cols[3])]
        cols.append(fminus)
        fplus=[-sum(row) for row in zip(*cols)]
        assert determinant(cols+[fplus])==0
        # [J]=2[E0]-[W], allowing arbitrary integral entries above the pivot.
        w=[1,-1,2,-3,4,signs[5]]
        assert abs(determinant(cols+[[2*x-y for x,y in zip(cols[0],w)]]))==1
        assert abs(determinant(cols+[fplus[:-1]+[signs[5]]]))==1

    # The mixed real ball: q=iQ, t=iT. Use p squared for exact arithmetic.
    for c in (F(5,4),F(2),F(7,2)):
        a,b=-(1+c*c)/2,-c
        for scale in (F(1,2),F(1,5),F(1,11)):
            rad=(c-1)*scale
            value=a+rad*rad/2
            assert a<value<b and 1<c-rad<c<c+rad
            for u,v,t in product(range(-2,3),repeat=3):
                w,Q,T=c+rad*u/2,rad*v/2,rad*t/2
                p2=w*w-1+Q*Q+T*T
                f=(p2+Q*Q)/2-c*w
                assert f-value==rad*rad*(u*u+2*v*v+t*t-4)/8
                assert p2>0 and w>1
                if f==value and Q==T==0:
                    assert (w>c)==(u==2)
    # The sphere K, including the pole missing from stereographic projection.
    sphere={(F(-1),F(0),F(0),F(0))}
    for u,v,t in product(range(-2,3),repeat=3):
        r2=u*u+v*v+t*t
        sphere.add(tuple(F(n,1+r2) for n in (1-r2,2*u,2*v,2*t)))
    assert len(sphere)==126
    for c in (F(5,4),F(2),F(7,2)):
        real=set()
        for w,P,Q,T in sphere:
            assert w*w+P*P+Q*Q+T*T==1
            f=(Q*Q-P*P)/2-c*w
            assert f+c==((w-c)**2-(1-c)**2)/2+Q*Q+T*T/2
            assert f>=-c and (f==-c)==(w==1)
            if P==Q==T==0:
                real.add((w,f))
        assert real=={(1,-c),(-1,c)}
    # Clear the three denominators support by support. Record twice the winding.
    from collections import Counter
    def weight(mask):
        return sum(x for j,x in enumerate((-2,1,-1)) if mask & (1<<j))
    expected=[(0,-4),(-2,-2),(1,-5),(-1,-3),(-1,-3),(-3,-1),(0,-4),(-2,-2)]
    for minimal,(first,last) in enumerate(expected):
        count,trace=Counter(),Counter()
        for active in range(8):
            if active & minimal != minimal:
                continue
            for extra in range(8):
                if extra & active:
                    continue
                exponent=weight(minimal)+2*(weight(active ^ minimal)+weight(extra))
                sign=(-1)**bin(extra).count("1")
                count[exponent]+=sign*(2 if active==7 else 1)
                trace[exponent]+=sign*(active!=7)
        count.subtract([first,last])
        trace[first]-=1
        trace[last]+=1
        assert not any(count.values()) and not any(trace.values())

    def mm(x,y):
        return [[sum(a*b for a,b in zip(row,col)) for col in zip(*y)] for row in x]
    def adj(x):
        (a,b),(c,d)=x
        return [[d,-b],[-c,a]]
    def matrix(plus,h,s,e):
        return [[s,e],[e,h*e]] if plus else [[h,e],[e,s*e]]
    def nz(h,s,e):
        a,b=e*s*(e*(h*s-e)-4*h),-e*(e*(h*s-e)-4*h)
        return [[0,-b,a,0],[-e,0,0,-a],[h,0,0,-b],[0,-h,-e,0]]
    def scalar(k):
        return [[k*int(i==j) for j in range(4)] for i in range(4)]
    def corner_check(h,s,e,p,d,z,zn):
        # z=Z_-, zn=Z_N. Products via N and the two twists by Q(e).
        f=[[0,0,0,d],[1,0,0,0],[0,1,0,0],[0,0,-1,0]]
        g=[[1,0,0,0],[0,0,0,d],[0,0,1,0],[0,-1,0,0]]
        assert mm(zn,f)==mm(f,z) and mm(z,g)==mm(g,zn)
        # Quotient leaving only N. Check images of n0 through U and Q(e).
        assert [r[0] for r in mm(f,g)]==[0,1,0,0]
        projection=[[1,0,0,s*d],[0,-1,0,0]]
        ze=[[0,p*d],[e,0]]
        assert mm(ze,projection)==mm(projection,zn)
        for i,col in [(2,[s*d,0,0,-1]),(3,[0,-s*d,d,0])]:
            section=[[int(j==i),col[j]] for j in range(4)]
            assert mm(zn,section)==mm(section,ze)
            assert [r[0] for r in mm(section,projection)]==[int(j==i) for j in range(4)]
        assert mm(g,f)==[[0,0,0,d],[0,0,-d,0],[0,1,0,0],[-1,0,0,0]]
        # Kill only the four rank-one vertices. Clear k=es-4 in the
        # section Q(d) -> N, so the identity can also be tested at k=0.
        k=e*s-4
        assert h*k-e*e==d
        zd=[[0,e*p],[d,0]]
        to_d=[[1,0,0,-4*e],[0,e,k,0]]
        from_d=[[0,e*k-e*e*s],[k,0],[-e,0],[0,-1]]
        assert mm(to_d,zn)==mm(zd,to_d)
        assert mm(zn,from_d)==mm(from_d,zd)
        assert [r[0] for r in mm(from_d,to_d)]==[0,k,-e,0]
        # Global three-term complex for the positive real chamber.
        re=[[1,s,0,0],[0,0,0,1]]
        rp=[[1,0,0,0],[0,0,s,-1]]
        zp_ideal=[[0,e*d],[p,0]]
        assert mm(ze,re)==mm(re,z)
        assert mm(zp_ideal,rp)==mm(rp,z)
        # Fricke plane.  Cokernel basis u,v is 1,b at s=0.
        assert abs(determinant(re+rp))==s*s
        if s==0:
            ev=[[1,0,-1,0],[0,1,0,1]]
            z_plane=[[0,e*(e*e+4*h)],[e,0]]
            z_target=[row+[0,0] for row in ze]+[[0,0]+row for row in zp_ideal]
            assert mm(ev,re+rp)==[[0]*4,[0]*4]
            assert mm(ev,z_target)==mm(z_plane,ev)
        first=[[0]*4 for _ in range(2)]+[[-x for x in r] for r in re]+rp+[[0]*4 for _ in range(2)]+f
        one=[[1,0],[0,-e],[0,h],[0,0]]
        qe=[[0,s*d],[0,0],[1,0],[0,-1]]
        qp=[[0,0],[-s,0],[1,0],[0,1]]
        last=[sum(rows,[]) for rows in zip(one,qe,qp,from_d,scalar(s))]
        assert mm(last,first)==scalar(0)
        def direct_sum(blocks):
            n=sum(map(len,blocks))
            result=[]
            for block in blocks:
                j=len(result)
                result.extend([[0]*j+row+[0]*(n-j-len(row)) for row in block])
            return result
        mid=direct_sum([[[0,e*p*d],[1,0]],ze,zp_ideal,zd,zn])
        assert mm(mid,first)==mm(first,z)
        assert mm(last,mid)==mm(zn,last)
        # Coordinates (Y,X)=(-y0,4*b_d,b0,-t). Split the first map by
        # projection to (y1,y2,-y3,-b_e); compare z after that projection.
        def rep(Y0,Y1,X0,X1):
            y0,bd,b0,t=-Y0,F(Y1,4),X0,-X1
            ad=-(e*b0+s*t)/4
            return [4*e*bd-s*y0,b0,-h*b0-t,0,t+e*ad,bd,ad,bd,y0,0,0,0]
        lift=list(map(list,zip(*(rep(*r) for r in scalar(1)))))
        assert mm(last,lift)==scalar(0)
        transformed=mm(mid,lift)
        correction=mm(first,[transformed[9],transformed[10],
                             [-x for x in transformed[11]],[-x for x in transformed[3]]])
        reduced=[[a-b for a,b in zip(row,other)] for row,other in zip(transformed,correction)]
        pos=matrix(True,h,s,e)
        zpos=[[0,0]+[d*x for x in row] for row in adj(pos)]+[row+[0,0] for row in pos]
        assert reduced==mm(lift,zpos)
        def diag(*v):
            return [[a*int(i==j) for j in range(4)] for i,a in enumerate(v)]
        c=diag(e,e,1,1)
        zn1=[[0,e*d,s*d,0],[-e,0,0,-s*d],[e*h,0,0,e*d],[0,-e*h,-e,0]]
        assert mm(zn,c)==mm(c,zn1)
        c=mm(diag(e,1,1,e),[scalar(1)[i] for i in (1,0,3,2)])
        a=matrix(True,h,s,e)
        zp=[[0,0]+[d*x for x in row] for row in adj(a)]+[row+[0,0] for row in a]
        assert mm(z,c)==mm(c,zp)

        # Nine factorizations through rank-one modules, without division.
        i,j,u=[1,0],[0,1],[s,-1]
        rows=[(1,e,j,j,(0,1,0,0)), (1,1,j,i,(0,h,0,-1)),
              (1,1,i,i,(h,0,1,0)), (1,1,i,j,(e,0,s,1)),
              (1,p,u,u,(s,-1,0,0)), (2,d,j,j,(0,0,-1,0)),
              (3,e,j,i,(1,0,0,0)), (3,1,i,i,(h,0,0,-1)),
              (4,1,j,i,(0,0,1,0))]
        zero=[0,0]
        s_identity=[[0]*4 for _ in range(4)]
        for kind,q,x,t,(a,b,y,w) in rows:
            v=x+zero if kind in (1,3) else zero+x
            r=t+zero if kind in (2,3) else zero+t
            vr=[[m*n for n in r] for m in v]
            prod=[[m+n for m,n in zip(l,k)] for l,k in zip(mm(vr,z),mm(z,vr))]
            assert mm(z,prod)==mm(prod,z)
            if kind==1 and (x==t==j or x==t==u):
                factor=p if x==j else e
                s_identity=[[v+factor*w for v,w in zip(row,inc)]
                            for row,inc in zip(s_identity,prod)]
            if kind<=2:
                assert prod[2][0:2]+prod[3][0:2]==[0]*4
                block=[[a,e*y],[b,a+s*b-h*y+p*w]]
                start=0
            else:
                assert prod[0][0:2]+prod[1][0:2]==[0]*4
                block=[[a,b],[s*a-b+h*y+p*w,e*y]]
                start=2
            assert [r[:2] for r in prod[start:start+2]]==[[q*n for n in l] for l in block]
        assert s_identity==scalar(e*p*s)

    def branch_check(h,s,e):
        # Both elementary and nontriangular changes. All entries are
        # polynomials, including at e=0, p=0, and their intersection.
        a=matrix(False,h,s,e)
        t=e*s
        g0=[[1,0],[s,1]]
        right=mm([[1,s*t*(t-1)],[0,1]],[[1,0],[e*(t+1),1]])
        assert determinant(right)==1
        for k in (-2,1,3):
            g=mm(g0,[[1+k*t*t,k*e*t*t],[-k*s*t,1-k*t*t]])
            assert determinant(g)==1
            changed=mm(mm(g,adj(g0)),mm(a,right))
            assert determinant(changed)==e*(h*s-e)
            left=mm(g0,adj(g))
            assert determinant(left)==1
            if not e:
                assert left==[[1,0],[0,1]] and changed==[[h,0],[0,0]]
            if e==h*s:
                assert mm(adj(g),changed)[1]==[0,0]
            numerator=mm(adj(a),mm(left,changed))
            assert numerator==[[e*(h*s-e)*x for x in row] for row in right]
            assert mm(left,changed)==mm(a,right)
    assert 2*F(40,39)**3 < 2*F(41,39)**3 < 3
    # Check the numerical windows. These tests do not compute continuation maps.
    for n in range(129):
        d = F(n,2)
        eta = 1/(16*(d+F(1,2)))   # bound for 2*pi*delta
        m, M = d+F(1,4), d+F(3,8)
        assert m/(1-eta) < M < (1-eta)*(d+F(1,2))
        for gap in (F(1,5), F(1,101), F(1,10007)):
            w = n
            slope = w+gap
            a = 1-gap/(100*slope)
            eps = gap/10
            L = 10*(slope+1)
            cross = 1+slope*(1-a)/(L-slope)
            assert a < 1 < cross and slope*a > w+5*eps
            assert slope*(cross-a) == L*(cross-1)
            # At a convex second bend every supporting line has intercept
            # at most -slope*a in the unsmoothed limit.
            for t in (F(0), F(1,3), F(1)):
                assert slope*(cross-a) - cross*((1-t)*slope+t*L) <= -slope*a
    # Count support branches independently of the dimension calculation.
    # Entries encode twice the winding in each normal direction.
    cap = 48
    for signs in product((0,1),repeat=3):
        counts = [0]*(cap+1)
        for v in product(*(range(j,cap+1,2) for j in signs)):
            if sum(v)<=cap:
                counts[sum(v)] += 1+int(all(v))
        total = 0
        for n,count in enumerate(counts):
            total += count
            # Shift of the first orthant, then of its all-positive part.
            def orthant(shift):
                return comb((n-shift)//2+3,3) if n>=shift else 0
            assert total == orthant(sum(signs))+orthant(6-sum(signs))
            if not any(signs):
                assert total == comb(n//2+3,3)+comb(n//2,3)
        # A shift of 2 is one full turn, so the third difference is 2.
        assert sum((1,-3,3,-1)[j]*sum(counts[:cap+1-2*j]) for j in range(4))==2
    vals=[F(-3,2),F(-1),F(0),F(1,2),F(2)]
    for h,s,e in product(vals,repeat=3):
        p=h*s-e
        d=e*p-4*h
        for plus in (True,False):
            a=matrix(plus,h,s,e)
            assert determinant(a)==e*p
            z=[[0,0]+[d*x for x in row] for row in adj(a)]+[row+[0,0] for row in a]
            assert mm(z,z)==scalar(e*p*d)
        # Congruences on the two principal opens, with denominators cleared.
        for plus,w,diag in [(False,s,(s*p,s*s*s*e)),(True,h,(h*p,h*h*h*e))]:
            change=[[w,-1],[0,w]]
            assert mm(mm(change,matrix(plus,h,s,e)),list(zip(*change)))==[[diag[0],0],[0,diag[1]]]
        left=[[s,0],[-e,s]]
        assert mm(mm(left,matrix(True,h,s,e)),list(zip(*left)))==[[s**3,0],[0,s*e*p]]
        branch_check(h,s,e)
        corner_check(h,s,e,p,d,z,nz(h,s,e))
        z=nz(h,s,e)
        assert mm(z,z)==scalar(e*p*d)
        # The six P rows of the four syzygies, with the constant rows first.
        a,b=e*s*d,-e*d
        n=[[-e,0,0,-a],[h,0,0,-b],[0,-h,-e,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
        assert mm([[h,e,0,0,0,e*p*d],[0,0,1,h,e,0]],n)==[[0]*4]*2
        assert mm(n,z)==[[e*p*d*x for x in row] for row in n[3:]]+n[:3]
    for s in vals:
        # Linear part in h,e by antisymmetric differences (degree <= 3).
        H=nz(1,s,0)
        B=[[F(x-y,2) for x,y in zip(r,t)] for r,t in zip(nz(0,s,1),nz(0,s,-1))]
        cubic=[[F(x-y,4)-v for x,y,v in zip(r,t,u)] for r,t,u in zip(nz(0,s,2),nz(0,s,-2),B)]
        E=[[x-y/3 for x,y in zip(r,t)] for r,t in zip(B,cubic)]
        assert mm(H,H)==mm(E,E)==scalar(0)
        assert mm(H,E)==[[-x for x in row] for row in mm(E,H)]
        assert abs(determinant([[r[0] for r in m] for m in (scalar(1),H,E,mm(H,E))]))==1
    for h,s in product(vals,repeat=2):
        branch_check(h,s,h*s)
        for plus in (True,False):
            c,r=(s,h) if plus else (h,s)
            assert matrix(plus,h,s,h*s)==[[c,c*r],[c*r,c*r*r]]
            assert adj(matrix(plus,h,s,h*s))==[[c*r*r,-c*r],[-c*r,c]]

def marked_fricke_check():
    # Coordinates (a,d,c3,c4,c5) for the b=0 representative. The two
    # component degrees give c1=a-d and c2=a-2d-c3-c4-c5.
    def coordinates(a,d,c3,c4,c5):
        return (a,)+(tuple(a-d-c for c in (a-2*d-c3-c4-c5,c3,c4,c5)))
    basis=[coordinates(*(int(i==j) for j in range(5))) for i in range(5)]
    assert abs(determinant(basis))==2 and all(sum(b)%2==0 for b in basis)
    # A hyperplane is counted up to sign.
    def root(a,d,coeffs):
        c=[coeffs.get(j,0) for j in range(1,6)]
        assert d+c[0]==2*d+sum(c[1:])==a
        v=coordinates(a,d,*c[2:])
        return max(v,tuple(-x for x in v))
    walls={root(2,3,{i:-1 for i in range(1,6)})}
    for i,j in combinations(range(2,6),2):
        walls.add(root(0,0,{i:1,j:-1}))
        walls.add(root(0,1,{1:-1,i:-1,j:-1}))
    for i in range(2,6):
        walls.add(root(1,1,{i:-1}))
        walls.add(root(1,2,{j:-1 for j in range(1,6) if j!=i}))
    # 2e0 represents ((1,-1),0), or ((2,0),h).
    assert walls=={(2,0,0,0,0)} | {
        tuple(int(k==i)+sign*int(k==j) for k in range(5))
        for i,j in combinations(range(5),2) for sign in (-1,1)}
    assert len(walls)==21
    # Contact identity and effectiveness. Bounds follow from r<=I2,
    # t<=I3 and 3n-r-t<=I1. Exclude the constant term here.
    def effective(I):
        m,a,b=I[1:]
        return {(n,r,t) for n in range((m+a+b)//3+1)
                for r in range(3*n-m-b,a+1) for t in range(3*n-m-r,b+1)
                if n-r>=0 and 2*n-r-t>=0 and n-r-t<=I[0] and (n,r,t)!=(0,0,0)}
    assert effective((1,1,0,0))=={(0,-1,0),(0,0,-1)}
    assert effective((0,0,1,1))=={(0,-1,1)}
    assert effective((2,0,0,0))==set()
    assert {v for v in effective((1,1,1,1)) if v[0]>0}=={(1,1,1)}
    # Polynomial identities of multidegree at most four in each variable.
    grid=range(-2,3)
    def double(h,s,e,z):
        P=e*(s*h-e)
        return z*z-P*(P-4*h)
    for s,x,y,w in product(grid,repeat=4):
        h=x+y
        a=s*x*y-2*w
        assert double(h,s,s*x,s*a)==4*s*s*(w*w-(s*w-x-y)*x*y)
        assert double(h,s,s*x,s*a)==s*s*(a*a-x*(h-x)*(s*s*x*(h-x)-4*h))
        e,t,b,h=x,s,w,y
        assert double(h,e*t,e,e*b)==e*e*(b*b-(t*h-1)*(e*e*(t*h-1)-4*h))
        assert double(F(b*b-e*e,4),0,e,e*b)==0
    # Move the critical point to infinity using f=abc+a^2+b^2+c^2-1.
    # At epsilon=0 the critical values are -1 (once), 3 (four times).
    # At c=+-2 there are two points each, with t=3/(1-epsilon*c).
    # At a=b=0 the two remaining roots are parametrized by q and 1/q.
    for j in range(4,55):
        q=F(1,j)
        eps=2*q/(1+q*q)
        for c in (q,1/q):
            assert 2*c-eps*(c*c+1)==0 and c*c!=4
            value=(c*c-1)/(1-eps*c)
            assert value==-(1+c*c)
            assert eps*eps*value==-4*c*c/(1+c*c)
        for c in (-2,2):
            value=3/(1-eps*c)
            # b=-(c/2) a, so ab+2c+eps*t=0 fixes a^2.
            a2=4+2*eps*value/c
            assert a2!=0 and -c*a2/2+2*c+eps*value==0
    print("OK: D5 index, 21 walls, four contact bounds, both charts, kernel and 51 critical pencils")

def fricke_cocore_check():
    # Weight n is minus winding. Compare endpoint and circle counts
    # with the two A-bases in weights (0,1), (2,3).
    def coeff(n):
        return 0 if n<0 else 1+n//2
    for n in range(129):
        assert coeff(n)+coeff(n-1)==n+1
        assert coeff(n-2)+coeff(n-3)==max(0,n-1)
    # C^2=m^2-1. Critical values other than the two vertices.
    for m in map(F,range(6,65)):
        c2=m*m-1
        for a in (m+2,m-2):
            r=c2/a
            assert 2*m-r-c2/r == -3/a
            assert (1<r and (r*r<c2)==(a>m))
        for x,y,u in product([F(0),F(1,2),F(-2)],repeat=3):
            if not u:
                continue
            c=m+u
            t=((x*x+y*y)*c+2*(x*x-y*y)+c*c-1)/(1-c/m)
            v=-t/m-u-x*x-y*y-2*m
            assert u*v==c2+(m+2)*x*x+(m-2)*y*y
            assert (u+v)**2-(u-v)**2==4*u*v
            assert -t/m==x*x+y*y+u+v+2*m
    # At s=0, verify the kernel map also on the conductor and the origin.
    for h,e in product(range(-4,5),repeat=2):
        b2=4*h+e*e
        assert e*e*b2==(-e*e)*(-e*e-4*h)
        for s in range(-3,4):
            assert abs(determinant([[1,s,0,0],[0,0,0,1],
                                    [1,0,0,0],[0,0,s,-1]]))==s*s
    print("OK: Fricke cone determinant, normalization, 129 weights, 59 real parameters")

if __name__=="__main__":
    fricke_cocore_check()
    marked_fricke_check()
    if not __debug__:
        raise SystemExit("Use Python without -O")
    for a in range(1,31):
        polygon_check([(0,0),(a,0),(0,1)])
        polygon_check([(0,0),(a,0),(1,1),(0,1)])
        toric_check(a)
    polygon_check([(0,0),(2,0),(0,2)])
    elliptic_check()
    model_check()
    compactification_check()
    three_spheres_check()
    generators_check()
    marked_check()
    node_check()
    mckay_check()
    fricke_check()
    d4_modules_check()
    print("OK: 61 polygons, 30 semigroups, 126 ordered spectra, D6 and D5, elliptic model, blowups, Hori-Vafa coordinates and flops, canonical quadric charts, mixed and total periods through degree 18, three spheres, vertex charts, minors, cyclic words through length 14, Morse indices and disk elimination for three choices, chain sections, sphere probes, both determinants, divisor operations, marked quadrics, uv=qr^3, cone weights, node charts, eighth object tests, McKay charts, five-step modules, forbidden paths to length 30, D4 weights, contact degrees, 125 torus charts, double-cover blowup, Fricke, transverse degrees and Gram determinant 40, tube signs, eight half-winding characters, two rank-two blocks, axis syzygy, exterior algebra, numerical extension, mixed real ball, compact dual sphere, 129 slope windows, 8 filtered branch counts through 24, nine factorizations, syzygy maps, two twists, simultaneous branch changes, punctured splittings, N vertex and global three-term complex")
