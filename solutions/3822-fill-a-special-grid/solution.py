class Solution:
    def specialGrid(self, n):
        if n == 0:
            return [[0]]

        small = self.specialGrid(n - 1)

        m = len(small)
        size = m * 2
        block = m * m

        grid = [[0] * size for _ in range(size)]

        for i in range(m):
            for j in range(m):

                # Top-Right → smallest
                grid[i][j + m] = small[i][j]

                # Bottom-Right
                grid[i + m][j + m] = small[i][j] + block

                # Bottom-Left
                grid[i + m][j] = small[i][j] + 2 * block

                # Top-Left → largest
                grid[i][j] = small[i][j] + 3 * block

        return grid
