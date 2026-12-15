from typing import List
from datetime import datetime

def parse_date(date_str: str) -> List[int]:
    """Parse a date string in the format 'DD MMM YYYY' and return a list [day, month, year].

    Example:
    >>> parse_date("16 Aug 1980")
    [16, 8, 1980]
    """
    dt = datetime.strptime(date_str, "%d %b %Y")
    return [dt.day, dt.month, dt.year]