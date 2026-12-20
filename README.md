# Base e painel traseiro para a placa-mãe do Apple IIe (820-0087-A)

Base impressa em 3D para apoiar a placa-mãe do **Apple IIe** (Apple Computer Inc., 820-0087-A, 1984) em bancada,
fora do gabinete, com um **painel traseiro vertical** que leva conectores **DB25** e **DE9** (além de um conector P4 de painel e do rasgo
para os conectores originais da placa). Foi pensada para quem usa a placa aberta, como placa de teste ou de desenvolvimento
de expansões (por exemplo, emuladores de teclado, aceleradoras e placas de som), e precisa de cabos organizados para fora.

Projeto do [Tabajara Labs](https://tabalabs.com.br). Estado atual: **v8**. A peça foi gerada e verificada no computador
(malha fechada, um corpo só), mas **ainda não foi impressa** nesta versão; veja "Pontos a conferir antes de imprimir".

## Resumo do que é a peça

- Uma **única peça** de 260,4 x 299 mm (cabe numa mesa de 300 x 300 mm) com 80,7 mm de altura no ponto mais alto (o painel).
- A placa **encaixa numa depressão** com 248,05 mm de largura e se apoia por baixo numa **grade de nervuras** (sem piso, para economizar filamento).
- A placa de 302,75 mm de comprimento **avança 8,8 mm para a frente** da base. Isso foi necessário para a base inteira caber na mesa da impressora
  e para deixar a área do teclado livre.
- **Atrás**, a 2 mm da borda da placa, sobe um **painel vertical de 3 mm** com 80,7 mm de altura, reforçado por **dois triângulos a 45 graus**.
- A base tem **11 sapatas** (12 x 12 mm, com furo de Ø4 mm) exatamente sob os furos de fixação da placa, para usar espaçadores ("castelos").

## Como as medidas foram obtidas

As fotos da placa com régua não davam precisão suficiente (perspectiva), então o projeto usa um **gabarito em papel**:

1. `gabaritos/gabarito_A3_appleIIe_v2.pdf` é uma folha A3 quadriculada (1/5/10/50 mm), com margem de 1 cm e **quatro cruzes de registro**
   (a 253 x 376 mm uma da outra). Impressa a 100%, a escala conferiu: o raio das cruzes saiu com 5,0 mm no scan.
2. A placa foi colocada sobre a folha (componentes para cima, borda dos conectores para o topo), o contorno foi traçado com caneta e o centro de cada furo foi marcado.
3. A folha foi escaneada (`medicao/contorno_placa_IIe.jpg`). Os scripts `medicao/le_scan*.py` **retificam a imagem pelas quatro cruzes**
   (homografia, 8 px/mm) e medem o centro dos pontos, as bordas internas do traço e o contorno dos conectores.
4. `gabaritos/conferencia_placa_A3_v1.pdf` imprime o contorno e os 11 furos já medidos, para colocar a placa por cima e **conferir** antes de imprimir a base.
   `medicao/conferencia_furos_v1.png` mostra a detecção sobre o scan.

### Resultado das medições (mm)

- **Placa:** 247,55 de largura x 302,75 de comprimento (medida na borda interna do traço de caneta).
- **Degrau na borda de trás:** a partir de X = 217,5 mm a borda traseira é 6,4 mm mais curta (fica em Y = 296,35).
- **Conectores originais:** saem 8,2 mm pela borda de trás, entre X = 143,4 e X = 214,8.
- **Incerteza:** uns ±0,3 mm, por causa do traço manual.

Furos de fixação (X a partir da borda esquerda da placa, Y a partir da borda da frente):

| Furo | X | Y | | Furo | X | Y |
|---|---|---|---|---|---|---|
| 1 | 13,04 | 288,18 | | 7 | 164,21 | 190,92 |
| 2 | 76,35 | 288,11 | | 8 | 63,09 | 71,76 |
| 3 | 137,13 | 288,04 | | 9 | 157,80 | 61,18 |
| 4 | 223,78 | 288,13 | | 10 | 223,22 | 17,91 |
| 5 | 33,18 | 199,35 | | 11 | 7,73 | 17,51 |
| 6 | 102,07 | 190,75 | | | | |

## Geometria da base

O desenho segue o da "placa de teste v9" que o autor usa nas bases de outras placas (do projeto Paragon 50).

| Elemento | Medida |
|---|---|
| Tamanho externo | 260,4 x 299 mm |
| Depressão da placa | 248,05 mm (placa medida + 0,25 mm de folga por lado) |
| Anéis laterais de apoio | 8,4 mm de largura, 8,8 mm de altura (a placa se apoia numa faixa de 2,4 mm) |
| Aba lateral que guia a placa | sobe 1,2 mm acima do apoio (10 mm de altura total) |
| Travessa da frente | 5 mm de altura (a placa passa por cima, sem encostar) |
| Nervuras | 2 mm de largura, 5 mm de altura: 4 longitudinais (X = 44, 94, 144, 194) e transversais a cada 27 mm |
| Sapatas | 12 x 12 mm, 8,8 mm de altura, furo de Ø4 mm; cada uma tem uma nervura de largura total que a prende à estrutura |

As sapatas das primeiras tentativas se soltaram por ficarem isoladas; nesta versão todas estão ligadas às nervuras e aos anéis.

## Painel traseiro

- **Espessura:** 3 mm, a **2 mm da borda de trás da placa**, com 80,7 mm de altura e a largura da base.
- **Reforço:** dois triângulos de 4 mm de espessura, a 45 graus, um de cada lado, do alto do painel até o nível da placa, com 100 mm de hipotenusa (cateto de 70,7 mm).
- **Conectores D-sub (todos em pé):** 3 grupos, cada um com **1 DB25 na vertical** e, ao lado dele, **2 DE9 na vertical, um sobre o outro**.
  - Corte em trapézio de 10 graus com 11 mm de largura; 41,6 mm de comprimento no DB25 e 19,6 mm no DE9.
  - Dois furos de parafuso de Ø3,2 mm por conector, a 47,04 mm (DB25) e a 25,0 mm (DE9) de distância entre si.
  - Colunas de 17 mm e 14 mm entre grupos. Posições X (da borda esquerda da placa): DB25 em 24,5; 66,5; 108,5 e DE9 em 41,5; 83,5; 125,5.
  - Alturas: DB25 centrado em Z = 46 mm; DE9 em Z = 62 e Z = 30 mm.
- **Furo redondo:** Ø10 mm em X = 7,6 mm (perto do conector de fonte da placa), para um conector P4 de painel.
- **Rasgo:** 110 x 20 mm (X de 140 a 250 mm, Z de 10 a 30 mm) na extremidade direita, para os conectores originais da placa (joystick, vídeo e cassete).
  Os grupos de D-sub ficam todos antes do rasgo, porque os DE9 empilhados ocupam quase 60 mm de altura.

## Como imprimir

- Imprimir **na posição de uso** (piso e nervuras para baixo, painel em pé). Sem suporte: não há partes penduradas.
- Material PLA, camada de 0,2 mm, 2 paredes. Use **brim**: é uma peça grande e fina, e as nervuras tendem a descolar nos cantos da mesa.
- Mesa de 300 x 300 mm: a peça tem 260,4 x 299 mm, o que deixa só 1 mm de sobra no comprimento (centralize na mesa).

## Como gerar o STL de novo

```bash
pip install numpy trimesh manifold3d shapely
python scripts/gera_base_v8.py     # escreve base_appleIIe_v8.stl
```

Todas as medidas estão no início do `scripts/gera_base_v8.py`. O mais comum de ajustar:

- `FOLGA_X`: folga lateral da depressão (0,25 mm por lado).
- `SOBRA_TRAS`: distância entre a borda da placa e o painel (5 mm, contando a espessura de 3 mm do painel).
- `Z_CONN`, `corte_d(...)` e a lista `furos`: posições dos conectores e das sapatas.

As folhas A3 são geradas por `scripts/gera_gabarito_A3_v2.py` e `scripts/gera_conferencia_A3_v1.py` (precisam de `matplotlib`).

## Pontos a conferir antes de imprimir

- **Folga da placa:** a depressão tem 248,05 mm e a placa mede 247,55 ±0,3 mm. Se ficar justa ou frouxa, mude `FOLGA_X`.
- **Recortes dos D-sub:** seguem as medidas padrão (corte trapezoidal de 10 graus), não foram medidos com um conector real. Vale testar o encaixe de um DB25 e de um DE9.
- **Sapatas:** o furo de Ø4 mm foi copiado do desenho da placa de teste; ajuste para o diâmetro dos espaçadores que você usar.
- **Os conectores originais** passam pelo rasgo e podem ficar uns 3 mm para fora do painel (eles saem 8,2 mm pela borda de trás).

## Histórico resumido

- v1 a v3: primeiras tentativas, base com piso (descartadas).
- v4: desenho da placa de teste v9, com painel traseiro, triângulos, furo e rasgo.
- v5 e v6: painel a 15 mm mais perto, depressão mais estreita, furo de Ø10 mm.
- v7: medidas e furos lidos do scan, sapatas ligadas às nervuras, conectores em pé.
- v8: DE9 empilhados ao lado do DB25 em cada grupo.

## Arquivos

```
stl/base_appleIIe_v8.stl           a peça
scripts/gera_base_v8.py            gerador do STL
scripts/gera_gabarito_A3_v2.py     folha de medição
scripts/gera_conferencia_A3_v1.py  folha de conferência dos furos
gabaritos/*.pdf                    as duas folhas A3, prontas para imprimir
medicao/                           scan marcado, imagens e scripts de leitura
```

## Licença

Conteúdo original sob **CC BY‑NC 4.0**: uso livre, inclusive em outros projetos, **desde que citada a origem (Tabajara Labs)** e **sem fins comerciais**. Detalhes em [`LICENCA.md`](LICENCA.md); texto legal em `LICENSE`. Material de terceiros mantém as licenças originais.
