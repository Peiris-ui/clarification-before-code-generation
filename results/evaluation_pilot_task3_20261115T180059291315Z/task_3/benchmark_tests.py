def check(candidate):
    assert candidate("Fast cars, smooth drives") == ("smooth", "Fast")
    assert candidate("Sunshine brings happiness") == ("happiness", "brings")
    assert candidate("A") == ("A", "A")  # Edge case: Only one word
    assert candidate("Every cloud has a silver lining") == ("silver", "a")

def test_check():
    check(find_longest_and_shortest_word)

test_check()
