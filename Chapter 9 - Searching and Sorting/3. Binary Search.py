def binary_search(values, search_for, left=None, right=None):
    if left is None:
        left = 0
    if right is None:
        right = len(values) - 1
    if left > right:
        return False
    mid = (left + right) // 2
    if values[mid] == search_for:
        return True
    elif values[mid] < search_for:
        return binary_search(values, search_for, mid + 1, right)
    else:
        return binary_search(values, search_for, left, mid - 1)


def binary_search_iterative(values, search_value):
    left, right = 0, len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == search_value:
            return mid
        elif values[mid] < search_value:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5, 7, 8, 9]
    print(binary_search(data, 5))
    print(binary_search(data, 6))
    print(binary_search_iterative(data, 5))
    print(binary_search_iterative(data, 6))
