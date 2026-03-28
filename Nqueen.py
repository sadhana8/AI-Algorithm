def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or abs(i - row) == abs(board[i] - col):
            return False
    return True


def solve_n_queens_iterative(N):
    stack = []
    board = [-1] * N
    row = 0

    while row >= 0:
        placed = False

        # Try next column
        for col in range(board[row] + 1, N):
            if is_safe(board, row, col):
                board[row] = col
                stack.append((row, col))
                placed = True
                break

        if placed:
            if row == N - 1:
                print("Solution:", board)
                return
            row += 1
        else:
            board[row] = -1
            if not stack:
                print("No solution")
                return
            row, _ = stack.pop()


# Run
solve_n_queens_iterative(5)