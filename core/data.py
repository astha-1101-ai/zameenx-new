"""Loading, validating and searching the land-record CSV. No Streamlit code here."""
from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "land_records.csv"
REQUIRED_COLUMNS = ["khasra_no", "village", "owner", "area_sqft", "land_type",
                    "mutation_status", "litigation", "mortgage", "heirs", "lat", "lon"]
OPTIONAL_COLUMNS = {"district": "Not specified", "tehsil": "Not specified"}


class DataError(Exception):
    """Raised when the CSV is missing or malformed. The message is safe to show to users."""


def load_records(path=DATA_FILE):
    try:
        df = pd.read_csv(path, dtype={"khasra_no": str}, encoding="utf-8-sig")
    except FileNotFoundError:
        raise DataError(f"Land record file not found: {Path(path).name}")
    except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeDecodeError) as exc:
        raise DataError(f"Land record file could not be read ({exc.__class__.__name__}).")

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise DataError("Land record file is missing columns: " + ", ".join(missing))
    for col, default in OPTIONAL_COLUMNS.items():
        if col not in df.columns:
            df[col] = default

    for col in ("khasra_no", "village", "tehsil", "district", "owner", "land_type",
                "mutation_status", "litigation", "mortgage"):
        df[col] = df[col].astype(str).str.strip()
    for col in ("area_sqft", "heirs", "lat", "lon"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    if df[["khasra_no", "area_sqft", "heirs", "lat", "lon"]].isna().any().any():
        raise DataError("Land record file has blank or non-numeric values in key columns.")
    df["area_sqft"] = df["area_sqft"].astype(int)
    df["heirs"] = df["heirs"].astype(int)
    return df.reset_index(drop=True)


def find_record(df, khasra_no):
    khasra_no = (khasra_no or "").strip().lower()
    if not khasra_no:
        return None
    match = df[df["khasra_no"].str.strip().str.lower() == khasra_no]
    return None if match.empty else match.iloc[0]


def search_records(df, khasra="", district="", tehsil=""):
    """Partial match on khasra number; exact match on district and tehsil (blank = any)."""
    out = df
    khasra = (khasra or "").strip().lower()
    if khasra:
        out = out[out["khasra_no"].str.lower().str.contains(khasra, regex=False)]
    if district:
        out = out[out["district"] == district]
    if tehsil:
        out = out[out["tehsil"] == tehsil]
    return out


def dataset_stats(df):
    """Real numbers computed from the CSV, used on the homepage."""
    return {
        "records": len(df),
        "villages": df["village"].nunique(),
        "districts": df["district"].nunique(),
        "litigation": int((df["litigation"].str.lower() == "yes").sum()),
        "mortgage": int((df["mortgage"].str.lower() == "yes").sum()),
        "pending_mutation": int((df["mutation_status"].str.lower() == "pending").sum()),
    }
