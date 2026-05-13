import random


def place_bombs_randomly(width, height, probability):
    board = []
    for _ in range(height):
        row = []
        for _ in range(width):
            row.append(random.random() < probability)
        board.append(row)
    return board


def calc_bomb_count(bombs):
    rows = len(bombs)
    cols = len(bombs[0])
    counts = [[0]*cols for _ in range(rows)]
    for y in range(rows):
        for x in range(cols):
            if bombs[y][x]:
                counts[y][x] = -1
                continue
            count = 0
            for dy in [-1, 0, 1]:
                for dx in [-1, 0, 1]:
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < rows and 0 <= nx < cols and bombs[ny][nx]:
                        count += 1
            counts[y][x] = count
    return counts


def print_board(bombs, bomb_symbol, bomb_counts):
    for y in range(len(bombs)):
        row = ""
        for x in range(len(bombs[0])):
            if bombs[y][x]:
                row += bomb_symbol + " "
            else:
                row += str(bomb_counts[y][x]) + " "
        print(row.strip())


if __name__ == "__main__":
    b = place_bombs_randomly(8, 5, 0.3)
    counts = calc_bomb_count(b)
    print_board(b, "B", counts)
