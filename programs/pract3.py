
# Goal state; 0 represents the blank space
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

#0 1 2
#3 4 5
#6 7 8
moves={
    0:[1,3],
    1:[0,2,4],
    2:[1,5],
    3:[0,4,6],
    4:[1,3,5,7],
    5:[2,4,8],
    6:[3,7],
    7:[4,6,8],
    8:[5,7]
}
def dfs(start):
    stack=[(start,[])]
    visited=set()

    while stack:

        state,path=stack.pop()

        if state==goal:
            return path + [state]

        zero=state.index(0)

        for move in moves[zero]:

            new_state=list(state)

            new_state[zero], new_state[move]=new_state[move],new_state[zero]

            new_state=tuple(new_state)

            if new_state not in visited:
                visited.add(new_state)

                stack.append((new_state, path + [state]))
    return None
start=(1,2,3,4,0,6,7,5,8)
solution=dfs(start)



for slt in solution:
    print(slt[0:3])
    print(slt[3:6])
    print(slt[6:9])
    print()
