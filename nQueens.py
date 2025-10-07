N = 8  # Solving the N queens problem, initially set to 8 queens


def solveNQueens(board, column):
    '''
    Recursively solves the N-Queens problem using backtracking.
    
    :param board: (list) NxN matrix representing the chess board
    :param column: (int) Current column being processed
    :return: (bool) True if a solution is found, False otherwise
    '''
    # Base case: if we've successfully placed queens in all columns
    if column == N:
        printBoard(board)
        return True
    
    # Try placing a queen in each row of the current column
    for row_choice in range(N):
        # Check if it's safe to place a queen at this position
        if isSafe(board, row_choice, column):
            board[row_choice][column] = 1  # Place the queen
            
            # Recursively solve for the next column
            if solveNQueens(board, column + 1):
                return True
            
            # Backtrack: remove the queen if solution not found
            board[row_choice][column] = 0
    
    return False


def isSafe(board, row, column):
    '''
    Checks if it's safe to place a queen at the given position.
    
    :param board: (list) NxN matrix representing the chess board
    :param row: (int) Row position to check
    :param column: (int) Column position to check
    :return: (bool) True if position is safe, False otherwise
    '''
    # Check row on the left side
    for x in range(column):
        if board[row][x] == 1:
            return False

    # Check upper diagonal on left side
    for x, y in zip(range(row, -1, -1), range(column, -1, -1)):
        if board[x][y] == 1:
            return False
    
    # Check lower diagonal on left side
    for x, y in zip(range(row, N, 1), range(column, -1, -1)):
        if board[x][y] == 1:
            return False

    return True


def printBoard(board):
    '''
    Prints the chess board in a readable format.
    
    :param board: (list) NxN matrix representing the chess board
    '''
    print("\nSolution found:")
    for row in board:
        print(" ".join(["Q" if cell == 1 else "." for cell in row]))
    print()


if __name__ == '__main__':
    # Create an N x N board initialized with zeros
    board = [[0 for x in range(N)] for y in range(N)]
    
    # Solve the N-Queens problem
    if not solveNQueens(board, column=0):
        print("No solution found")
    else:
        print("N-Queens problem solved successfully!")