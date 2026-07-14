from typing import Iterable, Any
import pandas as pd


def enumerator(values: Iterable[str]) -> dict[str, int]:
    return {value: index for index, value in enumerate(values)}

def columns_mapper(columns_str: list[str], df: pd.DataFrame) -> dict[Any, dict[str, int]]:
    return {col: enumerator(df[col].unique()) for col in columns_str}

def convert_x(df: pd.DataFrame, mapper: dict[str, dict[str, int]]) -> pd.DataFrame:
    result = df.copy()
    for col, mapping in mapper.items():
        result[col] = result[col].map(mapping)
    return result