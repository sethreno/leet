import math

class Solution:
    # my first attempt at solving the problem
    # it's about 10x slower than the "expand around center"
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
            
# cbbd
# search_len: 4
# left_len: 2
# right_len: 2
# max_i: 0
# i: 0
# left: cb
# right: ad
# right_rev: da


# search_len: 4
# left_len: 2
# right_len: 2
# max_i: 1
# i: 0
# left: ba
# right: ba
# right_rev: ab

# i: 1
# left: ab
# right: ad
# right_rev: da


# search_len: 3
# left_len: 2
# right_len: 1
# max_i: 2
# i: 0
# left: ba
# right: b
# right_rev: b





        
        
        