print("\033[91mTower of Hanoi Puzzle!\033[0m\n")

def tower_hanoi(num, src, helper, dest):
    if num == 1:
        print(f"moving disk from {src} to {dest}")
        return
    tower_hanoi(num-1, src, dest, helper)
    print(f"move disk from {src} to {dest}")
    tower_hanoi(num-1, helper, src, dest)

tower_hanoi(5, "A", "B", "C")