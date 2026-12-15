def check(candidate):
    assert candidate("abcdefg", "abcdef") == 1
    assert candidate("abcfbc", "abfcab") == 3
    assert candidate("programming", "contest") == 10
    assert candidate("ab", "ab") == 0
    assert candidate("mnklj", "jlknm") == 4

def test_check():
    check(calculate_string_distance)

test_check()
