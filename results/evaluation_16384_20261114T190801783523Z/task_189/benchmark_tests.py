def check(candidate):
    assert candidate([36, 38, 40, 42]) == 38
    assert candidate([10, 15, 21, 22]) == 22
    assert candidate([7, 11, 13, 19]) == 19
    assert candidate([2, 3, 5, 7]) == 7

def test_check():
    check(max_prime_factor_in_list)

test_check()
