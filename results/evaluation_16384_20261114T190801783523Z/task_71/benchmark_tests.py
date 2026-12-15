def check(candidate):
    if candidate([1, 2, 4, 8, 9], 3) != 3:
        raise AssertionError("Test Case 1 failed")
    if candidate([1, 3, 5, 7, 9, 11], 4) != 2:
        raise AssertionError("Test Case 2 failed")
    if candidate([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) != 2:
        raise AssertionError("Test Case 3 failed")
    if candidate([10, 20, 30, 40, 50], 2) != 40:
        raise AssertionError("Test Case 4 failed")
    if candidate([5, 15, 25, 35, 45, 55, 65, 75, 85, 95], 3) != 40:
        raise AssertionError("Test Case 5 failed")

def test_check():
    check(maximum_minimum_distance)

test_check()
