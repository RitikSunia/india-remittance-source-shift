# Project 3: Data Journalism

Portfolio project for a data-led article using public datasets, reproducible analysis, and publication-quality charts.

## Current Status

Project scaffold is ready. Add source CSV files to `data/raw/`, then run the scripts in order.

## Workflow

1. Collect and merge data:
   ```powershell
   python 01_collect_merge.py
   ```
2. Explore and compute article metrics in `notebooks/02_analysis.ipynb`.
3. Generate charts:
   ```powershell
   python 03_charts.py
   ```

## Structure

- `data/raw/` - downloaded primary datasets
- `data/clean/` - merged monthly master dataset
- `notebooks/` - analysis notebook
- `outputs/charts/` - PNG and SVG chart exports
- `outputs/findings.csv` - reusable findings for article writing
- `reports/` - article drafts and publication materials
