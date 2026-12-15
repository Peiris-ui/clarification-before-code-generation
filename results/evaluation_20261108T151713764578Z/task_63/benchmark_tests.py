def check(remove_duplicates_list):
    assert remove_duplicates_list([1, 2, 3, 2, 4, 5, 1]) == [1, 2, 3, 4, 5]
    assert remove_duplicates_list(["apple", "banana", "apple", "cherry"]) == ["apple", "banana", "cherry"]
    assert remove_duplicates_list([]) == []

def test_check():
    check(remove_duplicates_list)

test_check()
