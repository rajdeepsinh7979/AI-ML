def is_safe(board,row,col):
    for i in range(row):
        if board[i]==col or abs(board[i]-col)==row-i:
            return False
    return True

def nqueens(board,row,n,solutions):
    if row==n:
        solutions.append(board[:])
        return
    for i in range(n):
        if is_safe(board,row,i):
            board[row]=i

            nqueens(board,row+1,n,solutions)

            board[row]=-1

n=4
board=[-1]*4
solutions=[]

nqueens(board,0,n,solutions)

print(solutions)