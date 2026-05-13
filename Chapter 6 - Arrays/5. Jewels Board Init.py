import random


def init_jewels_board(width, height, num_of_colors):
    board = [[0]*width for _ in range(height)]
    for y in range(height):
        for x in range(width):
            while True:
                color = random.randint(1, num_of_colors)
                board[y][x] = color
                if x >= 2 and board[y][x-1] == color and board[y][x-2] == color:
                    continue
                if y >= 2 and board[y-1][x] == color and board[y-2][x] == color:
                    continue
                break
    return board


def check_board_validity(board2dim):
    violations = []
    rows = len(board2dim)
    cols = len(board2dim[0])
    for y in range(rows):
        for x in range(cols):
            if x >= 2 and board2dim[y][x] == board2dim[y][x-1] == board2dim[y][x-2]:
                violations.append(f"Invalid at x={x} y={y} hor=True")
            if y >= 2 and board2dim[y][x] == board2dim[y-1][x] == board2dim[y-2][x]:
                violations.append(f"Invalid at x={x} y={y} ver=True")
    return violations


if __name__ == "__main__":
    board = init_jewels_board(7, 5, 4)
    for row in board:
        print(row)
    print("Violations:", check_board_validity(board))
