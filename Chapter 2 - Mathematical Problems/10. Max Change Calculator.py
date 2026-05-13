def calc_max_possible_change(values):
    sorted_values = sorted(values)
    max_change = 0
    for v in sorted_values:
        if v > max_change + 1:
            break
        max_change += v
    return max_change


if __name__ == "__main__":
    print(calc_max_possible_change([1, 2, 4]))
    print(calc_max_possible_change([1, 2, 3, 7]))
    print(calc_max_possible_change([1, 1, 1, 1, 5, 10, 20, 50]))
