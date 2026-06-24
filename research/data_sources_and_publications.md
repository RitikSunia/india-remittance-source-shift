# Project 3 — Data Sources, Citations & Publication Targets

> KIMI research output | Phase 2: Data Source Inventory  
> Primary angle: **Remittance Trends — The Structural Shift in India's Diaspora Dollars**

---

## Primary Datasets

### 1. RBI Sixth Remittances Survey (FY2023–24)
**What it covers:** India's inward remittances by source country, channel (digital vs. formal), and recipient state.

**Key stats already identified**
- FY24 total inward remittances (survey): **$118.7 billion**.
- Source-country shares (FY24 vs. FY16–17):
  - USA: 27.7% (up from 22.9%)
  - UK: 10.8% (up from 3.0–3.4%)
  - UAE: 19.2% (down from 26.9%)
  - Saudi Arabia: 6.7%
  - Advanced economies combined: **51.2%**
  - GCC combined: **37.9%**
- Digital channels: **73.5%** of MTO transactions.
- Top recipient states: Maharashtra (20.5%), Kerala (19.7%), Tamil Nadu (10.4%).

**Exact URLs**
- RBI Bulletin article page: https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=23260
- Direct PDF: https://rbidocs.rbi.org.in/rdocs/Bulletin/PDFs/03AR190320254C8A48EE0679434B89E59CB5D5CDA361.PDF
- Citation: Gajbhiye, D. et al., "Changing Dynamics of India's Remittances – Insights from the Sixth Round of India's Remittances Survey," *RBI Bulletin*, 19 March 2025.

**How to extract data:** Download the PDF and copy Tables/Charts 3, 5, 8, and the state-wise appendix. Use a PDF table extractor (e.g. Tabula, `pdfplumber`, or Claude/Codex helper script) to convert Charts 3 and 8 into CSV.

---

### 1b. RBI Balance of Payments — Time-Series (FY2024–25 headline total)
**What it covers:** Quarterly and annual "private transfers" (credit), the BoP line item that captures inward remittances.

**Key stat already identified**
- FY25 gross inward remittances: **$135.46 billion** (+14% YoY).

**Exact URLs / paths**
- RBI Database on Indian Economy (DBIE): https://data.rbi.org.in/DBIE/#/dbie/home
- Navigate: **Publication → Time-Series Publications → Handbook of Statistics on the Indian Economy → PART II: ANNUAL SERIES → EXTERNAL SECTOR**  
  or directly: https://data.rbi.org.in/DBIE/#/dbie/reports/Publication/Time-Series%20Publications/Handbook%20of%20Statistics%20on%20the%20Indian%20Economy
- Look for table: **"Balance of Payments — Current Account"** → row: **Private Transfers (Credit)** (US$ billion).
- Alternative quarterly table: **"BoP — Current Account"** under External Sector → Secondary Income → Private Transfers.

**Series guidance:** There is no single public "series code" for private transfers in the DBIE search UI; the value is located in the Handbook of Statistics PDF/Excel under Current Account → Private Transfers (Credit). Download the Excel file and filter for "Private Transfers".

**Press corroboration**
- Economic Times: https://m.economictimes.com/nri/invest/diaspora-remittances-hit-new-record-at-135-46-bn-in-fy25/articleshow/122144367.cms
- All India Radio / PIB: https://newsonair.gov.in/remittances-by-indians-working-abroad-scale-record-high-of-135-billion-in-fy25/

---

### 2. World Bank / KNOMAD Bilateral Remittance Matrix
**What it covers:** Country-to-country remittance corridors, global rankings, and cost of remittances.

**Key stats already identified**
- India remained the world's top remittance recipient in calendar year 2024 with **$129.1 billion** (14.3% of global remittances).
- Major corridors to India: USA → India (~$37–38B), Gulf → India (~$50–55B combined UAE + Saudi).
- South Asia remains cheapest receiving region (~4.80% average fees).

**Exact URLs**
- World Bank Migration and Remittances Data portal: https://www.worldbank.org/en/topic/migrationremittancesdiasporaissues/brief/migration-remittances-data
- Prosperity Data360 dataset page (indicator WB.KNOMAD.BRE): https://prosperitydata360.worldbank.org/en/dataset/WB+KNOMAD
- KNOMAD bilateral remittance matrix Excel download (2021 vintage, used for corridor estimates): https://thedocs.worldbank.org/en/doc/cf8eee7ff5029398f75e897b342e7320-0050122023/related/WB-KNOMAD.xlsx
- Metadata PDF: https://data360files.worldbank.org/data360-data/metadata/WB_KNOMAD/WB_KNOMAD_BRE.pdf

**How to use:** Open the Excel file, filter `Recipient` = **India** and `Year` = latest available. Read the `Value` column (US$ million) for source-country corridors. Note: KNOMAD bilateral estimates are **model-based allocations**, not official country-reported flows; use them for context and cross-check against RBI survey shares.

---

### 3. Ministry of External Affairs — Diaspora Data
**What it covers:** Indian diaspora size by country (NRIs and PIOs/OCIs), migration stocks.

**Key stats already identified**
- Total Indian diaspora: **35.42 million** (as of May/November 2024).
- Breakdown: 15.85 million NRIs + 19.57 million PIOs/OCIs.
- Key countries: USA 5.41M, UAE 3.57M, Malaysia 2.91M, Canada 2.88M, Saudi Arabia 2.46M, UK 1.86M.

**Exact URLs**
- MEA "Population of Overseas Indians" page: https://www.mea.gov.in/population-of-overseas-indians
- Direct HTML table is on the page; copy-paste into Excel/Google Sheets or use a browser table-scraper.
- The page is updated periodically (last observed update: 2024/2025).

---

### 4. Central Bank Data from Source Countries
**Useful for cross-checking corridor values**
- US Federal Reserve / BEA
- UAE Central Bank
- Saudi Arabian Monetary Authority
- Bank of England

**Application:** Cross-verify RBI's source-country shares with sending-country outflow data where possible.

---

### 5. Indian State-Level Data
**What it covers:** State-wise remittance receipts and migration outflows.

**Key stats already identified**
- Maharashtra: 20.5% of total inward remittances (RBI Sixth Survey, FY24)
- Kerala: 19.7%
- Tamil Nadu: 10.4%
- Karnataka, Delhi, Punjab, Gujarat, Andhra Pradesh, Telangana: remaining significant shares

**Exact URLs / sources**
- **RBI Sixth Remittances Survey** (PDF above) — state-wise share table.
- **Kerala Migration Survey 2023** — state-level emigration and remittance estimates.
  - Portal: https://www.emigration.kerala.gov.in/kerala-migration-survey
  - Summary reports are usually published by the Centre for Development Studies (CDS), Thiruvananthapuram.
- **Kerala Economic Review** (annual) — state GDP, remittance estimates, emigration trends.
  - Portal: https://kerala.gov.in/economic-review
- **Maharashtra Economic Survey** — state-level migration/remittance context.
  - Portal: https://www.maharashtra.gov.in/Pages/government-economicsurvey.aspx

**How to use:** The RBI survey gives the only all-India state-wise remittance-share table. Kerala-specific studies add depth on Gulf returnees, household remittance dependence, and sectoral impacts.

---

## Supporting Citations (5–8 Required)

### Think-Tank / Academic
1. **World Bank — India Country Economic Memorandum 2024**
   - URL: https://thedocs.worldbank.org/en/doc/400139d320ead96a0ec624d3608d9b56-0310012025/original/India-Country-Economic-Memorandum-2024-0227c.pdf
   - Use: Context on state-level divergence and migration/remittances if referenced.

2. **World Bank — The Remittance Market in India (older but foundational)**
   - URL: https://documents1.worldbank.org/curated/en/785341468269661757/pdf/662350PUB0EPI000India09780821389720.pdf
   - Use: Historical context on how remittances became India's dominant external flow.

3. **ILO — India Employment Report 2024**
   - URL: https://www.ilo.org/s