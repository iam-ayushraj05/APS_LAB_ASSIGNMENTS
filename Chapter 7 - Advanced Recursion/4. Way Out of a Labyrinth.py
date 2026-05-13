def find_way_out(maze, x, y):
    rows = len(maze)
    cols = len(maze[0])

    def solve(x, y):
        if x < 0 or x >= cols or y < 0 or y >= rows:
            return
        cell = maze[y][x]
        if cell == "#" or cell == ".":
            return
        if cell == "X":
            print(f"FOUND EXIT: x: {x}, y: {y}")
            maze[y][x] = "."
            return
        maze[y][x] = "."
        solve(x + 1, y)
        solve(x - 1, y)
        solve(x, y + 1)
        solve(x, y - 1)

    solve(x, y)


if __name__ == "__main__":
    maze = [list(row) for row in [
        "##########",
        "# #   # X#",
        "#  ## #  #",
        "# #    # #",
        "##########"
    ]]
    find_way_out(maze, 1, 1)
    for row in maze:
        print("".join(row))
