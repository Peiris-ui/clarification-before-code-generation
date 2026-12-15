def check(candidate):
    assert candidate("error") == ("Lucky Word", 2)
    assert candidate("olympic") == ("No Answer", 0)
    assert candidate("programming") == ("No Answer", 0)
    assert candidate("banana") == ("Lucky Word", 2)

def test_check():
    check(is_lucky_word)

test_check()
