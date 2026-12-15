def check(candidate):
    assert candidate(["Hello", "Alaska", "Dad", "Peace"]) == ["Alaska", "Dad"]
    assert candidate(["omk"]) == []
    assert candidate(["adsdf", "sfd"]) == ["adsdf", "sfd"]
    print("Pass")

def test_check():
    check(find_words_same_row)

test_check()
