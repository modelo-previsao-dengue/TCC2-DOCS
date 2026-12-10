"""Gera a figura do horizonte de previsão (linha do tempo semanal).

Esquema conceitual, sem dados: semanas 1 a 8 de histórico, emissão da
previsão na semana 9 e semana alvo na 13 (horizonte de 4 semanas).

Uso: python scripts/gerar_fig_horizonte.py
"""
from pathlib import Path

import matplotlib.pyplot as plt

SAIDA = Path(__file__).resolve().parents[1] / "figuras" / "fig_horizonte_previsao.png"

VERDE, MARINHO, LARANJA, CINZA = "#0f766e", "#1b3a5c", "#b45309", "#9ca3af"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12})

fig, ax = plt.subplots(figsize=(6.5, 2.1), dpi=300)
fig.patch.set_facecolor("white")
ax.set_xlim(-0.3, 14.1)
ax.set_ylim(-1.8, 1.75)
ax.axis("off")

# Eixo
ax.plot([1, 13], [0, 0], color="#cbd5e1", lw=2, zorder=1)

for s in range(1, 14):
    if s <= 8:
        ax.scatter(s, 0, s=40, color=VERDE, zorder=3)
        cor = VERDE
    elif s == 9:
        ax.scatter(s, 0, s=100, color=MARINHO, zorder=3)
        cor = MARINHO
    elif s <= 12:
        ax.scatter(s, 0, s=40, facecolor="white", edgecolor=CINZA, lw=1.3, zorder=3)
        cor = "#6b7280"
    else:
        ax.scatter(s, 0, s=100, color=LARANJA, zorder=3)
        cor = LARANJA
    ax.text(s, -0.4, str(s), ha="center", va="center", color=cor,
            fontweight="bold" if s in (9, 13) else "normal")

ax.text(1, -1.15, "Semana", ha="center", va="center", color="#374151")

# Colchete do histórico
y = 0.55
ax.plot([1, 1, 8, 8], [y - 0.15, y, y, y - 0.15], color=VERDE, lw=1.5)
ax.text(4.5, y + 0.22, "Histórico de notificações e clima", ha="center",
        va="bottom", color=VERDE)

# Rótulos abaixo
ax.text(9, -1.15, "Emissão\nda previsão", ha="center", va="center", color=MARINHO)
ax.text(13, -1.15, "Semana\nalvo", ha="center", va="center", color=LARANJA,
        fontweight="bold")

# Seta do horizonte
ya = 1.05
ax.plot([9, 9], [0.12, ya], color=LARANJA, lw=1, ls=":")
ax.plot([13, 13], [0.12, ya], color=LARANJA, lw=1, ls=":")
ax.annotate("", xy=(13, ya), xytext=(9, ya),
            arrowprops=dict(arrowstyle="-|>", color=LARANJA, lw=1.8))
ax.text(11, ya + 0.22, "Horizonte de 4 semanas", ha="center", va="bottom",
        color=LARANJA, fontweight="bold")

fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
fig.savefig(SAIDA, dpi=300, facecolor="white")
print(SAIDA)
