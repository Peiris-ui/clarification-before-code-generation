def check(candidate):
    assert candidate("aaabbbccc") == True, "Test 1 Failed"
    assert candidate("madamracecar") == False, "Test 2 Failed"
    assert candidate("abacaba") == True, "Test 3 Failed"
    print("All tests passed")

def test_check():
    check(is_divisible_into_three_palindromes)

test_check()
