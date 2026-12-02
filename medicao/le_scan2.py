import cv2,numpy as np
im=cv2.imread('/mnt/user-data/uploads/4565a469-image.jpg');g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
h,w=g.shape;sx=w/297;sy=h/420
exp=[(22,398),(275,398),(22,22),(275,22)]
pts=[]
for x,y in exp:
    cx=int(x*sx);cy=int((420-y)*sy);r=int(12*sx)
    c=g[cy-r:cy+r,cx-r:cx+r]
    cc=cv2.HoughCircles(cv2.GaussianBlur(c,(5,5),1),cv2.HOUGH_GRADIENT,1,50,param1=100,param2=15,minRadius=int(4*sx),maxRadius=int(6*sx))
    px,py,pr=cc[0][0];px+=cx-r;py+=cy-r
    # refino: ajuste de circulo (minimos quadrados) nos pixels escuros do anel
    ys,xs=np.nonzero(g[int(py-pr*1.4):int(py+pr*1.4),int(px-pr*1.4):int(px+pr*1.4)]<90)
    xs=xs+int(px-pr*1.4);ys=ys+int(py-pr*1.4)
    d=np.hypot(xs-px,ys-py);m=(d>pr*0.8)&(d<pr*1.2)
    A=np.c_[2*xs[m],2*ys[m],np.ones(m.sum())];bb=xs[m]**2+ys[m]**2
    sol=np.linalg.lstsq(A,bb,rcond=None)[0];pts.append((sol[0],sol[1]))
    print((x,y),'->',np.round(sol[:2],2),'raio mm',round(np.sqrt(sol[2]+sol[0]**2+sol[1]**2)/sx,2))
src=np.float32(pts);dst=np.float32([(x,420-y) for x,y in exp])*8  # 8 px/mm, y p/ baixo
H=cv2.getPerspectiveTransform(src,dst)
rect=cv2.warpPerspective(g,H,(297*8,420*8),flags=cv2.INTER_CUBIC,borderValue=255)
cv2.imwrite('rect.png',rect);np.save('H.npy',H)
print('escala x',np.linalg.norm(src[1]-src[0])/253,'y',np.linalg.norm(src[2]-src[0])/376)
