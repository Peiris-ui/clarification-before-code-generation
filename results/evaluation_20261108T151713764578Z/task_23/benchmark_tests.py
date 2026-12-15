def check(candidate):
    # Test case 1
    grid1 = [[1, 4, 7], [2, 5, 1], [8, 3, 6]]
    assert candidate(grid1) == 15, 'Test case 1 failed'

    # Test case 2
    grid2 = [[3, 2, 1], [4, 5, 1], [1, 2, 3]]
    assert candidate(grid2) == 10, 'Test case 2 failed'

    # Test case 3
    grid3 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    assert candidate(grid3) == 30, 'Test case 3 failed'

def test_check():
    check(min_path_sum)
    print('All tests passed')

test_check()
