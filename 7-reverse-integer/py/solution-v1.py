class Solution:
    def reverse(self, x: int) -> int:
        result = int(f"{abs(x)}"[::-1])

        if (x < 0):
            result = result * -1

        if (result < -2**31 or result > 2**31 - 1):
            return 0

        return result



        
        