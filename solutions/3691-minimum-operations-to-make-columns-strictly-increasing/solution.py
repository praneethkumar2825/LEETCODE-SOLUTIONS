class Solution:
    def minimumOperations(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        operations = 0

        for j in range(n):
            for i in range(1, m):
                if grid[i][j] <= grid[i - 1][j]:
                    new_value = grid[i - 1][j] + 1
                    operations += new_value - grid[i][j]
                    grid[i][j] = new_value

        return operations
