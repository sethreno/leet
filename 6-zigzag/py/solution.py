import array

class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        x, y, x_dir, y_dir = 0, 0, 0, 0
        n = len(s)
        grid = [array.array('b', [-1] * n) for row in range(numRows)]
        
        for i in range(n):
            grid[y][x] = i

            if y == numRows - 1:
                y_dir = -1
                x_dir = 1
            elif y == 0:
                y_dir = 1
                x_dir = 0

            x += x_dir
            y += y_dir

        result = bytearray(s)
        result_index = 0
        for row in grid:
            for s_index in row:
                if s_index == -1:
                    continue
                result[result_index] = s[s_index]

        return str(result)