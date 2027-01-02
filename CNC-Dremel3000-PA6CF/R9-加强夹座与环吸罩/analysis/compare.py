"""Indicative linear static model only. Python 3.12, gmsh, numpy, scipy, cvxopt.
Units mm, MPa, N. Run from anywhere. Input: the project's reference or R9 STEP.
"""
import os
for k in ['OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS']:
    os.environ[k]='1'
from pathlib import Path
import gmsh as g, numpy as np, scipy.sparse as sp, cvxopt as cv
from cvxopt import cholmod
import csv,sys
new=sys.argv[1]=='R9'
out=Path(__file__).resolve().parent
def mesh(h):
    g.initialize()
    for name,value in [('General.Terminal',0),('General.NumThreads',1),('Mesh.MeshSizeMax',h),
         ('Mesh.MeshSizeMin',.45*h),('Mesh.MeshSizeFromCurvature',12),('Mesh.ElementOrder',1)]:
        g.option.setNumber(name,value)
    m=g.model
    m.occ.importShapes(str(out.parent/'R9-Clamp.step' if new else out.parents[1]/'PA6CF-夹持座.step'))
    m.occ.synchronize()
    assert len(m.getEntities(3))==(2 if new else 3)
    m.mesh.generate(3)
    id,p,_=m.mesh.getNodes()
    _,tt=m.mesh.getElementsByType(4)
    g.finalize()
    ix=np.zeros(id.max()+1,dtype=int)
    ix[id]=np.arange(len(id))
    return p.reshape(-1,3)+[0,123.5,105],ix[tt].reshape(-1,4)

def assemble(p,t,nu=0.35):
    # T4 constant-strain elements with unit Young modulus
    A=np.concatenate((np.ones((len(t),4,1)),p[t]),axis=2)
    V=np.linalg.det(A)/6
    assert V.min()>0 and abs(V.sum()/(127724.1 if new else 104414.91)-1)<.02
    G=np.linalg.inv(A)[:,1:,:]
    B=np.zeros((len(t),6,12))
    for i in range(3):
        B[:,i,i::3]=G[:,i,:]
        j=(i+1)%3
        B[:,3+i,i::3]=G[:,j,:]
        B[:,3+i,j::3]=G[:,i,:]
    mu=1/(2*(1+nu))
    D=np.diag([2*mu]*3+[mu]*3)
    D[:3,:3]+=2*nu*mu/(1-2*nu)
    DB=D@B
    elem=B.transpose(0,2,1)@DB*V[:,None,None]
    dof=(t[:,:,None]*3+np.arange(3)).reshape(-1,12).astype(np.int32)
    i=np.repeat(dof,12,axis=1)
    j=np.tile(dof,(1,12))
    K=sp.coo_matrix((elem.ravel(),(i.ravel(),j.ravel())),shape=(p.size,p.size)).tocsr()
    return V,dof,DB,K

def attachments(p):
    x,y,z=p.T
    grip=np.isclose(np.hypot(x,y),11,atol=1e-6)&((abs(z)<=18.501) if new else (abs(abs(z)-12.5)<=6.001))
    assert all(sum(grip&(z*a>0)&(y*b>0))>10 for a in (1,-1) for b in (1,-1))
    # Clamp fully sticks to an ideal rigid cylinder. 6 generalized coordinates at tool tip.
    q=p[grip]+[0,0,78]
    G=np.empty((len(q),3,6))
    G[:,:,:3]=np.eye(3)
    G[:,:,3:]=np.cross(np.eye(3)[None,:,:],q[:,None,:]).transpose(0,2,1)
    # M4 springs act between averaged displacement of washer and nut bearing nodes.
    H=np.zeros((4,p.size))
    for i,(a,b) in enumerate([(X,Z) for X in [-20,20] for Z in [-12.5,12.5]]):
        cap=np.isclose(y,-23 if new else -18)&(np.hypot(x-a,z-b)<=(5.51 if new else 4.31))
        nut=np.isclose(y,27.6)&(abs(x-a)<=3.71)&(abs(z-b)<=3.71)
        assert cap.sum()>3 and nut.sum()>3
        # Align the weighted centroids with the bolt axis for moment balance.
        for face,sign in [(nut,1),(cap,-1)]:
            W=np.stack([np.ones(face.sum()),x[face]-a,z[face]-b])
            w=np.linalg.lstsq(W,np.array([1.,0.,0.]),rcond=None)[0]
            assert w.min()>=0
            H[i,1::3][face]=sign*w
    S=sp.csr_matrix(H)
    return grip,G.reshape(-1,6),S.T@S*(200000*8.78/(50.6 if new else 45.6))

def solve(p,t,h):
    V,dof,DB,K=assemble(p,t)
    grip,G,ties=attachments(p)
    x,y,z=p.T
    gix=np.repeat(grip,3)
    r=np.hypot(abs(x)-22.5,abs(z)-22.5)
    for fix in ['patch']:
        fixed=np.isclose(y,32)
        if fix=='patch':
            fixed&=(r<6.01)&(abs(x)<=26.01)&(abs(z)<=26.01)
        assert sum(fixed)>=12
        free=~(np.repeat(fixed,3)|gix)
        for E in (1056.1,3759.5):
            A=E*K+ties
            U=np.zeros((p.size,6));U[gix]=G
            C=A[free,:][:,free].tocsc()
            L=sp.tril(C).tocoo()
            M=cv.spmatrix(L.data,L.row.astype('int64'),L.col.astype('int64'),C.shape)
            R=cv.matrix(-(A@U)[free])
            cholmod.linsolve(M,R)
            U[free]=np.array(R)
            del M,L,R
            Q=U.T@(A@U)
            J=np.linalg.inv(Q)
            assert np.linalg.eigvalsh(Q).min()>0 and np.allclose(J,J.T)
            U=U@J[:,:3]*10
            F=(A@U).reshape(-1,3,3)
            assert np.allclose(F[fixed].sum(0),-10*np.eye(3),atol=1e-5)
            for k in range(3):
                assert np.linalg.norm(np.cross(p[fixed]+[0,0,78],F[fixed,:,k]).sum(0))<.001
                stress=(E*DB@U[dof,k,None])[:,:,0]
                vm=np.sqrt(.5*((stress[:,:3]-np.roll(stress[:,:3],1,axis=1))**2).sum(1)+3*(stress[:,3:]**2).sum(1))
                if h==1.8 and E==1056.1 and k==0 and os.getenv('SEAT_OUT'):
                    np.savez(os.environ['SEAT_OUT'],p=p,t=t,vm=vm,u=U[:,k].reshape(-1,3))
                ix=vm.argsort()
                s99=vm[ix[np.searchsorted(np.cumsum(V[ix]),.99*V.sum())]]
                yield [h,len(p),len(t),fix,E,'XYZ'[k],round(J[k,k]*1e4,4),round(s99,4),round(vm.max(),4)]
            print('OK',h,len(p),len(t),fix,E, np.round(np.diag(J)[:3]*1e4,3),flush=True)
if __name__=='__main__':
    with open(out/('R9.csv' if new else 'R8.csv'),'w',newline='') as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow('h_mm nodes tets fix E_MPa direction displacement_um_at_10N VM_P99_MPa VM_mesh_peak_MPa'.split())
        for h in (2.5,1.8):
            p,t=mesh(h)
            print('mesh',h,len(p),len(t),flush=True)
            w.writerows(solve(p,t,h))
            f.flush()
