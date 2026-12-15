import re
from typing import List

def extract_numbers(string: str) -> List[int]:
    """
    This function extracts all the numbers from a given string.
    The numbers in the string are assumed to be non-negative integers separated by non-digit characters.
    The function returns a list of integers found in the string.
    If there are no numbers in the string, it returns an empty list.

    Example:
    >>> extract_numbers("abc123def45ghi6")
    [123, 45, 6]
    >>> extract_numbers("no numbers")
    []
    """
    matches = re.findall(r'\d+', string)
    return [int(num) for num in matches]