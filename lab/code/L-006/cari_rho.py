"""Pencarian titik kambang untuk Q.14: apakah lawan F, R, G cukup untuk rho lain (a=1/(1+rho)). Bukan sertifikat."""
import numpy as np
def data(a,C1,C2,tau,be,F1,R1):
    n=1+C1+C2; E1=.5*tau*(1+a)+C2*be; E2=.5*tau**2*(1+a*a)+C2*be**2; x=n/2-E1; mu=x/(x+E2); rhs=n*(1-mu)/2
    ps=lambda y:(1-mu)*y+mu*y*y
    def t2(v,u): 
        r=(rhs-.5*(ps(v)+ps(a*v))-C1*ps(u))/C2; return (-(1-mu)+np.sqrt((1-mu)**2+4*mu*r))/(2*mu)
    T=np.array([(tau,0,be),(1,F1,t2(1,F1)),(0,R1,t2(0,R1))]); y=lambda t:.5*(t[0]**2*(1+a*a)-t[0]*(1+a))+C1*(t[1]**2-t[1])+C2*(t[2]**2-t[2])
    return mu,T,np.array([n+2*y(t) for t in T])
def kond(a,mu,T,A):
    tau=T[0,0]; lF=((1-mu)*tau+(1+a)*mu*tau**2)/((1-mu)+(1+a)*mu); lR=(A[0]-lF*A[1])/A[2]
    L=np.array([-1,lF,lR]); t=T[:,2]
    return [lF,lR]+[(L@t)*(1-mu)+mu*(L@t**2)*(1+s) for s in (a,1)]
from scipy.optimize import linprog
def H(a,mu,T,C1,C2,S=33):
    # min sup_s H, |lam| normal: lamp=1
    k=len(T); sg=np.r_[-1,np.ones(k-1)]; ps=lambda y:(1-mu)*y+mu*y*y; n=1+C1+C2
    c=np.r_[-sg*n*(1-mu)/2,1,C1,C2]; ub=[]
    for g in range(3):
        for s in np.linspace(a,1,S):
            e=np.zeros(3); e[g]=-1; ub.append(np.r_[sg*ps(s*T[:,g]),e])
    r=linprog(c,A_ub=ub,b_ub=np.zeros(len(ub)),bounds=[(1,1)]+[(0,None)]*(k-1)+[(None,None)]*3,method='highs')
    return r.fun/n, r.x[:k]
def tambah(a,mu,T,C1,C2,v,u):
    n=1+C1+C2; ps=lambda y:(1-mu)*y+mu*y*y
    r=(n*(1-mu)/2-.5*(ps(v)+ps(a*v))-C1*ps(u))/C2
    return np.array([v,u,(-(1-mu)+np.sqrt((1-mu)**2+4*mu*r))/(2*mu)])
for C in (10,20):
 for a in (.05,.1,.2,.5,.8):
  par=(C,C,.5,.8,.125,.157); mu,T,A=data(a,*par)
  if min(kond(a,mu,T,A))<=0: print('lokal gagal',C,a); continue
  for u in (.1,.05,.02,.01,.005):
    G=tambah(a,mu,T,C,C,.5,u); TT=np.r_[T,[G]]
    m=[H(a,x,TT,C,C)[0] for x in mu+(1-mu)*np.r_[.005,.01,.02,np.linspace(.04,.999,40)]]
    print(C,a,u,'maks H/n',f'{max(m):.2e}')
