import math

try:
    profile  # injected by kernprof at runtime
except NameError:
    def profile(f):  # noqa: F811
        return f

class Solution:
    @profile
    def longestPalindrome(self, s: str) -> str:
        string_length = len(s)
        search_length = string_length
        while search_length > 0:
            left_len = math.ceil(search_length / 2)
            right_len = search_length - left_len
            
            i = 0
            max_i = string_length - search_length

            while(i <= max_i):
                left = s[i: left_len + i]
                right = s[left_len + i: left_len + i + right_len]
                right_rev = right[::-1]
                
                if left.startswith(right_rev):
                    return left + right
                
                i += 1

            search_length -= 1
            
# store the max possible palindrome length at each center
# 

# abba
# n = 4
# l = 2
# h = 2