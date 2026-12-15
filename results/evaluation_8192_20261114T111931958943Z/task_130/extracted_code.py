def evaluate_polish_expression(expression: str) -> float:
    """
    Evaluate a Polish expression and return the result.
    In Polish notation, operators precede their operands. For example, the expression "+ 11.0 12.0" is equivalent to "11.0 + 12.0".
    Supported operators are +, -, *, and /.
    
    Args:
        expression: A string containing a valid Polish expression separated by spaces.
    
    Returns:
        A float representing the result of evaluating the expression.

    Example:
    >>> evaluate_polish_expression("+ 11.0 12.0")
    23.0
    >>> evaluate_polish_expression("* + 2.0 3.0 4.0")
    20.0
    """
    tokens = expression.split()
    stack = []
    operators = {'+', '-', '*', '/'}

    for token in reversed(tokens):
        if token in operators:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                result = a / b
            stack.append(result)
        else:
            stack.append(float(token))

    return stack[0]