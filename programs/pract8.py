def is_safe(board,row,col):
    for i in range(row):
        if board[i]==col or abs(board[i]-col) == row-i:
            return False
    return True

def solve_queens(board,row,n,solution):
    if row==n:
        solution.append(board[:])
        return

    for i in range(n):
        if is_safe(board,row,i):
            board[row]=i

            solve_queens(board,row+1,n,solution)

            board[row]=-1

board=[-1]*4
n=4
solution=[]
solve_queens(board, 0, n, solution)

print(solution)