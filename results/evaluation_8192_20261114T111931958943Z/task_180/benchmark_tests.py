def check(candidate):
    assert candidate("ABBA") == 4
    assert candidate("12ABBA") == 4
    assert candidate("A") == 1
    assert candidate("ABAKK") == 3
    assert candidate("51233214") == 6
    assert candidate("abaaab") == 5

def test_check():
    check(find_longest_palindrome)
    print('All tests passed!')

test_check()
