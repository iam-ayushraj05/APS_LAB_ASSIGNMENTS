def sum_rec(values):
    if len(values) == 0:
        return 0
    return values[0] + sum_rec(values[1:])


if __name__ == "__main__":
    print(sum_rec([1, 2, 3]))
    print(sum_rec([1, 2, 3, -7]))
