def check(candidate):
    assert candidate(6, 3) == [2, 2, 2]
    assert candidate(8, 3) == [2, 3, 3]
    assert candidate(10, 2) == [5, 5]
    assert candidate(7, 3) == [2, 2, 3]

def test_check():
    check(max_product_partition)

test_check()
