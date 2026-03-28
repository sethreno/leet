class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        rows = [""] * numRows
        y, y_dir = 0, 0
        
        for c in s:
            rows[y] = c

            if y == numRows - 1:
                y_dir = -1
            elif y == 0:
                y_dir = 1

            y += y_dir
            
        return "".join(rows)