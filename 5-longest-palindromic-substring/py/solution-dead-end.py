from typing import Iterator


class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        
        if (n == 1):
            return s
        
        # the center with the longest possible palindrome
        max_center = (n // 2) - (1 - n % 2)

        max_pal = ""
        max_pal_len = 0
        
        for c in self.centers_by_possible_len(n, max_center):
            max_len_at_c = self.get_max_length_at(c, max_center, n)
            if max_pal_len >= max_len_at_c:
                # were not going to find a longer one
                break

            pal = self.get_longest_palindrome_at(c, max_len_at_c, s, n)
            pal_len = len(pal)
            
            if (pal_len > max_pal_len):
                max_pal = pal
                max_pal_len = pal_len
            
        return max_pal
   
    
    def get_max_length_at(self, c: int, max_c: int, n: int) -> int:
        if c == max_c:
            return n
        if c < max_c:
            return (c + 1) * 2
        return n - c


    def get_longest_palindrome_at(self, c: int, max_at_c: int, s: str, n: int) -> str:
        left = c
        right = left
        #if max_at_c % 2 == 0:
        #    right += 1
            
        print(f"s: {s}, max_at_c: {max_at_c}, c: {c}, left: {left}, right: {right}")
        
        # grow one char at a time
        while True:
            print(f"s: {s}, left: {left}, right: {right}")
            left -= 1
            right += 1

            if right - left < max_at_c and s[left] == s[right]:
                print(f"l==r: s: {s[left:right+1]}, left: {left}, right: {right}")
                continue
            else:
                left += 1
                right -= 1

            left -= 1
            if left >= 0 and s[left] == s[right]:
                print(f"l==r: s: {s[left:right+1]}, left: {left}, right: {right}")
                continue
            else:
                left += 1

            right += 1
            
            if right < n and s[left] == s[right]:
                print(f"l==r: s: {s[left:right+1]}, left: {left}, right: {right}")
                continue
            else:
                right -= 1
                break
        
        return s[left:right+1]
        
    
    def centers_by_possible_len(self, n: int, max_c: int) -> Iterator[int]:
        """ returns string indexes in order of potential palindrome length """

        # for odd length strings we start out moving left from center
        direction = -1 if (n % 2) else 1
            
        for i in range(n - 1):
            yield max_c + i * direction
            direction *= -1
