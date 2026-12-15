def check(candidate):
    assert candidate("WWLLWE") == [["3:2"], ["3:2"]]
    assert candidate("WWWWWWWWWWWWLWE") == [["11:0", "2:1"], ["13:1"]]
    assert candidate("WLWLWLWLWLE") == [["5:5"], ["5:5"]]
    assert candidate("LWE") == [["1:1"], ["1:1"]]

def test_check():
    check(calculate_table_tennis_scores)

test_check()
