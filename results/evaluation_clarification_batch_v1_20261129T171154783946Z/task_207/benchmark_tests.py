def check(candidate):
    assert candidate("5 0 5 0") == 0
    assert candidate("5 5 5 5 5 5 5 5 0 5 5") == 5555555550
    assert candidate("5 5") == -1
    assert candidate("0 0 0") == 0
    assert candidate("5 5 5 5 5 5 5 5 5 0") == 5555555550

def test_check():
    check(arrange_cards_for_max_number)

test_check()
