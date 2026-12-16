import pandas as pd
from pandas.api.types import is_numeric_dtype


def clean_text(frame: pd.DataFrame) -> pd.DataFrame:
    result = frame.copy()
    for column in result.select_dtypes(include="object").columns:
        result[column] = result[column].where(result[column].isna(), result[column].astype(str).str.strip())
    return result


def standardize_timestamps(frame: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    result = frame.copy()
    for column in columns:
        if column in result:
            result[column] = pd.to_datetime(result[column], errors="coerce")
    return result


def deduplicate(frame: pd.DataFrame, key: str, updated_column: str | None = None) -> pd.DataFrame:
    result = frame.drop_duplicates(subset=[key], keep="last")
    if updated_column and updated_column in result:
        result = result.sort_values(updated_column).drop_duplicates(subset=[key], keep="last")
    return result.reset_index(drop=True)


def coerce_numeric(frame: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    result = frame.copy()
    for column in columns:
        if column in result:
            result[column] = pd.to_numeric(result[column], errors="coerce")
    return result
