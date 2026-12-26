class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def recur(grid, i, j):
            grid[i][j] = '0'

            ls = [[1, 0], [-1, 0], [0, -1], [0, 1]]

            for di, dj in ls:
                new_i = i + di
                new_j = j + dj

                if 0 <= new_i < len(grid) and 0 <= new_j < len(grid[0]):
                    if grid[new_i][new_j] == '1':
                        recur(grid, new_i, new_j)

        num = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    recur(grid, i, j)
                    num += 1

        return num