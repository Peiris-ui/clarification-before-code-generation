def check(candidate):
    assert candidate([(90, 90, 90), (85, 95, 90), (80, 100, 91)]) == 2
    assert candidate([(100, 100, 100), (92, 95, 98), (85, 90, 95)]) == 0
    assert candidate([(100, 95, 90), (95, 90, 85), (90, 85, 80)]) == 0
    assert candidate([(100, 100, 100), (80, 80, 80)]) == 0
    assert candidate([(100, 100, 100), (100, 100, 99), (101, 100, 99)]) == 3

def test_check():
    check(find_equal_opponents)

test_check()
