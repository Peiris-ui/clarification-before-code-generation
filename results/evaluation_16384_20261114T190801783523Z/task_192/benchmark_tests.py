def check(candidate):
    assert candidate(567) == "Five Hundred Sixty Seven"
    assert candidate(123456) == "One Hundred Twenty Three Thousand Four Hundred Fifty Six"
    assert candidate(987654321) == "Nine Hundred Eighty Seven Million Six Hundred Fifty Four Thousand Three Hundred Twenty One"

def test_check():
    check(number_to_words)

test_check()
