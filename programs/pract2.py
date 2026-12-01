from collections import deque

# water jug problem using BFS

def get_next_state(state):
    a,b=state

    JugA=4
    JugB=3

    states=[]

    states.append((JugA,b))
    states.append((a,JugB))

    states.append((0,b))
    states.append((a,0))

    #pour
    pour=min(a,JugB-b)
    states.append((a-pour,b+pour))

    pour=min(b,JugA-a)
    states.append((a+pour,b-pour))

    return states

def bfs():
    start=(0,0)
    queue=deque()
    queue.append((start,[]))
    visited=set()
    
    goal=2

    while queue:
        current,path=queue.popleft()

        a,b=current

        if a==goal:
            return path+[current]

        if current in visited:
            continue

        visited.add(current)

        for new_state in get_next_state(current):

            if new_state not in visited:
                queue.append((new_state,path+[current]))

    return None

b=bfs()

for i in b:
    print(i)
