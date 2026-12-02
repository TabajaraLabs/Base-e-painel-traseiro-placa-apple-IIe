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
# guias dos cantos da placa (248 x 302 centrada)
x0,x1=(W-248)/2,(W+248)/2; y0,y1=(H-302)/2,(H+302)/2; L=15
for cx,cy,sx,sy in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
    ax.plot([cx,cx+sx*L],[cy,cy],'r',lw=.9,zorder=5); ax.plot([cx,cx],[cy,cy+sy*L],'r',lw=.9,zorder=5)
ax.text(W/2,364,'TRÁS (borda dos conectores)  ▲',fontsize=7,ha='center',va='center',color='r',bbox=bb)
ax.text(W/2,56,'▼  FRENTE',fontsize=7,ha='center',va='center',color='r',bbox=bb)
# barra de escala 100 mm
ax.plot([98.5,198.5],[25,25],'k',lw=1.2,zorder=5)
for t in range(0,101,10): ax.plot([98.5+t]*2,[25,28 if t%50==0 else 26.5],'k',lw=.6,zorder=5)
ax.text(W/2,32,'barra de escala = 100 mm (confira com régua)',fontsize=6,ha='center',va='center',bbox=bb)
txt=[('GABARITO PLACA APPLE IIe 820-0087-A  |  A3 297 x 420 mm, margem 10 mm  |  grade 1 / 5 / 10 / 50 mm',9,'bold'),
 ('Imprima a 100% (tamanho real, SEM "ajustar à página").',6.5,'normal'),
 ('Placa com o lado dos COMPONENTES para cima, borda dos conectores traseiros voltada para o TOPO da folha, cantos nos L vermelhos.',6.5,'normal'),
 ('Com caneta fina marque: o centro de cada furo, o contorno da placa e o contorno dos conectores/jacks que saem pela borda de trás.',6.5,'normal'),
 ('Depois escaneie ou fotografe de cima, com as 4 cruzes dos cantos visíveis (distâncias: 253 mm na horizontal, 376 mm na vertical).',6.5,'normal')]
for i,(t,s,w) in enumerate(txt): ax.text(W/2,396-i*5.5,t,fontsize=s,fontweight=w,ha='center',va='center',bbox=bb)
fig.savefig('gabarito_A3_appleIIe_v2.pdf')
