def check(candidate):
    test_cases = [
        ((2021, 2), 28),
        ((2024, 2), 29),
        ((2021, 4), 30),
        ((2021, 12), 31),
        ((1900, 2), 28),
        ((2000, 2), 29),
    ]
    for (year, month), expected in test_cases:
        result = candidate(year, month)
        print(
            f"Input: Year {year} Month {month}, Expected: {expected}, Result: {result}",
            "(Pass)" if result == expected else "(Fail)"
        )
        assert result == expected, "Test failed. Exiting..."

def test_check():
    check(days_in_month)

test_check()
