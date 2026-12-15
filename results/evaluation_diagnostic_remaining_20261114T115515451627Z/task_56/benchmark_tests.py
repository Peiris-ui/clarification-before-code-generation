def check(candidate):
    assert candidate([3, 6, 1, 0]) == 1
    assert candidate([1, 2, 3, 4]) == -1
    assert candidate([0, 0, 0, 1]) == 3
    assert candidate([1]) == 0
    assert candidate([5, 1, 5, 0, 2]) == -1

def test_check():
    check(dominant_index)

test_check()
