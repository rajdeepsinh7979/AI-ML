def tower_of_hanoi(n,source,auxiliary,destination):
    if(n==1):
        print(f"move {n} from {source} to {destination}")
        return
    tower_of_hanoi(n-1,source,destination,auxiliary)

    print(f"move {n} from {source} to {destination}")

    tower_of_hanoi(n-1,auxiliary,source,destination)

t=tower_of_hanoi(3,"A","B","C")