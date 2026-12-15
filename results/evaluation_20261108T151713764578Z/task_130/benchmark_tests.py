def check(candidate):
    assert candidate("* + 11.0 12.0 + 24.0 35.0") == 1357.0
    assert candidate("+ 2.0 2.0") == 4.0
    assert candidate("- 10.0 5.0") == 5.0

    # Testcase 1
    expression1 = "+ 11.0 12.0"
    result1 = candidate(expression1)
    assert result1 == 23.0

    # Testcase 2
    expression2 = "* + 2.0 3.0 4.0"
    result2 = candidate(expression2)
    assert result2 == 20.0

def test_check():
    check(evaluate_polish_expression)

test_check()
