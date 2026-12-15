def check(candidate):
    assert candidate(["cat", "bt", "hat", "tree"], "atach") == 6
    assert candidate(["hello", "world", "leetcode"], "welldonehoneyr") == 10
    assert candidate(["apple", "orange", "banana"], "aabbcc") == 0
    assert candidate(["abc", "de", "fgh"], "abcdefgh") == 8
    assert candidate(["a", "b", "c"], "abc") == 3

def test_check():
    check(sum_of_words_you_know)

test_check()
