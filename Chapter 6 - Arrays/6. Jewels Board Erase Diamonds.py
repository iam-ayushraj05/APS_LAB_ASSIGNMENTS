def erase_chains(values2dim):
    rows = len(values2dim)
    cols = len(values2dim[0])
    to_erase = set()
    for y in range(rows):
        for x in range(cols - 2):
            v = values2dim[y][x]
            if v != 0 and values2dim[y][x+1] == v and values2dim[y][x+2] == v:
                to_erase.update([(y,x),(y,x+1),(y,x+2)])
    for y in range(rows - 2):
        for x in range(cols):
            v = values2dim[y][x]
            if v != 0 and values2dim[y+1][x] == v and values2dim[y+2][x] == v:
                to_erase.update([(y,x),(y+1,x),(y+2,x)])
    for r, c in to_erase:
        values2dim[r][c] = 0
    return values2dim


def fall_down(values2dim):
    rows = len(values2dim)
    cols = len(values2dim[0])
    for x in range(cols):
        write_pos = rows - 1
        for y in range(rows - 1, -1, -1):
            if values2dim[y][x] != 0:
                values2dim[write_pos][x] = values2dim[y][x]
                if write_pos != y:
                    values2dim[y][x] = 0
                write_pos -= 1
        for y in range(write_pos, -1, -1):
            values2dim[y][x] = 0
    return values2dim


if __name__ == "__main__":
    board = [[1,1,1,2,4,4,3],[1,2,3,4,2,4,3],[2,3,3,1,2,2,3]]
    print("Before:", board)
    erase_chains(board)
    print("After erase:", board)
    fall_down(board)
    print("After fall:", board)
