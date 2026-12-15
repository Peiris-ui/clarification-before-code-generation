def check(candidate):
    assert candidate([[1, 0], [0, 1]], [[0, 1], [1, 0]]) == True, "Test case 1 Failed"
    assert candidate([[0, 1], [1, 1]], [[1, 0], [0, 1]]) == False, "Test case 2 Failed"
    assert candidate([[1, 1, 0], [0, 0, 1], [0, 1, 0]], [[0, 0, 1], [1, 1, 0], [0, 1, 0]]) == False, "Test case 3 Failed"
    assert candidate([[1, 1], [1, 0]], [[0, 1], [1, 1]]) == True, "Test case 4 Failed"
    assert candidate([[0, 0], [0, 0]], [[0, 0], [0, 0]]) == True, "Test case 5 Failed"
    assert candidate([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [[0, 0, 1], [0, 1, 0], [1, 0, 0]]) == True, "Test case 6 Failed"
    assert candidate([[1, 0, 1], [0, 1, 0], [1, 0, 1]], [[1, 0, 1], [0, 1, 0], [1, 0, 1]]) == True, "Test case 7 Failed"

def test_check():
    check(can_be_equal_by_rotation)

test_check()
