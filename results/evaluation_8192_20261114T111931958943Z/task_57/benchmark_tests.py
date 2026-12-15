def check(candidate):
    assert candidate(["gin", "zen", "gig", "msg"]) == 2
    assert candidate(["a", "b", "c", "d"]) == 4
    assert candidate(["cab", "abc", "bca"]) == 3

def test_check():
    check(unique_morse_representations)

test_check()
