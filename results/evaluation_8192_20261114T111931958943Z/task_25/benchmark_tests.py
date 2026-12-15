def check(candidate):
    assert candidate("abcabcbb", 2) == 4, "Test Case 1 Failed"
    assert candidate("abaccc", 2) == 4, "Test Case 2 Failed"
    assert candidate("aabbcc", 3) == 6, "Test Case 3 Failed"

def test_check():
    check(longest_substring_length)

test_check()
print("All tests passed")
