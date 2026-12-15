from typing import List

def polynomial_to_string(n: int, coeffs: List[int]) -> str:
    result = []
    first_term = True
    
    for i in range(len(coeffs)):
        coeff = coeffs[i]
        degree = n - i
        
        if coeff == 0:
            continue
        
        if coeff < 0:
            sign = '-'
            val = abs(coeff)
        else:
            sign = '+'
            val = coeff
        
        if degree > 1:
            var_part = f'x^{degree}'
        elif degree == 1:
            var_part = 'x'
        else:
            var_part = ''
        
        term_str = f'{val}{var_part}'
        
        if first_term:
            if sign == '+':
                result.append(term_str)
            else:
                result.append(sign + term_str)
            first_term = False
        else:
            result.append(sign + term_str)
    
    return ''.join(result) if result else '0'