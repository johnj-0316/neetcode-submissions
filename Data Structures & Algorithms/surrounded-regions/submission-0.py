from collections import deque

DIRECTIONS = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
]

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        q = deque([])

        for row in range(len(board)):
            for col in range(len(board[row])):
                if row == 0 or col == 0 or row + 1 == len(board) or col + 1 == len(board[row]):
                    q.append((row, col))

        while q:
            row, col = q.popleft()

            if board[row][col] == "X":
                continue

            board[row][col] = "M"

            for x, y in DIRECTIONS:
                new_row = row + x
                new_col = col + y

                if new_row < 0 or new_col < 0 or new_row >= len(board) or new_col >= len(board[new_row]):
                    continue

                if board[new_row][new_col] == "M":
                    continue

                if board[new_row][new_col] == "O":
                    q.append((new_row, new_col))

        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col] == "O":
                    board[row][col] = "X"

                if board[row][col] == "M":
                    board[row][col] = "O"
