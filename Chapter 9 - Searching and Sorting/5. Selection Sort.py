def selection_sort_max_inplace(values):
    n = len(values)
    for i in range(n - 1, 0, -1):
        max_idx = 0
        for j in range(1, i + 1):
            if values[j] > values[max_idx]:
                max_idx = j
        values[i], values[max_idx] = values[max_idx], values[i]
    return values


def selection_sort_max_copy(values):
    copy = list(values)
    return selection_sort_max_inplace(copy)


if __name__ == "__main__":
    data = [7, 2, 5, 1, 6, 8, 9, 4, 3]
    print(selection_sort_max_copy(data))
    print("Original:", data)
