def check(candidate):
    assert candidate("16 Aug 1980") == [16, 8, 1980]
    assert candidate("1 Jan 2023") == [1, 1, 2023]
    assert candidate("25 Dec 1999") == [25, 12, 1999]
    assert candidate("31 Oct 2025") == [31, 10, 2025]
    assert candidate("20 Feb 2010") == [20, 2, 2010]

def test_check():
    check(parse_date)

test_check()
