def days_in_month(year: int, month: int) -> int:
    """
    Returns the number of days in a given month of a specified year.
    The function takes into account leap years.
    >>> days_in_month(2021, 2)
    28
    >>> days_in_month(2024, 2)
    29
    >>> days_in_month(2021, 4)
    30
    >>> days_in_month(2021, 12)
    31
    """
    if month == 2:
        is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
        return 29 if is_leap else 28
    
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return days[month - 1]