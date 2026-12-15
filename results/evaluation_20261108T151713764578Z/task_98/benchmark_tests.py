def check(candidate):
    assert candidate([1, 2, 3, 4, 5, 6, 7, 8]) == True
    assert candidate([1, 2, 3, 4, 5, 6, 7, 9]) == False
    assert candidate([1, 2, 3, 4, 5, 6, 7, 10]) == True
    assert candidate([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == True

def test_check():
    check(split_array_same_average)

test_check()
print("All tests passed")
