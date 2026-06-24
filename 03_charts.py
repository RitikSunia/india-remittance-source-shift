"""
Generate three article charts for Project 3 — India Remittance Source Shift.

Chart 1: Source-country shift FY2016-17 vs FY2023-24 (grouped bar, top 10 countries)
Chart 2: Digital channel share by corridor (horizontal stacked bar)
Chart 3: State-wise share of inward remittances FY2023-24 (horizontal bar, top 15)

Outputs PNG + SVG to outputs/charts/
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd
import numpy as np

CLEAN_DIR = Path("data/clean")
CHART_DIR = Path("outputs/charts")
CHART_DIR.mkdir(parents=True, exist_ok=True)

SOURCE  = "Source: RBI Sixth Remittances Survey, March 2025 (FY2023–24)"
SOURCE2 = "Source: RBI Sixth Remittances Survey, March 2025 (FY2023–24) | MTO transactions"

PALETTE = {
    "AE_bar":  "#1A6FAD",   # blue — advanced economies
    "GCC_bar": "#E07B39",   # orange — GCC
    "Other":   "#8E8E8E",   # grey
    "FY17":    "#9DC3E6",   # light blue
    "FY24":    "#1A6FAD",   # strong blue
    "digital": "#1A6FAD",
    "cash":    "#D9D9D9",
    "state":   "#2E86AB",
}

def save(fig, name):
    fig.savefig(CHART_DIR / f"{name}.png", dpi=200, bbox_inches="tight")
    fig.savefig(CHART_DIR / f"{name}.svg", bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved {name}.png / .svg")


# ── CHART 1: Source-country shift FY17 vs FY24 ────────────────────────────
df = pd.read_csv(CLEAN_DIR / "source_country_shares.csv")

# Focus on top 10 by FY24 share, exclude Others
top = df[df["country"] != "Others"].nlargest(10, "share_fy24").sort_values("share_fy24")

fig, ax = plt.subplots(figsize=(11, 6))
x = np.arange(len(top))
w = 0.38

bars_fy17 = ax.barh(x - w/2, top["share_fy17"], w, label="FY2016–17",
                    color=PALETTE["FY17"], edgecolor="white", linewidth=0.5)
bars_fy24 = ax.barh(x + w/2, top["share_fy24"], w, label="FY2023–24",
                    color=PALETTE["FY24"], edgecolor="white", linewidth=0.5)

# Value labels
for bar in bars_fy17:
    v = bar.get_width()
    if v > 0.5:
        ax.text(v + 0.2, bar.get_y() + bar.get_height()/2,
                f"{v:.1f}%", va="center", fontsize=8.5, color="#555")

for bar in bars_fy24:
    v = bar.get_width()
    ax.text(v + 0.2, bar.get_y() + bar.get_height()/2,
            f"{v:.1f}%", va="center", fontsize=8.5, color="#1A6FAD", fontweight="bold")

ax.set_yticks(x)
ax.set_yticklabels(top["country"], fontsize=10)
ax.set_xlabel("Share of India's inward remittances (%)", fontsize=10)
ax.set_title("The Gulf's grip is loosening\nSource-country share of India's inward remittances",
             fontsize=13, fontweight="bold", pad=12)
ax.legend(fontsize=10, loc="lower right")
ax.set_xlim(0, 33)
ax.spines[["top","right"]].set_visible(False)
ax.tick_params(left=False)
fig.text(0.01, -0.02, SOURCE, fontsize=8, color="#777")

save(fig, "chart_01_source_country_shift")


# ── CHART 2: Digital channel share by corridor ────────────────────────────
df2 = pd.read_csv(CLEAN_DIR / "digital_channel_shares.csv")
df2 = df2.sort_values("digital_pct", ascending=True)

# Highlight the average row
colors_dig = ["#1A6FAD" if c != "Average" else "#E07B39" for c in df2["corridor"]]
colors_cash = ["#D9D9D9" if c != "Average" else "#F5C6A0" for c in df2["corridor"]]

fig, ax = plt.subplots(figsize=(10, 6))
y = np.arange(len(df2))

ax.barh(y, df2["digital_pct"], color=colors_dig, label="Digital", edgecolor="white")
ax.barh(y, df2["cash_pct"], left=df2["digital_pct"], color=colors_cash,
        label="Cash", edgecolor="white")

for i, (_, row) in enumerate(df2.iterrows()):
    ax.text(row["digital_pct"] / 2, i, f"{row['digital_pct']:.0f}%",
            ha="center", va="center", fontsize=9,
            color="white" if row["digital_pct"] > 20 else "#333", fontweight="bold")

ax.set_yticks(y)
ax.set_yticklabels(df2["corridor"], fontsize=10)
ax.set_xlabel("Share of MTO remittance transactions (%)", fontsize=10)
ax.set_title("Most corridors to India have gone digital\nDigital vs cash share of MTO remittance transactions",
             fontsize=13, fontweight="bold", pad=12)
ax.set_xlim(0, 100)
ax.spines[["top","right"]].set_visible(False)
ax.tick_params(left=False)

dig_patch  = mpatches.Patch(color="#1A6FAD", label="Digital")
cash_patch = mpatches.Patch(color="#D9D9D9", label="Cash")
avg_patch  = mpatches.Patch(color="#E07B39", label="Average (73.5%)")
ax.legend(handles=[dig_patch, cash_patch, avg_patch], fontsize=9, loc="lower right")
fig.text(0.01, -0.02, SOURCE2, fontsize=8, color="#777")

save(fig, "chart_02_digital_channel_share")


# ── CHART 3: State-wise share FY2023-24 ───────────────────────────────────
df3 = pd.read_csv(CLEAN_DIR / "state_shares.csv")
df3 = df3[df3["state"] != "Others"].sort_values("share_fy24", ascending=True)

fig, ax = plt.subplots(figsize=(10, 7))
y = np.arange(len(df3))

bars = ax.barh(y, df3["share_fy24"], color=PALETTE["state"],
               edgecolor="white", linewidth=0.5)

for bar in bars:
    v = bar.get_width()
    ax.text(v + 0.15, bar.get_y() + bar.get_height()/2,
            f"{v:.1f}%", va="center", fontsize=9, color="#333")

ax.set_yticks(y)
ax.set_yticklabels(df3["state"], fontsize=10)
ax.set_xlabel("Share of India's inward remittances (%)", fontsize=10)
ax.set_title("Maharashtra and Kerala together receive ~40% of India's remittances\nState-wise share of inward remittances, FY2023–24",
             fontsize=13, fontweight="bold", pad=12)
ax.set_xlim(0, 26)
ax.spines[["top","right"]].set_visible(False)
ax.tick_params(left=False)
fig.text(0.01, -0.02, SOURCE, fontsize=8, color="#777")

save(fig, "chart_03_state_shares")


print(f"\nAll charts saved to {CHART_DIR}")
