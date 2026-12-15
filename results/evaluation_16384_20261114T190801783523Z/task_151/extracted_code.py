from typing import List

def polynomial_to_string(n: int, coeffs: List[int]) -> str:
    """
    Converts a list of polynomial coefficients into a formatted string representation.

    The function takes in the highest degree `n` of the polynomial and a list of coefficients `coeffs`,
    which are ordered from the highest degree term to the constant term. It returns a string that
    represents the polynomial with the following rules:
    - Terms with a coefficient of zero are omitted.
    - The sign of each term is determined (+ for positive, - for negative), with no leading '+' for the first term.
    - The absolute value of the coefficient is shown unless it's 1 and the term includes the variable `x`.
    - The variable part is formatted based on its degree; `x^degree` for degree > 1, `x` for degree 1, and
      nothing for degree 0 (constant term).
    - Terms are joined without additional spaces, starting with the highest degree term.

    Args:
        n (int): The highest degree of the polynomial.
        coeffs (List[int]): A list of coefficients, starting with the coefficient of the highest degree term.

    Returns:
        str: The string representation of the polynomial.
    """
    result = []
    
    for i in range(n + 1):
        degree = n - i
        coeff = coeffs[i]
        
        if coeff == 0:
            continue
        
        # Determine sign
        if coeff > 0:
            sign = "+"
        else:
            sign = "-"
        
        # Get absolute value of coefficient
        abs_coeff = abs(coeff)
        
        # Build term
        term = ""
        
        # Add coefficient (unless it's 1 and degree > 0)
        if abs_coeff != 1 or degree == 0:
            term += str(abs_coeff)
        
        # Add variable part
        if degree > 1:
            term += "x^" + str(degree)
        elif degree == 1:
            term += "x"
        # else degree == 0, no variable
        
        # For first non-zero term, don't add leading '+'
        if result and sign == "+":
            pass  # Don't add the plus sign for positive terms after the first
        elif not result or sign != "+":
            term = sign + term
        
        result.append(term)
    
    return "".join(result)