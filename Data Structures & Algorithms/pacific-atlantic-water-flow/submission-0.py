from collections import deque

DIRECTIONS = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
]

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights:
            return []

        pac = set()
        atl = set()

        for row in range(len(heights)):
            for col in range(len(heights[row])):
                if row == 0 or col == 0:
                    pac.add((row, col))

                if row + 1 == len(heights) or col + 1 == len(heights[row]):
                    atl.add((row, col))

        def dfs(r: int, c: int, ocean: set[tuple(int, int)]) -> None:
            if r < 0 or c < 0 or r >= len(heights) or c >= len(heights[0]):
                return

            curr_point = heights[r][c]

            for x, y in DIRECTIONS:
                new_row = r + x
                new_col = c + y

                if new_row < 0 or new_col < 0 or new_row >= len(heights) or new_col >= len(heights[0]):
                    continue

                new_point = heights[new_row][new_col]

                if new_point < curr_point:
                    continue

                if (new_row, new_col) in ocean:
                    continue

                print(r, c, curr_point, "|", new_row, new_col, new_point)
                ocean.add((new_row, new_col))
                dfs(new_row, new_col, ocean)

        new_pac = set() | pac
        new_atl = set() | atl

        for x, y in pac:
            dfs(x, y, new_pac)

        for x, y in atl:
            dfs(x, y, new_atl)

        res = new_pac & new_atl
        return list(map(lambda p: [p[0], p[1]], list(res)))



