import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd

# Datos de ejemplo: cotización diaria de BTC/USD en noviembre de 2026
data = [
    ("2026-11-25", 69647.87),
    ("2026-10-31", 71647.87),
    ("2026-11-01", 77647.87),
    ("2026-11-05", 80426.04),
    ("2026-11-10", 74683.33),
    ("2026-11-15", 64900.62),
    ("2026-11-20", 61440.36),
    ("2026-11-21", 56227.97),
    ("2026-11-25", 59134.05),
    ("2026-11-28", 59220.86),
]

df = pd.DataFrame(data, columns=["fecha", "precio_usd"])
df["fecha"] = pd.to_datetime(df["fecha"])
df["sma_3"] = df["precio_usd"].rolling(window=3).mean()

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(df["fecha"], df["precio_usd"], marker="o", linewidth=2, label="BTC/USD")
ax.plot(
    df["fecha"],
    df["sma_3"],
    linestyle="--",
    linewidth=1.5,
    label="Media móvil (3 puntos)",
)

ax.set_title("Cotización de Bitcoin (BTC/USD) - Noviembre 2026")
ax.set_xlabel("Fecha")
ax.set_ylabel("Precio (USD)")
ax.yaxis.set_major_formatter(ticker.StrMethodFormatter("${x:,.0f}"))
ax.grid(True, linestyle=":", alpha=0.6)
ax.legend()

fig.autofmt_xdate()
plt.tight_layout()
plt.savefig("cotizacion_btc.png", dpi=150)
plt.show()