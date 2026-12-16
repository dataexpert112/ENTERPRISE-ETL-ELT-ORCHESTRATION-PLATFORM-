from abc import ABC, abstractmethod
from typing import Iterable

import pandas as pd


class Extractor(ABC):
    @abstractmethod
    def extract(self, **kwargs) -> pd.DataFrame:
        raise NotImplementedError


class CsvExtractor(Extractor):
    def __init__(self, path: str):
        self.path = path

    def extract(self, updated_since=None, updated_column="updated_at") -> pd.DataFrame:
        frame = pd.read_csv(self.path)
        if updated_since is not None and updated_column in frame.columns:
            frame[updated_column] = pd.to_datetime(frame[updated_column], errors="coerce")
            frame = frame.loc[frame[updated_column] > pd.Timestamp(updated_since)]
        return frame


class JsonExtractor(Extractor):
    def __init__(self, path: str):
        self.path = path

    def extract(self, **kwargs) -> pd.DataFrame:
        return pd.read_json(self.path, lines=True)


class ParquetExtractor(Extractor):
    def __init__(self, path: str):
        self.path = path

    def extract(self, **kwargs) -> pd.DataFrame:
        return pd.read_parquet(self.path)
