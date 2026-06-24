from pathlib import Path

import pandas as pd


RAW_DIR = Path("data/raw")
CLEAN_DIR = Path("data/clean")
OUTPUT_PATH = CLEAN_DIR / "master.parquet"


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )
    return df


def find_date_column(df: pd.DataFrame) -> str | None:
    for column in df.columns:
        if any(token in column for token in ["date", "month", "year", "time"]):
            converted = pd.to_datetime(df[column], errors="coerce")
            if converted.notna().sum() > 0:
                df[column] = converted
                return column
    return None


def monthly_numeric_frame(path: Path) -> pd.DataFrame:
    df = standardize_columns(pd.read_csv(path))
    date_column = find_date_column(df)
    if date_column is None:
        raise ValueError(f"No usable date column found in {path.name}.")

    numeric = df.select_dtypes(include="number").copy()
    numeric["month"] = df[date_column].dt.to_period("M").dt.to_timestamp()
    monthly = numeric.groupby("month", as_index=False).mean(numeric_only=True)

    source_prefix = path.stem.lower().replace(" ", "_")
    rename_map = {
        column: f"{source_prefix}_{column}"
        for column in monthly.columns
        if column != "month"
    }
    return monthly.rename(columns=rename_map)


def main() -> None:
    files = sorted(RAW_DIR.glob("*.csv"))
    if not files:
        raise FileNotFoundError("Add CSV files to data/raw before merging.")

    frames = [monthly_numeric_frame(path) for path in files]
    master = frames[0]
    for frame in frames[1:]:
        master = master.merge(frame, on="month", how="outer")

    master = master.sort_values("month").reset_index(drop=True)
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    master.to_parquet(OUTPUT_PATH, index=False)

    print(f"Merged {len(files)} files into {OUTPUT_PATH}")
    print(f"shape: {master.shape[0]:,} rows x {master.shape[1]:,} columns")


if __name__ == "__main__":
    main()
