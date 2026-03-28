class Solution:
    def reverse(self, x: int) -> int:
        sign = 1 if x > 0 else -1
        x = abs(x)
        
        result = 0
        while x:
            # add last digit to result
            result = result * 10 + x % 10
            
            # strip last digit from x
            x //= 10
        
        result *= sign

        if (result < -(1 << 31) or result > (1 << 31) - 1):
            return 0

        return result
        