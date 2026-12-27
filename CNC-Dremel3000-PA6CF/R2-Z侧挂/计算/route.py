from pathlib import Path
import numpy as np, itertools
from scipy.optimize import brentq
def sweep(x,z,N=801):
 t=np.linspace(0.,1.,N);h=740-z
 d=np.hypot(169-x,122);e=np.array([169-x,122,0])/d;o=np.array([122,x-169,0])/d
 def geo(a):
  v=np.stack((6*d*t*(1-t),np.pi*a*np.sin(2*np.pi*t),np.full_like(t,h)),1)
  acc=np.stack((6*d*(1-2*t),2*np.pi**2*a*np.cos(2*np.pi*t),0*t),1)
  l=np.linalg.norm(v,axis=1)
  return np.trapezoid(l,t),np.min(l**3/np.maximum(1e-8,np.linalg.norm(np.cross(v,acc),axis=1)))
 a=brentq(lambda a:geo(a)[0]-807,0,250)
 path=[x,-123.5,-9+z]+np.outer(d*t*t*(3-2*t),e)+np.outer(a*np.sin(np.pi*t)**2,o)+np.outer(h*t,[0,0,1])
 return path,a,*geo(a)
if __name__=='__main__':
 p,a,l,r=sweep(0,0)
 res=[]
 for x,z in itertools.product(np.arange(-45,46,5),np.linspace(-11.5,23.5,15)):
  q,A,L,R=sweep(x,z)
  assert R>152.4 and abs(L-807)<1e-5 and max(q[q[:,2]<8,1],default=-999)< -110
  res.append([x,z,A,L,R])
 np.savetxt(Path(__file__).with_name('route.csv'),res,delimiter=',',header='x_mm,z_mm,bulge_mm,free_mm,min_radius_mm',comments='',fmt='%.3f')
 print('N/R mid, min/max:',len(res),r,np.min(res,axis=0),np.max(res,axis=0),flush=True)
