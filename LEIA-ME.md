# Base e painel traseiro para a placa-mãe do Apple IIe (820-0087-A)

Base impressa em 3D para apoiar a placa-mãe do Apple IIe (820-0087-A, 1984) em bancada, com painel
traseiro vertical para conectores DB25 e DE9. Feita para impressora com mesa de 300 x 300 mm
(base de 260,4 x 299 mm; a placa avança 8,8 mm para a frente). Projeto do Tabajara Labs.

## Arquivos
- `stl/base_appleIIe_v8.stl` - base completa (peça única, imprimir na posição de uso).
- `scripts/gera_base_v8.py` - gera o STL (Python, `trimesh` + `manifold3d`); todas as medidas estão no topo.
- `gabaritos/gabarito_A3_appleIIe_v2.pdf` - folha A3 quadriculada com cruzes de registro, para traçar a placa e marcar os furos.
- `gabaritos/conferencia_placa_A3_v1.pdf` - folha A3 com o contorno e os 11 furos medidos, para conferir a placa por cima antes de imprimir.
- `medicao/` - scan do gabarito marcado, scripts de leitura e imagem de conferência dos furos.

## Medidas lidas do scan (mm; X da borda esquerda, Y da borda da frente)
Placa: 247,55 x 302,75; a borda de trás tem um degrau (a partir de X=217,5 ela é 6,4 mm mais curta);
os conectores saem 8,2 mm pela borda de trás entre X=143,4 e X=214,8. Incerteza de uns +-0,3 mm.

| Furo | X | Y |
|---|---|---|
| 1 | 13,04 | 288,18 |
| 2 | 76,35 | 288,11 |
| 3 | 137,13 | 288,04 |
| 4 | 223,78 | 288,13 |
| 5 | 33,18 | 199,35 |
| 6 | 102,07 | 190,75 |
| 7 | 164,21 | 190,92 |
| 8 | 63,09 | 71,76 |
| 9 | 157,80 | 61,18 |
| 10 | 223,22 | 17,91 |
| 11 | 7,73 | 17,51 |

## Painel traseiro
Painel de 3 mm a 2 mm da borda de trás da placa, com 80,7 mm de altura e dois triângulos de reforço a 45 graus (100 mm).
Recortes: 3 grupos de 1 DB25 em pé + 2 DE9 em pé, um sobre o outro; furo redondo de Ø10 mm (conector P4 de painel);
rasgo de 110 x 20 mm para os conectores de joystick, vídeo e cassete. Os recortes seguem as medidas padrão dos conectores D-sub.

## Notas
- Depressão da placa com 0,25 mm de folga por lado (248,05 mm); ajuste `FOLGA_X` no script se ficar justa ou frouxa.
- Sapatas de 12 x 12 mm (furo de Ø4 mm) nos 11 furos, presas por nervuras à estrutura.
