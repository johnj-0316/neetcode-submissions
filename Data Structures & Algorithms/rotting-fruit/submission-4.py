from collections import deque

DIRECTIONS = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
]

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fruit_count = 0
        q = deque([])

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 0:
                    continue

                if grid[row][col] == 2:
                    q.append((row, col))

                fruit_count += 1

        if fruit_count == 0:
            return 0

        fruit_until_minute = len(q)
        total_rotten = len(q)
        minutes = -1

        if total_rotten == fruit_count:
            return 0

        while q:
            row, col = q.popleft()
            fruit_until_minute -= 1

            for x, y in DIRECTIONS:
                new_row = row + x
                new_col = col + y

                if new_row < 0 or new_col < 0 or new_row >= len(grid) or new_col >= len(grid[0]):
                    continue

                if grid[new_row][new_col] != 1:
                    continue

                grid[new_row][new_col] = 2
                q.append((new_row, new_col))
                total_rotten += 1
            
            if fruit_until_minute == 0:
                minutes += 1
                fruit_until_minute = len(q)
        
        if total_rotten != fruit_count:
            return -1

        return minutes

            