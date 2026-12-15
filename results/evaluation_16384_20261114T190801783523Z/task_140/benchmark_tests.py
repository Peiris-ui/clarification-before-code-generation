def check(candidate):
    assert candidate(3) == [[1, 2, 3], [8, 9, 4], [7, 6, 5]], "Test failed for n=3!"
    assert candidate(2) == [[1, 2], [4, 3]], "Test failed for n=2!"
    assert candidate(5) == [
        [1, 2, 3, 4, 5],
        [16, 17, 18, 19, 6],
        [15, 24, 25, 20, 7],
        [14, 23, 22, 21, 8],
        [13, 12, 11, 10, 9]
    ], "Test failed for n=5!"

def test_check():
    check(generate_snail_matrix)
    print("All tests passed!")

test_check()
