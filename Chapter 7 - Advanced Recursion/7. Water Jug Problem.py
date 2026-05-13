def solve_water_jugs(size1, size2, desired_liters):
    from collections import deque
    visited = set()
    queue = deque()
    queue.append((0, 0, []))
    visited.add((0, 0))

    while queue:
        j1, j2, actions = queue.popleft()
        if j1 == desired_liters and j2 == 0:
            for a in actions:
                print(a)
            print("Solved")
            return True
        if j2 == desired_liters and j1 == 0:
            for a in actions:
                print(a)
            print("Solved")
            return True

        states = [
            (size1, j2, f"Fill jug 1: {size1}/{j2}"),
            (j1, size2, f"Fill jug 2: {j1}/{size2}"),
            (0, j2, f"Empty jug 1: 0/{j2}"),
            (j1, 0, f"Empty jug 2: {j1}/0"),
        ]
        pour = min(j1, size2 - j2)
        states.append((j1-pour, j2+pour, f"Pour j1->j2: {j1-pour}/{j2+pour}"))
        pour = min(j2, size1 - j1)
        states.append((j1+pour, j2-pour, f"Pour j2->j1: {j1+pour}/{j2-pour}"))

        for nj1, nj2, action in states:
            if (nj1, nj2) not in visited:
                visited.add((nj1, nj2))
                queue.append((nj1, nj2, actions + [action]))
    print("No solution")
    return False


if __name__ == "__main__":
    solve_water_jugs(4, 3, 2)
