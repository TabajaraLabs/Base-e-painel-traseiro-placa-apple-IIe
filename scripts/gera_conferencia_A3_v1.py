# Gabarito A3 (297 x 420 mm) p/ tracar a placa Apple IIe e marcar os furos
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle
W,H=297.0,420.0
fig=plt.figure(figsize=(W/25.4,H/25.4)); ax=fig.add_axes([0,0,1,1])
ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
def grade(p,lw,c):
    M=10.0   # margem em branco de 1 cm (impressora nao imprime ate a borda)
    s=[[(x,M),(x,H-M)] for x in np.arange(0,W+.01,p) if M-.01<=x<=W-M+.01]+[[(M,y),(W-M,y)] for y in np.arange(0,H+.01,p) if M-.01<=y<=H-M+.01]
    ax.add_collection(LineCollection(s,linewidths=lw,colors=c))
ax.plot([10,287,287,10,10],[10,10,410,410,10],'k',lw=.5,zorder=5)   # limite da area impressa
grade(1,.08,'#dbe7f3'); grade(5,.2,'#a9c3dc'); grade(10,.45,'#6f96bd'); grade(50,.9,'#2f5f8f')
bb=dict(fc='white',ec='none',pad=.6)
for x in range(10,297,10):
    if 25<=x<=272:
        for y in (48,371): ax.text(x,y,str(x),fontsize=4.5,ha='center',va='center',color='#2f5f8f',bbox=bb)
for y in range(10,420,10):
    if 40<=y<=380:
        for x in (17,280): ax.text(x,y,str(y),fontsize=4.5,ha='center',va='center',color='#2f5f8f',bbox=bb)
# cruzes de registro (para corrigir escala/perspectiva no scan/foto)
for fx,fy in ((22,22),(275,22),(22,398),(275,398)):
    ax.add_patch(Circle((fx,fy),5,fill=False,lw=.8,ec='k',zorder=5))
    ax.plot([fx-8,fx+8],[fy,fy],'k',lw=.5,zorder=5); ax.plot([fx,fx],[fy-8,fy+8],'k',lw=.5,zorder=5)
    ax.add_patch(Circle((fx,fy),.7,fc='k',zorder=6))
# contorno da placa e furos (medidos no scan); coordenadas da folha = coordenadas da placa + (OX,OY)
OX,OY=25.1,59.75; BW,BL=247.55,302.75; XS,YS=217.5,296.35   # degrau: a partir de XS a borda de tras e em YS
def P(x,y): return (x+OX,y+OY)
out=[P(0,0),P(BW,0),P(BW,YS),P(XS,YS),P(XS,BL),P(0,BL),P(0,0)]
ax.plot([p[0] for p in out],[p[1] for p in out],'r',lw=1.1,zorder=6)
cn=[P(143.4,BL),P(143.4,BL+8.2),P(214.8,BL+8.2),P(214.8,BL)]
ax.plot([p[0] for p in cn],[p[1] for p in cn],color='#1a8f1a',lw=.9,ls='--',zorder=6)
ax.text(*P(179,BL+4.1),'conectores',fontsize=5.5,color='#1a8f1a',ha='center',va='center',zorder=7)
furos=[(13.04,288.18),(76.35,288.11),(137.13,288.04),(223.78,288.13),(33.18,199.35),(102.07,190.75),
       (164.21,190.92),(63.09,71.76),(157.80,61.18),(223.22,17.91),(7.73,17.51)]
for i,(fx,fy) in enumerate(furos,1):
    x,y=P(fx,fy)
    ax.add_patch(Circle((x,y),3,fill=False,lw=.8,ec='r',zorder=6))                  # furo de 6 mm
    ax.plot([x-7,x+7],[y,y],'r',lw=.5,zorder=6);ax.plot([x,x],[y-7,y+7],'r',lw=.5,zorder=6)
    ax.plot([x-6,x+6,x+6,x-6,x-6],[y-6,y-6,y+6,y+6,y-6],color='#c07000',lw=.5,ls=':',zorder=6)  # sapata 12x12
    ax.text(x+7,y+7,str(i),fontsize=7,color='r',fontweight='bold',zorder=7)
ax.text(W/2,364,'TRÁS (borda dos conectores)  ▲',fontsize=7,ha='center',va='center',color='r',bbox=bb)
ax.text(W/2,56,'▼  FRENTE',fontsize=7,ha='center',va='center',color='r',bbox=bb)
# barra de escala 100 mm
ax.plot([98.5,198.5],[25,25],'k',lw=1.2,zorder=5)
for t in range(0,101,10): ax.plot([98.5+t]*2,[25,28 if t%50==0 else 26.5],'k',lw=.6,zorder=5)
ax.text(W/2,32,'barra de escala = 100 mm (confira com régua)',fontsize=6,ha='center',va='center',bbox=bb)
txt=[('CONFERÊNCIA DE FUROS - PLACA APPLE IIe 820-0087-A  |  A3, margem 10 mm',9,'bold'),
 ('Imprima a 100% (tamanho real, SEM "ajustar à página").',6.5,'normal'),
 ('Coloque a placa (componentes para cima, conectores para o TOPO) sobre o contorno vermelho, alinhada pelas bordas.',6.5,'normal'),
 ('Cada furo da placa deve aparecer no centro de um círculo vermelho (6 mm); o quadrado pontilhado é a sapata de 12 mm.',6.5,'normal'),
 ('Se algum furo não coincidir, anote o número e o desvio (mm) para eu corrigir. Cruzes dos cantos: 253 x 376 mm (confira a escala).',6.5,'normal')]
for i,(t,s,w) in enumerate(txt): ax.text(W/2,396-i*5.5,t,fontsize=s,fontweight=w,ha='center',va='center',bbox=bb)
fig.savefig('conferencia_placa_A3_v1.pdf')
