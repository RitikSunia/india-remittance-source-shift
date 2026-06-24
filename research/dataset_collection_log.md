# Project 3 — Dataset Collection Log

> KIMI research output | Phase 2: Data Collection & Source Verification  
> Article angle: **India's remittance source-country structural shift**

---

## 1. RBI Annual Report / Sixth Round of India's Remittances Survey

| Field | Details |
|-------|---------|
| **Source name** | Reserve Bank of India — *Changing Dynamics of India's Remittances: Insights from the Sixth Round of India's Remittances Survey* |
| **Exact URL** | https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=23260 |
| **Direct PDF URL** | https://rbidocs.rbi.org.in/rdocs/Bulletin/PDFs/03AR190320254C8A48EE0679434B89E59CB5D5CDA361.PDF |
| **Publication date** | 19 March 2025 |
| **Data coverage** | FY2023–24 (April 2023 – March 2024) |
| **What it contains** | Country-wise share of India's inward remittances; state-wise receipt shares; mode of transfer (cash vs. digital); transaction-size distribution; cost of remittance corridors. |
| **Time range available** | 2010–11 to 2023–24 (with comparisons to 2016–17 and 2020–21) |
| **Download format** | PDF (516 KB) — tables and charts embedded |
| **Registration required?** | No |
| **Exact columns / metrics needed** | `Country`, `Share in 2016-17 (%)`, `Share in 2020-21 (%)`, `Share in 2023-24 (%)`; `State`, `Share in 2023-24 (%)`; `Digital share of MTO transactions (%)` |
| **Key figures from this source** | Total inward remittances **$118.7 billion** in FY24; USA **27.7%**; UAE **19.2%**; UK **10.8%**; digital **73.5%**; Maharashtra **20.5%**, Kerala **19.7%**, Tamil Nadu **10.4%** |

**Download instructions:** Open the PDF URL, save as `RBI_Remittances_Survey_6th_Round_2023-24.pdf`.

---

## 2. World Bank Bilateral Remittance Matrix

| Field | Details |
|-------|---------|
| **Source name** | World Bank — KNOMAD Bilateral Remittance Estimates |
| **Exact URL** | https://www.worldbank.org/en/topic/migrationremittancesdiasporaissues/brief/migration-remittances-data |
| **Alternate / Data360 URL** | https://prosperitydata360.worldbank.org/en/dataset/WB+KNOMAD |
| **Publication date** | Updated periodically; latest bilateral matrix based on 2021 data as of 2022 |
| **Data coverage** | Annual estimates of remittance inflows/outflows by country and bilateral corridor |
| **What it contains** | Global remittance rankings; India corridor estimates; remittances as % of GDP; country-level inflow/outflow time series |
| **Time range available** | Varies by series; country-level inflows from 1970 to 2024/2025 estimates |
| **Download format** | CSV / Excel via World Bank Data portal or Prosperity Data360 |
| **Registration required?** | No |
| **Exact series codes** | `BX.TRF.PWKR.CD.DT` (personal remittances received, current US$); `BM.TRF.PWKR.CD.DT` (personal remittances paid) |
| **Key figures from this source** | India received **$129.1 billion** in calendar year 2024 (14.3% of global remittances); top global recipient |

**Download instructions:**
1. Go to https://data.worldbank.org/indicator/BX.TRF.PWKR.CD.DT?locations=IN
2. Click "Download" → select CSV or Excel.
3. For bilateral matrix, check KNOMAD portal: https://www.knomad.org/data/remittances

---

## 3. RBI DBIE — Balance of Payments / Private Transfers

| Field | Details |
|-------|---------|
| **Source name** | RBI Database on Indian Economy (DBIE) — Balance of Payments |
| **Exact URL** | https://dbie.rbi.org.in (navigate: Home → Statistics → External Sector → Balance of Payments) |
| **Direct dataset mirror** | https://dataful.in/datasets/18602/ (third-party compiled from DBIE) |
| **Publication date** | Quarterly updates; latest available FY2024–25 |
| **Data coverage** | India's quarterly and annual Balance of Payments |
| **What it contains** | Current account, invisibles, transfers (official and private), compensation of employees, services, income |
| **Time range available** | 1990–91 to present |
| **Download format** | MS Excel / PDF via DBIE; CSV via Dataful mirror |
| **Registration required?** | No |
| **Exact series / column names** | `Invisible (non-merchandise) Account` → `Transfers` → `Private` (Credit, USD million) |
| **Key figures from this source** | **Private transfers credit: $135,460 million** in FY2024–25 (this is the $135.46 billion headline) |

**Download instructions:**
1. Visit https://dbie.rbi.org.in/DBIE/#/dbie/home
2. Navigate: Statistics → External Sector → Balance of Payments → Overall BoP (USD / INR)
3. Select time period and download Excel.

---

## 4. MEA — Diaspora Population Estimates

| Field | Details |
|-------|---------|
| **Source name** | Ministry of External Affairs, Government of India — Population of Overseas Indians |
| **Exact URL** | https://www.mea.gov.in/population-of-overseas-indians |
| **Publication date** | Data as of January 2026 |
| **Data coverage** | Country-wise stock of NRIs and PIOs |
| **What it contains** | Number of Non-Resident Indians (NRIs), Persons of Indian Origin (PIOs), and total Overseas Indians by country |
| **Time range available** | Latest snapshot (no historical time series on this page) |
| **Download format** | HTML table (can copy-paste to Excel) |
| **Registration required?** | No |
| **Exact columns** | `S.No.`, `Country/Territory`, `PIOs`, `NRIs`, `Total Overseas Indians` |
| **Key figures from this source** | Total overseas Indians **35.42 million**; USA **6.08 million**; UAE **4.34 million**; UK **1.28 million**; Saudi Arabia **2.75 million**; Canada **3.25 million** |

**Download instructions:**
1. Open the URL.
2. Copy the HTML table and paste into Excel / Google Sheets.
3. Save as `MEA_Diaspora_2026.csv`.

---

## 5. State-Level Remittance Data — Kerala

| Field | Details |
|-------|---------|
| **Source name** | Kerala Migration Survey 2023 (International Institute of Migration and Development / Gulati Institute of Finance and Taxation) |
| **Exact URL** | https://iimad.org/wp-content/uploads/2024/06/KMS-2023-Report.pdf |
| **Publication date** | 2024 |
| **Data coverage** | Kerala remittances by district, 1998–2023 |
| **What it contains** | Total remittances to Kerala, household remittances, district-wise shares, mode of remittance, macroeconomic impact |
| **Time range available** | 1998 to 2023 |
| **Download format** | PDF |
| **Registration required?** | No |
| **Exact tables needed** | Table 5.3 (Trends in Total Remittances), Table 5.4 (Total Remittances by Districts), Table 5.8 (Mode of Remittances) |
| **Key figures from this source** | Kerala received **₹216,893 crore** in remittances in 2023; remittances as % of NSDP **23.2%**; bank transfer **81.0%**, UPI **13.5%** |

**Download instructions:** Download PDF from URL; extract tables manually or using tabula-py.

---

## 6. State-Level Remittance Data — Maharashtra

| Field | Details |
|-------|---------|
| **Source name** | RBI Sixth Round Remittances Survey 2023–24 (state-wise shares) |
| **Exact URL** | Same as #1: https://rbidocs.rbi.org.in/rdocs/Bulletin/PDFs/03AR190320254C8A48EE0679434B89E59CB5D5CDA361.PDF |
| **Data coverage** | FY2023–24 state-wise shares |
| **What it contains** | Maharashtra received **20.5%** of India's total inward remittances in FY24 |
| **Alternative / deeper data** | Maharashtra Economic Survey / State Level Bankers' Committee (SLBC) reports may have district-level estimates, but no reliable public dataset was located during this search. |

**Note:** Unlike Kerala, Maharashtra does not have a dedicated public migration/remittance survey. The RBI survey is the best available public source for Maharashtra's share.

---

## Data Availability Summary

| Dataset | Freely downloadable | Format | Registration | Quality |
|---------|---------------------|--------|--------------|---------|
| RBI 6th Remittances Survey | Yes | PDF | No | Primary; excellent |
| World Bank remittance data | Yes | CSV/Excel | No | Global benchmark |
| RBI DBIE BoP | Yes | Excel/PDF | No | Primary; official |
| MEA diaspora table | Yes | HTML table | No | Primary; snapshot |
| Kerala Migration Survey | Yes | PDF | No | Primary; detailed |
| Maharashtra state share | Partial (RBI survey only) | PDF | No | Limited state-level detail |

---

## Important Time-Period Caveat ⚠️

The headline **$135.46 billion** figure is for **FY2024–25** (RBI BoP / private transfers, released July 2025).

The **source-country shares** (USA 27.7%, UAE 19.2%, UK 10.8%) and **digital share** (73.5%) are from the **RBI Sixth Remittances Survey covering FY2023–24** (published March 2025).

**Recommendation:** The article should either:
- Lead with the FY25 record total and use FY24 survey shares as the *latest available structural breakdown*, clearly labelled; or
- Focus the analysis entirely on FY24 ($118.7B + full survey detail) and mention the FY25 record as an update.

Mixing FY25 total with FY24 source shares without a footnote would be a factual inconsistency.
