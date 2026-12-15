def check(candidate):
    # Helper for floating point comparison
    def approx_equal(a, b, tol=1e-2):
        return abs(a - b) < tol

    assert approx_equal(candidate([[1, 0, 1], [0, 1, 0], [1, 0, 1]], [[1, 1, 0], [0, 1, 0], [1, 0, 1]]), 77.78)
    assert approx_equal(candidate([[1, 0], [0, 1]], [[0, 1], [1, 0]]), 0.0)
    assert approx_equal(candidate([[1, 1], [1, 1]], [[1, 1], [1, 1]]), 100.0)
    assert approx_equal(candidate([[0, 0], [0, 0]], [[1, 1], [1, 1]]), 0.0)

def test_check():
    check(calculate_image_similarity)

test_check()
