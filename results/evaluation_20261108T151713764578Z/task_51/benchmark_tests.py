def check(candidate):
    # calculates total elevator time for a given trip
    assert candidate([2, 3]) == 42
    assert candidate([1, 5, 2]) == 68

    # handles a single passenger
    assert candidate([3]) == 36

    # handles passengers to the same floor
    assert candidate([2, 2, 2]) == 28

def test_check():
    check(total_time)

test_check()
