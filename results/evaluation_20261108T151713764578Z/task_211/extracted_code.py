from typing import List

def find_missing_number(numbers: List[int]) -> int:
    """
    Finds the missing number in a sequence that was originally an arithmetic progression.

    The input is a list of three integers, representing the remaining numbers of the sequence after one number is lost. The function returns the missing number. The original sequence of four numbers was in arithmetic progression.

    Examples:
    >>> find_missing_number([3, 7, 5])
    1 # the function returns 1 or 9, since the sequence could have been [1, 3, 5, 7] or [3, 5, 7, 9].
    >>> find_missing_number([20, 14, 8])
    26 # the function returns 26 or 2, since the sequence could have been [2, 8, 14, 20] or [8, 14, 20, 26].
    """
    sorted_numbers = sorted(numbers)
    
    diff1 = sorted_numbers[1] - sorted_numbers[0]
    diff2 = sorted_numbers[2] - sorted_numbers[1]
    
    if diff1 == diff2:
        # Missing number is either before the first or after the last
        return sorted_numbers[0] - diff1
    elif diff1 > diff2:
        # Missing number is between first and second
        return sorted_numbers[0] + diff2
    else:
        # Missing number is between second and third
        return sorted_numbers[1] + diff1