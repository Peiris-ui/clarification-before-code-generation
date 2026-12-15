from typing import List

def find_narcissistic_numbers() -> List[int]:
    """
    Finds all Narcissistic (or Armstrong) numbers between 100 and 999.
    A Narcissistic number is a three-digit number where the sum of the cubes of its digits equals the number itself.
    For example, 153 is a Narcissistic number because 153 = 1^3 + 5^3 + 3^3.

    Returns:
        A list of integers containing all the Narcissistic numbers between 100 and 999.

    Example:
        >>> find_narcissistic_numbers()
        [153, 370, 371, 407]
    """
    result = []
    for num in range(100, 1000):
        if sum(int(d) ** 3 for d in str(num)) == num:
            result.append(num)
    return result