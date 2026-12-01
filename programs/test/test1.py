#8 Puzzle Problem using BFS (Breadth-First Search) 🚀

from collections import deque

goal=(
    1,2,3,
    4,5,6,
    7,8,0
)

# 0 1 2
# 3 4 5
# 6 7 8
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
def bfs(start):

    queue=deque([(start,[])])
    visited=set([start])

    while queue:
        current,path=queue.popleft()

        if current==goal:
            return path+[current]
        
        zero=current.index(0)

        for move in moves[zero]:
            new_state=list(current)

            new_state[zero],new_state[move]=new_state[move],new_state[zero]
            new_state=tuple(new_state)

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state,path+[current]))
    return None

start=(
    1,2,3,
    4,0,6,
    7,5,8
)
b=bfs(start)
print(b)