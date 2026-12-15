def check(candidate):
    result1 = candidate("aabb")
    assert "abba" in result1
    assert "baab" in result1

    result2 = candidate("abc")
    assert result2 == [] or len(result2) == 0

    result3 = candidate("aabbc")
    assert "abcba" in result3
    assert "bacab" in result3

def test_check():
    check(generate_palindromes)

test_check()
