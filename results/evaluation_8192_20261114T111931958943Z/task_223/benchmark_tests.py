def check(candidate):
    assert candidate([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert candidate([2, 4], [1, 2, 3, 4]) == [3, -1]
    assert candidate([1, 3], [3, 1]) == [-1, -1]
    assert candidate([], [1, 2, 3, 4]) == []
    assert candidate([1, 2], [1, 2, 3]) == [2, 3]
    print("Pass")

def test_check():
    check(next_greater_element)

test_check()
