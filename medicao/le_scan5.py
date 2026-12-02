import cv2,numpy as np
r=cv2.imread('rect.png',0);S=8
d=(r<60).astype(np.uint8)
X=lambda p:p/S;Y=lambda p:420-p/S
# furo do canto superior direito (tem circulo desenhado em volta): ponto mais "grosso" na janela
cx,cy=int(248.5*S),int((420-348)*S);w=int(7*S)
win=d[cy-w:cy+w,cx-w:cx+w];dt=cv2.distanceTransform(win,cv2.DIST_L2,5)
j=np.unravel_index(dt.argmax(),dt.shape);print('furo TR: centro',round(X(cx-w+j[1]),2),round(Y(cy-w+j[0]),2),'raio mm',round(dt.max()/S,2))
# refino dos demais: centroide do blob em janela pequena
for (x,y) in [(38.1,347.8),(101.7,347.8),(162.2,347.8),(58.3,259.1),(127.3,250.7),(189.4,250.9),(88.2,131.5),(182.9,120.9),(248.0,77.7),(32.8,77.3)]:
    cx,cy=int(x*S),int((420-y)*S);w=int(2.2*S);win=d[cy-w:cy+w,cx-w:cx+w]
    ys,xs=np.nonzero(win);print(' ',x,y,'->',round(X(cx-w+xs.mean()),2),round(Y(cy-w+ys.mean()),2))
def runs(v):
    idx=np.nonzero(v)[0]
    if len(idx)==0:return []
    sp=np.split(idx,np.nonzero(np.diff(idx)>1)[0]+1);return [(s[0],s[-1]) for s in sp]
def thick(v,lo,hi,mn=0.7):
    return [(a,b) for a,b in runs(v) if lo<=a<=hi and (b-a+1)>=mn*S]
print('--- esquerda/direita (por altura y mm)')
for ymm in list(range(70,345,25)):
    row=d[int((420-ymm)*S)]
    a=thick(row,int(15*S),int(40*S));b=thick(row,int(255*S),int(285*S))
    print(ymm,'esq',[(round(p/S,2),round((q+1)/S,2)) for p,q in a],'dir',[(round(p/S,2),round((q+1)/S,2)) for p,q in b])
print('--- base/topo (por x mm)')
for xmm in range(30,270,20):
    col=d[:,int(xmm*S)]
    a=thick(col,int((420-80)*S),int((420-45)*S));b=thick(col,int((420-380)*S),int((420-330)*S))
    f=lambda t:[(round(420-(q+1)/S,2),round(420-p/S,2)) for p,q in t]
    print(xmm,'base',f(a),'topo',f(b))
