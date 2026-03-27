# /// script
# dependencies = [
#   "pytest",
# ]
# ///

import pytest
from solution import Solution

s = Solution()


def test_example_1():
    assert s.lengthOfLongestSubstring("abcabcbb") == 3


def test_example_2():
    assert s.lengthOfLongestSubstring("bbbbb") == 1


def test_example_3():
    assert s.lengthOfLongestSubstring("pwwkew") == 3


def test_dvdf():
    assert s.lengthOfLongestSubstring("dvdf") == 3

def test_abba():
    assert s.lengthOfLongestSubstring("abba") == 2


def test_empty_string():
    assert s.lengthOfLongestSubstring("") == 0


def test_single_char():
    assert s.lengthOfLongestSubstring("a") == 1


def test_all_unique():
    assert s.lengthOfLongestSubstring("abcdef") == 6


def test_spaces_and_symbols():
    assert s.lengthOfLongestSubstring("a b") == 3


if __name__ == "__main__":
    import sys

    sys.exit(pytest.main([__file__, "-v"]))
