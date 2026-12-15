def check(candidate):
    assert candidate("ABC") == 15, 'Test Case 1 Failed'
    assert candidate("ABCD") == 64, 'Test Case 2 Failed'
    assert candidate("XYZ") == 15, 'Test Case 3 Failed'

def test_check():
    check(num_tile_possibilities)

test_check()
