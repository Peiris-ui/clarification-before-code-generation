def check(candidate):
    assert candidate("1234") == "cege"
    assert candidate("4312") == "gdcf"

def test_check():
    check(generate_close_friend_string)

test_check()
