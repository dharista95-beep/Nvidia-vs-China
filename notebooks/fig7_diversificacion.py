"""Figura 7 (Anexo I): peso de Taiwán y del resto del mundo en las ventas trimestrales de Nvidia.

Corrección de rumbo (decisión A-12). Ejecutar desde la raíz del repositorio o desde notebooks/:
    python notebooks/fig7_diversificacion.py
Lee data/clean/nvda_ingresos_trimestrales.csv y guarda figuras/fig7_fuera_eeuu_china.png.
"""
from pathlib import Path

import pandas as pd, matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
S1, S2, S3, GRIS = '#2a78d6', '#eb6834', '#1baf7a', '#8a8984'
TXT, TXT2 = '#0b0b0b', '#52514e'
mpl.rcParams.update({'font.size': 10, 'axes.edgecolor': '#c9c8c3', 'axes.labelcolor': TXT2, 'xtick.color': TXT2,
                     'ytick.color': TXT2, 'axes.titlesize': 12, 'axes.titleweight': 'bold', 'axes.titlecolor': TXT,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': '#ecebe7',
                     'grid.linewidth': 0.8, 'axes.axisbelow': True, 'legend.frameon': False, 'lines.linewidth': 2,
                     'figure.facecolor': 'white', 'savefig.dpi': 200, 'savefig.bbox': 'tight'})
def nota(fig, txt, y=-0.02): fig.text(0.01, y, txt, fontsize=8, color=TXT2, ha='left', va='top', wrap=True)
RAIZ = Path(__file__).resolve().parents[1]
q = pd.read_csv(RAIZ / 'data' / 'clean' / 'nvda_ingresos_trimestrales.csv')
h = q[q.base == 'sede_cliente'].copy()
h['tw'] = h.taiwan / h.total * 100; h['ot'] = h.otros / h.total * 100
etq = [p.replace('FY20', 'FY').replace('-', ' ') for p in h.periodo]
fig, ax = plt.subplots(figsize=(9, 3.9))
x = range(len(h))
ax.bar(x, h.ot, color=S3, width=0.6, label='Resto del mundo (sin Taiwán)')
ax.bar(x, h.tw, bottom=h.ot, color=S1, width=0.6, label='Taiwán (sobre todo ensambladores de servidores)')
ax.axhline(30, color=TXT, lw=1.2, ls='--')
ax.text(-0.45, 30.5, 'Meta original: 30%', ha='left', va='bottom', fontsize=8.5, color=TXT)
for i, (o, t) in enumerate(zip(h.ot, h.tw)):
    ax.text(i, o + t + 0.6, f'{o + t:.0f}%', ha='center', va='bottom', fontsize=9, color=TXT, fontweight='bold')
    ax.text(i, o / 2, f'{o:.1f}', ha='center', va='center', fontsize=7.5, color='white')
ax.set_xticks(list(x)); ax.set_xticklabels(etq, fontsize=8.5)
ax.set_ylim(0, 38); ax.set_ylabel('% de los ingresos del trimestre'); ax.grid(axis='x', visible=False)
ax.set_title('Lo que está fuera de EE.UU. y China es casi todo Taiwán')
ax.legend(loc='upper left', fontsize=8.5, ncol=2)
nota(fig, 'Fuente: elaboración propia con datos de NVIDIA (2026a, 2026b), Forms 10-K y 10-Q, base sede del cliente. '
          'En verde, el porcentaje del resto del mundo.', y=-0.04)
fig.savefig(RAIZ / 'figuras' / 'fig7_fuera_eeuu_china.png')
print(h[['periodo', 'tw', 'ot']].round(1).to_string())
