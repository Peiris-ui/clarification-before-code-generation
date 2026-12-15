def check(candidate):
    assert candidate([(1, 1), (2, 2), (3, 3)]) == 6
    assert candidate([(0, 1), (0, 2)]) == 2

def test_check():
    check(count_plane_sections)

test_check()
