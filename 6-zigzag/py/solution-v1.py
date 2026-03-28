class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        x, y, x_dir, y_dir = 0, 0, 0, 0
        n = len(s)
        grid = [["" for _ in range(n)] for row in range(numRows)]
        
        for i in range(n):
            grid[y][x] = s[i]

            if y == numRows - 1:
                y_dir = -1
                x_dir = 1
            elif y == 0:
                y_dir = 1
                x_dir = 0

            x += x_dir
            y += y_dir

        result = ""
        for row in grid:
            result += "".join(row)

        return result