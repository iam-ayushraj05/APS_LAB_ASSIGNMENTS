def find_min(values):
    minimum = values[0]
    for v in values[1:]:
        if v < minimum:
            minimum = v
    return minimum


def find_max(values):
    maximum = values[0]
    for v in values[1:]:
        if v > maximum:
            maximum = v
    return maximum


def find_min_pos(values, start, end):
    min_pos = start
    for i in range(start + 1, end):
        if values[i] < values[min_pos]:
            min_pos = i
    return min_pos


def find_max_pos(values, start, end):
    max_pos = start
    for i in range(start + 1, end):
        if values[i] > values[max_pos]:
            max_pos = i
    return max_pos


if __name__ == "__main__":
    arr = [2, 3, 4, 5, 6, 7, 8, 9, 1, 10]
    print("Min:", find_min(arr))
    print("Max:", find_max(arr))
    print("Min pos:", find_min_pos(arr, 0, len(arr)))
