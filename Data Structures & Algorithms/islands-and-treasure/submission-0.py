from collections import deque

DIRECTIONS = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
]

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque([])

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    q.append((r, c, 0))

        while q:
            row, col, val = q.popleft()

            for x, y in DIRECTIONS:
                new_row = row + x
                new_col = col + y

                if new_row < 0 or new_col < 0 or new_row >= len(grid) or new_col >= len(grid[0]):
                    continue

                if grid[new_row][new_col] == -1:
                    continue

                if grid[new_row][new_col] == 2147483647:
                    grid[new_row][new_col] = val + 1
                    q.append((new_row, new_col, val + 1))


