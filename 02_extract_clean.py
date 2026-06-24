"""
Extract structured CSVs from RBI Survey PDF + World Bank XLSX.
Outputs to data/clean/:
  - source_country_shares.csv
  - state_shares.csv
  - digital_channel_shares.csv
  - wb_india_corridors.csv
"""

from pathlib import Path
import pandas as pd

CLEAN_DIR = Path("data/clean")
CLEAN_DIR.mkdir(parents=True, exist_ok=True)

# ── 1. Source-country shares (RBI Table 1) ─────────────────────────────────
source_data = [
    ("United States",        22.9, 23.4, 27.7, "Advanced Economy"),
    ("United Arab Emirates", 26.9, 18.0, 19.2, "GCC"),
    ("United Kingdom",        3.0,  6.8, 10.8, "Advanced Economy"),
    ("Saudi Arabia",         11.6,  5.1,  6.7, "GCC"),
    ("Singapore",             5.5,  2.4,  6.6, "Advanced Economy"),
    ("Kuwait",                6.5,  1.5,  3.9, "GCC"),
    ("Qatar",                 0.0,  5.7,  4.1, "GCC"),
    ("Canada",                3.0,  1.6,  3.8, "Advanced Economy"),
    ("Oman",                  1.0,  0.6,  2.5, "GCC"),
    ("Australia",             0.0,  0.0,  2.3, "Advanced Economy"),
    ("Bahrain",               0.7,  0.7,  1.5, "GCC"),
    ("Hong Kong",             0.0,  0.0,  1.3, "Advanced Economy"),
    ("Germany",               0.6,  0.6,  1.0, "Advanced Economy"),
    ("Others",               14.8, 31.6,  4.4, "Other"),
]

df_src = pd.DataFrame(source_data,
    columns=["country", "share_fy17", "share_fy21", "share_fy24", "group"])
df_src.to_csv(CLEAN_DIR / "source_country_shares.csv", index=False)
print(f"source_country_shares.csv: {len(df_src)} rows")

# ── 2. State-wise shares (RBI Table 2) ────────────────────────────────────
state_data = [
    ("Maharashtra", 16.7, 35.2, 20.5),
    ("Kerala",      19.0, 10.2, 19.7),
    ("Tamil Nadu",   8.0,  9.7, 10.4),
    ("Telangana",    0.0,  0.0,  8.1),
    ("Karnataka",   15.0,  5.2,  7.7),
    ("Andhra Pradesh", 4.0, 4.4,  4.4),
    ("Delhi NCT",    5.9,  9.3,  4.3),
    ("Punjab",       1.7,  3.0,  4.2),
    ("Gujarat",      2.1,  3.2,  3.9),
    ("Uttar Pradesh",3.1,  3.7,  3.0),
    ("Haryana",      0.8,  1.2,  2.9),
    ("West Bengal",  2.7,  1.4,  2.3),
    ("Rajasthan",    1.2,  1.2,  1.5),
    ("Bihar",        1.3,  1.4,  1.3),
    ("Uttarakhand",  0.2,  0.7,  1.1),
    ("Others",       18.3, 10.2,  4.7),
]

df_state = pd.DataFrame(state_data,
    columns=["state", "share_fy17", "share_fy21", "share_fy24"])
df_state.to_csv(CLEAN_DIR / "state_shares.csv", index=False)
print(f"state_shares.csv: {len(df_state)} rows")

# ── 3. Digital channel share by corridor (RBI Chart 8) ────────────────────
digital_data = [
    ("Saudi Arabia",  92.7),
    ("Australia",     89.5),
    ("Qatar",         76.2),
    ("UAE",           76.1),
    ("Average",       73.5),
    ("United States", 69.0),
    ("United Kingdom",65.2),
    ("Kuwait",        63.2),
    ("New Zealand",   62.3),
    ("Germany",       55.1),
    ("Canada",        40.0),
    ("Italy",         35.0),
]

df_dig = pd.DataFrame(digital_data, columns=["corridor", "digital_pct"])
df_dig["cash_pct"] = 100 - df_dig["digital_pct"]
df_dig.to_csv(CLEAN_DIR / "digital_channel_shares.csv", index=False)
print(f"digital_channel_shares.csv: {len(df_dig)} rows")

# ── 4. World Bank corridors to India (2021, USD thousands) ────────────────
df_wb = pd.read_excel("data/raw/wb_knomad_bilateral_remittances.xlsx", sheet_name="Data")
india_wb = df_wb[df_wb["Economy Name"] == "India"][["Partner", "2021"]].copy()
india_wb = india_wb[india_wb["Partner"] != "World"].dropna()
india_wb = india_wb.sort_values("2021", ascending=False).head(15).reset_index(drop=True)
india_wb.columns = ["partner_country", "value_usd_thousands_2021"]
india_wb.to_csv(CLEAN_DIR / "wb_india_corridors.csv", index=False)
print(f"wb_india_corridors.csv: {len(india_wb)} rows")

print("\nAll CSVs written to data/clean/")
