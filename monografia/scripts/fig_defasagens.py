"""Gera a Figura de defasagens temporais entre clima e casos (referencial teórico).

Esquema conceitual, sem dados: as janelas seguem o texto da Seção de
defasagens (desenvolvimento do mosquito 1 a 2 semanas, incubação extrínseca
1 a 2 semanas, incubação intrínseca 4 a 7 dias e intervalo até a notificação).

Uso: python scripts/fig_defasagens.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

SAIDA = Path(__file__).resolve().parents[1] / "figuras" / "fig_defasagens_temporais.png"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
})

ETAPAS = [
    # (rótulo, início, fim, cor)
    ("Desenvolvimento do mosquito\n(ovo → larva → pupa → adulto)", 0, 2, "#4C78A8"),
    ("Incubação extrínseca\n(vírus no mosquito)", 2, 4, "#59A14F"),
    ("Incubação intrínseca no ser humano\ne intervalo até a notificação", 4, 6, "#B07AA1"),
    ("Aumento das notificações\ne pico de casos", 6, 12, "#E15759"),
]


def main():
    fig, ax = plt.subplots(figsize=(6.3, 4.2))

    n = len(ETAPAS)
    for i, (rotulo, ini, fim, cor) in enumerate(ETAPAS):
        y = n - i + 1.2
        ax.add_patch(FancyBboxPatch((ini + 0.05, y - 0.32), fim - ini - 0.1, 0.64,
                                    boxstyle="round,pad=0,rounding_size=0.15",
                                    fc=cor, ec="none", alpha=0.85))
        dentro = (fim - ini) >= 4
        ax.text((ini + fim) / 2 if dentro else fim + 0.15, y, rotulo,
                ha="center" if dentro else "left", va="center", fontsize=8.5,
                color="white" if dentro else "#222222")

    # Evento climático na semana 0
    ax.annotate("Chuva intensa ou\ntemperatura alta", xy=(0, n + 2.0), xytext=(0.15, n + 2.0),
                va="center", ha="left", fontsize=8.5, color="#222222")
    ax.plot([0, 0], [0, n + 2.3], color="#333333", lw=1, ls=":")
    ax.scatter([0], [n + 2.0], s=60, color="#F28E2B", zorder=3)

    # Curva ilustrativa de casos notificados
    x = np.linspace(0, 12, 300)
    curva = 1.1 * np.exp(-0.5 * ((x - 9.0) / 1.8) ** 2) + 0.05
    curva[x < 5] = 0.05 + (curva[x < 5] - 0.05) * (x[x < 5] / 5)
    ax.fill_between(x, 0, curva, color="#E15759", alpha=0.15)
    ax.plot(x, curva, color="#E15759", lw=1.5)
    ax.text(11.9, 1.05, "Casos\nnotificados", ha="right", va="bottom", fontsize=8.5, color="#B03A3C")

    # Janelas de defasagem usadas nos atributos
    for ini, fim, txt, yb in [(2, 4, "janela de 2 a 4 semanas", -0.55),
                              (4, 8, "janela de 4 a 8 semanas", -1.25)]:
        ax.annotate("", xy=(ini, yb), xytext=(fim, yb),
                    arrowprops=dict(arrowstyle="<->", color="#333333", lw=1))
        ax.text((ini + fim) / 2, yb - 0.08, txt, ha="center", va="top", fontsize=8)

    ax.set_xlim(-0.3, 12.3)
    ax.set_ylim(-1.75, n + 2.6)
    ax.set_yticks([])
    ax.set_xticks(range(0, 13, 2))
    ax.set_xlabel("Semanas após o evento climático")
    ax.spines["bottom"].set_position(("data", 0))
    ax.xaxis.set_label_coords(0.5, -0.02)
    fig.tight_layout()
    fig.savefig(SAIDA, dpi=300)
    print(SAIDA)


if __name__ == "__main__":
    main()
