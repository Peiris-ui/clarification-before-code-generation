def check(candidate):
    assert candidate("Password123!") == "YES"
    assert candidate("short") == "NO"
    assert candidate("LongPasswordWithoutNumbersOrSymbols") == "NO"
    assert candidate("Good@Pass1") == "YES"
    assert candidate("1234567890") == "NO"

def test_check():
    check(is_password_secure)

test_check()
