def is_safe(board, row, col, n):
    for i in range(row):
        if board[i][col] == 1:
            return False
        if col - (row - i) >= 0 and board[i][col - (row - i)] == 1:
            return False
        if col + (row - i) < n and board[i][col + (row - i)] == 1:
            return False
    return True

def solve(board, row, n, fixed_row):
    if row == n:
        return True

    # Skip the fixed row
    if row == fixed_row:
        return solve(board, row + 1, n, fixed_row)
    
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1

            # ✅ pass n instead of col
            if solve(board, row + 1, n, fixed_row):
                return True  

            board[row][col] = 0

    return False

n = int(input("enter board size: "))
r = int(input("enter the first row: "))
c = int(input("enter the first column: "))

board = [[0 for _ in range(n)] for _ in range(n)]
board[r][c] = 1  # fixed queen

if solve(board, 0, n, r):
    print("final queen board:")
    for i in range(n):
        for j in range(n):
            print("Q" if board[i][j] == 1 else ".", end=" ")
        print()
else:
    print("no possible solution exist")
