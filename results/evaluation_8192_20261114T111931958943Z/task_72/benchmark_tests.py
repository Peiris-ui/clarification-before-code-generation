def check(candidate):
    expected = [153, 370, 371, 407]
    nums = candidate()
    assert len(nums) == len(expected)
    for i in range(len(nums)):
        assert nums[i] == expected[i]

def test_check():
    check(find_narcissistic_numbers)

test_check()
