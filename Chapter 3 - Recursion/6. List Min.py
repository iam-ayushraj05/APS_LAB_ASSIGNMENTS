import sys


def min_rec(values):
    if len(values) == 0:
        return sys.maxsize
    if len(values) == 1:
        return values[0]
    rest_min = min_rec(values[1:])
    return values[0] if values[0] < rest_min else rest_min


if __name__ == "__main__":
    print(min_rec([7, 2, 1, 9, 7, 1]))
    print(min_rec([1, 2, 3, -7]))
