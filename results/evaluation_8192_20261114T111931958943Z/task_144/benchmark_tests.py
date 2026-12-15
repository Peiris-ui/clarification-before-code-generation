def check(candidate):
    result = candidate("barfoothefoobarman", ["foo", "bar"])
    assert result == [0, 9]

    result = candidate("wordgoodgoodgoodbestword", ["word", "good", "best", "word"])
    assert result == []

    result = candidate("abcabcabc", ["abc", "abc"])
    assert result == [0, 3]

    result = candidate("abcd", ["ab", "cd"])
    assert result == [0]

    result = candidate("abcd", ["cd", "ab"])
    assert result == [0]

    result = candidate("abababab", ["ab", "ba"])
    assert result == []

    result = candidate("abcdef", ["gh", "ij"])
    assert result == []

def test_check():
    check(find_concatenated_substrings)

test_check()
