from solution import Solution

s = Solution()

# Run enough iterations to get meaningful samples
for _ in range(100):
    s.longestPalindrome("babad")
    s.longestPalindrome("cbbd")
    s.longestPalindrome("racecar")
    s.longestPalindrome("abccba")
    s.longestPalindrome("a" * 600 + "b" * 400)
