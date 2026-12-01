from collections import deque
# deque() creates a double-ended queue.
# It allows fast insertion/removal from both ends.
# BFS uses it as a FIFO queue.


# Goal state; 0 represents the blank space
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Possible positions where the blank can move
# Positions are numbered as:
# 0 1 2
# 3 4 5
# 6 7 8
moves = {
    0: [1, 3],
    1: [0, 2, 4],
    2: [1, 5],
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7]
}


# Function to find the shortest path using BFS
def bfs(start):

    # Create queue and store starting state with empty path
    queue = deque([(start, [])])

    # set() creates a set; used to store visited states
    visited = set([start])

    # Continue searching while queue is not empty
    while queue:

        # popleft() removes and returns the first item from the queue
        # This follows FIFO order required by BFS
        state, path = queue.popleft()

        # Check whether current state is the goal state
        if state == goal:

            # Return the path including the goal state
            return path + [state]

        # index() returns the position of the given value
        # Here, it finds the position of blank (0)
        zero = state.index(0)

        # Try every possible position where blank can move
        for move in moves[zero]:

            # list() converts the tuple into a list
            # Lists can be modified
            new_state = list(state)

            # Swap blank with the neighbouring tile
            new_state[zero], new_state[move] = \
                new_state[move], new_state[zero]

            # tuple() converts the list back to a tuple
            # Tuples can be stored in a set
            new_state = tuple(new_state)

            # Check whether this state has already been visited
            if new_state not in visited:

                # add() inserts the new state into the set
                visited.add(new_state)

                # append() adds the new state to the end of the queue
                # path + [state] stores the path followed so far
                queue.append((new_state, path + [state]))

    # Return None if no solution is found
    return None


# Initial puzzle state
start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)


# Call bfs() function and store the returned solution
solution = bfs(start)


# Check whether a solution was found
if solution:

    # len() returns the number of states in the solution
    # Subtract 1 because the first state is the starting state
    print("Solution found in", len(solution) - 1, "moves:\n")

    # Display every state in the solution
    for step in solution:

        # Display first row
        print(step[0:3])

        # Display second row
        print(step[3:6])

        # Display third row
        print(step[6:9])

        # Print blank line between puzzle states
        print()

else:

    # Display message when no solution is found
    print("No solution found")
