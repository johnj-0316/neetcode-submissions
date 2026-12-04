DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

class Solution:    
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_size = 0

        def dfs(r: int, c: int) -> int:
            global DIRECTIONS
            nonlocal max_size

            if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or not grid[r][c]:
                return 0

            grid[r][c] = 0
            size = 1

            for x, y in DIRECTIONS:
                size += dfs(r + x, c + y)

            return size

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if not grid[row][col]:
                    continue

                max_size = max(dfs(row, col), max_size)

        return max_size

            