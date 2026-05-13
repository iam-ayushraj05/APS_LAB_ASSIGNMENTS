def solve_tower_of_hanoi(n, source="A", helper="B", target="C"):
    if n == 1:
        print(f"{source} -> {target}")
        return
    solve_tower_of_hanoi(n - 1, source, target, helper)
    print(f"{source} -> {target}")
    solve_tower_of_hanoi(n - 1, helper, source, target)


if __name__ == "__main__":
    print("Tower Of Hanoi 3")
    solve_tower_of_hanoi(3)
