# Base Apple IIe 820-0087-A - v8 (medidas e furos lidos do gabarito escaneado): mesmo desenho da placa_teste_v9 (Paragon), adaptada
# Coordenadas: X esquerda->direita (vista de cima, de frente); Y frente->tras; placa em X 0..PW, Y 0..PD
import numpy as np, trimesh
from trimesh.creation import box, cylinder, extrude_polygon
from shapely.geometry import Polygon
PW, PD = 247.55, 302.75   # medidos no scan (borda interna do traco)
ANEL=8.4; LIP=6.0; FOLGA=0.4; FOLGA_X=0.25      # FOLGA_X: depressao lateral 1,5 mm mais estreita (247,3 mm); anel externo (-6.4..2.0), aba (-6.4..-0.4) - igual v9
H_ANEL=8.8; H_LIP=10.0; H_NERV=5.0; NERV=2.0
L=299.0; SOBRA_TRAS=5.0; PAINEL_E=3.0
SAP=12.0; FURO_SAP=4.0                          # sapatas (castelos) - quadradas, sem furo
ext=ANEL-2.0                      # 6.4
X0,X1=-ext,PW+ext; W=X1-X0
YB=PD+SOBRA_TRAS; YF=YB-L         # traseira / frente da base (placa sobra na frente)
parts=[];cuts=[]
def b(x0,y0,z0,x1,y1,z1,l=parts): l.append(box((x1-x0,y1-y0,z1-z0)).apply_translation(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)))
# aneis laterais + aba
for xa,xb,la,lb in ((X0,2.0,X0,-FOLGA_X),(PW-2.0,X1,PW+FOLGA_X,X1)):
    b(xa,YF,0,xb,YB,H_ANEL); b(la,YF,H_ANEL,lb,YB,H_LIP)
# frente: travessa baixa (placa passa por cima)
b(X0,YF,0,X1,YF+ANEL,H_NERV)
# traseira: anel/apoio + aba + prateleira ate o painel
b(X0,PD-2.0,0,X1,YB,H_ANEL); b(X0,PD+FOLGA,H_ANEL,X1,YB,H_LIP)
# nervuras (grade 2 mm x 5 mm, como na v9)
for x in (44,94,144,194): b(x-1,YF,0,x+1,PD,H_NERV)
for y in np.arange(YF+ANEL+25,PD-10,27): b(X0,y-1,0,X1,y+1,H_NERV)
# sapatas p/ castelos nos furos estimados (xs medido no lado da solda, yt a partir da borda traseira)
# furos de fixacao medidos no scan (X a partir da borda esquerda da placa, Y a partir da borda da frente; mm)
furos=[(13.04,288.18),(76.35,288.11),(137.13,288.04),(223.78,288.13),(33.18,199.35),(102.07,190.75),
       (164.21,190.92),(63.09,71.76),(157.80,61.18),(223.22,17.91),(7.73,17.51)]
fora=[]
ys=[]
for x,y in furos:
    b(x-SAP/2,y-SAP/2,0,x+SAP/2,y+SAP/2,H_ANEL)              # sapata (castelo)
    c=cylinder(radius=FURO_SAP/2,height=H_ANEL+2,sections=48); c.apply_translation((x,y,H_ANEL/2)); cuts.append(c)
    if all(abs(y-q)>1.0 for q in ys): ys.append(y)
for y in ys: b(X0,y-1,0,X1,y+1,H_NERV)                       # nervura de largura total por sapata: prende a sapata na estrutura
# painel traseiro
TRI=100/np.sqrt(2)                # triangulo 45 graus, hipotenusa 100 mm
HP=H_LIP+TRI
b(X0,YB-PAINEL_E,0,X1,YB,HP)
for xa in (X0,X1-4.0):            # reforcos triangulares sobre a aba lateral
    tri=extrude_polygon(Polygon([(YB-PAINEL_E,H_LIP),(YB-PAINEL_E,HP),(YB-PAINEL_E-TRI,H_LIP)]),4.0)
    tri.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0])@trimesh.transformations.rotation_matrix(np.pi/2,[0,0,1]))
    tb=tri.bounds; tri.apply_translation((xa-tb[0][0],0,0)); parts.append(tri)
# recortes do painel
MX=lambda x:x   # posicoes do furo/rasgo como na v4 (confirmadas)
def corte_d(xc,zc,top,h,pas):    # D-sub EM PE: eixo longo na vertical; trapezio 10 graus (largura h) + 2 furos 3,2 mm
    bot=top-2*h*np.tan(np.radians(10))
    p=extrude_polygon(Polygon([(-h/2,top/2),(-h/2,-top/2),(h/2,-bot/2),(h/2,bot/2)]),20)
    p.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0])); p.apply_translation((xc,YB+5,zc)); cuts.append(p)
    for s_ in (-1,1):
        c=cylinder(radius=1.6,height=20,sections=32); c.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0])); c.apply_translation((xc,YB,zc+s_*pas/2)); cuts.append(c)
# 3 grupos: [DB25 em pe] + ao lado [2 DE9 em pe, um sobre o outro]; x = coordenada da placa (0 = borda esquerda)
# colunas de 17 mm (corte de 11 mm + 6 mm de parede), 14 mm entre grupos; tudo antes do rasgo (que comeca em ~140 mm)
for g in range(3):
    x0=24.5+g*42
    corte_d(x0,    46.0, 41.6, 11.0, 47.04)    # DB25
    corte_d(x0+17, 62.0, 19.6, 11.0, 25.0)     # DE9 de cima
    corte_d(x0+17, 30.0, 19.6, 11.0, 25.0)     # DE9 de baixo
c=cylinder(radius=5.0,height=20,sections=64); c.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0])); c.apply_translation((MX(X0+14),YB,HP/2)); cuts.append(c)  # furo 17 mm
b(X1-4-110,YB-10,H_LIP,X1-4,YB+5,H_LIP+20,cuts)                   # faixa 110 x 20 a direita
m=trimesh.boolean.union(parts,engine='manifold')
m=trimesh.boolean.difference([m]+cuts,engine='manifold')
m.export('base_appleIIe_v8.stl')
print('corpos',len(m.split(only_watertight=False)),'W',round(W,1),'L',round(YB-YF,1),'H',round(HP,1),'sobra frente',round(-YF,1),m.is_watertight,round(m.volume/1000,1),'cm3','sapatas fora:',fora)
