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
    terms = []
    
    for i in range(n + 1):
        degree = n - i
        coeff = coeffs[i]
        
        if coeff == 0:
            continue
        
        # Determine sign and absolute value
        is_negative = coeff < 0
        abs_coeff = abs(coeff)
        
        # Build the term without sign
        if degree == 0:
            term = str(abs_coeff)
        elif degree == 1:
            if abs_coeff == 1:
                term = "x"
            else:
                term = f"{abs_coeff}x"
        else:
            if abs_coeff == 1:
                term = f"x^{degree}"
            else:
                term = f"{abs_coeff}x^{degree}"
        
        # Add sign prefix (except for first term)
        if i > 0:
            if is_negative:
                terms.append(f"-{term}")
            else:
                terms.append(f"+{term}")
        else:
            terms.append(term)
    
    return "".join(terms)