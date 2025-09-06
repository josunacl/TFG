import re
from datetime import datetime
import pandas as pd

def parse_fecha(valor):
    if isinstance(valor, (int, float)) and valor > 1e12:
        return pd.to_datetime(valor, unit="ms", errors="coerce")
    if isinstance(valor, str):
        if re.match(r"^\d{4}T\d$", valor):
            year, q = valor.split("T")
            month = (int(q)-1) * 3 + 1
            return datetime(int(year), month, 1)
        if re.match(r"^\d{4}M\d{2}$", valor):
            return datetime.strptime(valor, "%YM%m")
        if re.match(r"^\d{4}$", valor):
            return datetime(int(valor), 1, 1)
    return pd.to_datetime(valor, errors="coerce")
