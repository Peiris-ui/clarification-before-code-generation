def check(candidate):
    assert candidate("abc123def45ghi6") == [123, 45, 6]
    assert candidate("no numbers") == []
    assert candidate("year2023") == [2023]
    assert candidate("1a2b3c") == [1, 2, 3]
    assert candidate("") == []

def test_check():
    check(extract_numbers)

test_check()
