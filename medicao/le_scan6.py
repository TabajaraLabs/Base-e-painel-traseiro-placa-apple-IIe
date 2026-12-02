import cv2,numpy as np
r=cv2.imread('rect.png',0);S=8
d=(r<60).astype(np.uint8)
def runs(v):
    idx=np.nonzero(v)[0]
    if len(idx)==0:return []
    sp=np.split(idx,np.nonzero(np.diff(idx)>1)[0]+1);return [(s[0],s[-1]) for s in sp]
def thick(v,lo,hi,mn=0.7):return [(a,b) for a,b in runs(v) if lo<=a<=hi and (b-a+1)>=mn*S]
print('linhas horizontais y=365,368 (x mm):')
for ymm in (364,367,369):
    row=d[int((420-ymm)*S)];print(ymm,[(round(a/S,2),round((b+1)/S,2)) for a,b in thick(row,int(120*S),int(285*S))])
print('colunas x=255,265 (topo da parte direita, y mm):')
for xmm in (252,258,265,270):
    col=d[:,int(xmm*S)];print(xmm,[(round(420-(b+1)/S,2),round(420-a/S,2)) for a,b in thick(col,int((420-375)*S),int((420-340)*S))])
print('linha y=359 (degrau):',[(round(a/S,2),round((b+1)/S,2)) for a,b in thick(d[int((420-359)*S)],int(230*S),int(285*S))])
