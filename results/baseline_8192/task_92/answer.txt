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
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            return 29
        else:
            return 28
    else:
        raise ValueError("Invalid month")