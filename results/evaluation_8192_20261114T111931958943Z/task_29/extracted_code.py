from typing import List
from datetime import datetime

def parse_date(date_str: str) -> List[int]:
    dt = datetime.strptime(date_str, "%d %b %Y")
    return [dt.day, dt.month, dt.year]