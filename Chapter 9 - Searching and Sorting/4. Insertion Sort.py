def insertion_sort(values):
    for i in range(1, len(values)):
        key = values[i]
        j = i - 1
        while j >= 0 and values[j] > key:
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = key
    return values


if __name__ == "__main__":
    data = [7, 2, 5, 1, 6, 8, 9, 4, 3]
    print(insertion_sort(data))
