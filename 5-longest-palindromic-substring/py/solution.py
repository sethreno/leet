class Solution:
    def longestPalindrome(self, s: str) -> str:
        # make all strings odd length
        # add sentinel chars so the first and last `#` can compared like any other i
        t = "^#" + "#".join(s) + "#$"
        n = len(t)
        
        # stores the radius of each palindrome centered at i
        radii = [0] * n
        best_center = 0
        
        # tracks the active palindrome
        center, right = 0, 0
        
        # skip the `^` and `$`
        for i in range(1, n -1):
            if i > center and i < right:
                # seed radii[i] so that we skip checking known matches
                mirror = 2 * center - i
                
                # use min because we don't know what's beyond r
                radii[i] = min(radii[mirror], right - i)
                
            lo = i - radii[i] - 1
            hi = i + radii[i] + 1
            while t[lo] == t[hi]:
                radii[i] += 1
                lo -= 1
                hi += 1
                
            if radii[i] > right - center:
                center = i
                right = i + radii[i]
                
                if radii[i] > radii[best_center]:
                    best_center = i
                    
            if radii[best_center] >= n - 1 - i:
                # there can't be a longer one
                break
        
        ## use floor to convert coordinates back to non transformed string
        start = (best_center - radii[best_center]) // 2
        return s[start:start + radii[best_center]]
            