def test_count_prime_pairs():
    assert count_prime_pairs(10) == 2
    assert count_prime_pairs(14) == 2
    assert count_prime_pairs(20) == 2
    assert count_prime_pairs(26) == 3
    assert count_prime_pairs(100) == 6
    assert count_prime_pairs(1234) == 25

    print('All tests passed!')

test_count_prime_pairs()
