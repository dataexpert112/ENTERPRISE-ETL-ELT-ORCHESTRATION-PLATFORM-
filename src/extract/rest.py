import time

import pandas as pd
import requests


class RestExtractor:
    def __init__(self, base_url: str, token: str | None = None, timeout: float = 10):
        self.base_url = base_url
        self.token = token
        self.timeout = timeout

    def extract(self, page_param: str = "page", max_pages: int = 100) -> pd.DataFrame:
        rows = []
        headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
        for page in range(1, max_pages + 1):
            for attempt in range(4):
                try:
                    response = requests.get(
                        self.base_url,
                        params={page_param: page},
                        headers=headers,
                        timeout=self.timeout,
                    )
                    if response.status_code == 429:
                        time.sleep(2 ** attempt)
                        continue
                    response.raise_for_status()
                    payload = response.json()
                    break
                except requests.RequestException:
                    if attempt == 3:
                        raise
                    time.sleep(2 ** attempt)
            page_rows = payload if isinstance(payload, list) else payload.get("results", payload.get("data", []))
            if not page_rows:
                break
            rows.extend(page_rows)
        return pd.DataFrame(rows)
