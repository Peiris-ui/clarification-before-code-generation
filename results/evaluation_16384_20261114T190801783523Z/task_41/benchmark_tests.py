def check(candidate):
    # Test case 1: Normal case
    assert candidate('abcs-w1234-9s-4zz', 1, 2, 1) == 'abcsttuuvvw1234556677889s-4zz'

    # Test case 2: With numbers, order preserved
    assert candidate('3-6', 1, 1, 1) == '3456'

    # Test case 3: Mixed characters, inverse order with stars
    assert candidate('a-d-d', 2, 3, 2) == 'aCCCBBBd-d'

def test_check():
    check(expand_string)

test_check()
