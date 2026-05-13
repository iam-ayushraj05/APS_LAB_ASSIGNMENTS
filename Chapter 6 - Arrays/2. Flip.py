def flip_horizontally(values2dim):
    return [row[::-1] for row in values2dim]


def flip_vertically(values2dim):
    return values2dim[::-1]


if __name__ == "__main__":
    m = [[1,2,3],[4,5,6],[7,8,9]]
    print("Horizontal:", flip_horizontally(m))
    print("Vertical:", flip_vertically(m))
