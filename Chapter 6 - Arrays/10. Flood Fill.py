def flood_fill(values2dim, start_x, start_y, fill_char="*"):
    rows = len(values2dim)
    cols = len(values2dim[0])
    if start_y < 0 or start_y >= rows or start_x < 0 or start_x >= cols:
        return
    if values2dim[start_y][start_x] != " ":
        return
    values2dim[start_y][start_x] = fill_char
    flood_fill(values2dim, start_x + 1, start_y, fill_char)
    flood_fill(values2dim, start_x - 1, start_y, fill_char)
    flood_fill(values2dim, start_x, start_y + 1, fill_char)
    flood_fill(values2dim, start_x, start_y - 1, fill_char)


if __name__ == "__main__":
    grid = [list("     # "), list("      #"), list("#     #"), list("  # #  "), list("   #   ")]
    flood_fill(grid, 0, 0)
    for row in grid:
        print("".join(row))
