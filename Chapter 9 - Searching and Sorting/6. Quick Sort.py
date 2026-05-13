def quick_sort_inplace(values):
    quick_sort_in_range(values, 0, len(values) - 1)
    return values


def quick_sort_in_range(values, left, right):
    if left >= right:
        return
    pivot_index = partition(values, left, right)
    quick_sort_in_range(values, left, pivot_index - 1)
    quick_sort_in_range(values, pivot_index + 1, right)


def partition(values, left, right):
    pivot = values[right]
    i = left - 1
    for j in range(left, right):
        if values[j] <= pivot:
            i += 1
            values[i], values[j] = values[j], values[i]
    values[i + 1], values[right] = values[right], values[i + 1]
    return i + 1


if __name__ == "__main__":
    data = [5, 2, 7, 1, 4, 3, 6, 8]
    print(quick_sort_inplace(data))
