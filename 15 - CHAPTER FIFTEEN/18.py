moves = 0

def moveDisks(n, fromTower, toTower, auxTower):
    global moves
    if n == 1:
        moves += 1
        print(f"Move disk {n} from {fromTower} to {toTower}")
    else:
        moveDisks(n - 1, fromTower, auxTower, toTower)
        moves += 1
        print(f"Move disk {n} from {fromTower} to {toTower}")
        moveDisks(n - 1, auxTower, toTower, fromTower)

n = int(input("Enter the number of disks: "))
moveDisks(n, 'A', 'B', 'C')
print(f"Total moves: {moves}")
