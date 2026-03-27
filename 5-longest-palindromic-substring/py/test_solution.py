# /// script
# dependencies = [
#   "pytest",
# ]
# ///

import pytest
from solution import Solution

s = Solution()

def test_aba():
    assert s.longestPalindrome("aba") == "aba"

def test_example_1():
    # "bab" and "aba" are both valid
    assert s.longestPalindrome("babad") in ("bab", "aba")


def test_example_2():
    assert s.longestPalindrome("cbbd") == "bb"

def test_example_3():
    assert s.longestPalindrome("abb") == "bb"

def test_example_4():
    assert s.longestPalindrome("bba") == "bb"
    
def test_example_5():
    assert s.longestPalindrome("abbcccba") == "bcccb"


def test_single_char():
    assert s.longestPalindrome("a") == "a"


def test_all_same():
    assert s.longestPalindrome("aaaa") == "aaaa"


def test_odd_palindrome():
    assert s.longestPalindrome("racecar") == "racecar"


def test_even_palindrome():
    assert s.longestPalindrome("abccba") == "abccba"


def test_palindrome_in_middle():
    assert s.longestPalindrome("xyzabacba") == "aba"


def test_no_palindrome_longer_than_1():
    # every char is unique — any single char is valid
    result = s.longestPalindrome("abcd")
    assert len(result) == 1 and result in "abcd"


if __name__ == "__main__":
    import sys
    sys.exit(pytest.main([__file__, "-v"]))
    #sys.exit(pytest.main([__file__, "-v", "-k", "test_aba"]))
