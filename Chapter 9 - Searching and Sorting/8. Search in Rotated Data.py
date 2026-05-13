def find_flank_pos(values):
    left, right = 0, len(values) - 1
    if values[left] <= values[right]:
        return 0
    while left <= right:
        mid = (left + right) // 2
        if values[mid] > values[mid + 1]:
            return mid + 1
        if values[mid] < values[left]:
            right = mid
        else:
            left = mid + 1
    return 0


def min_value(values):
    return values[find_flank_pos(values)]


def max_value(values):
    pos = find_flank_pos(values)
    return values[pos - 1] if pos > 0 else values[-1]


def search_in_rotated(values, target):
    left, right = 0, len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[left] <= values[mid]:
            if values[left] <= target < values[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if values[mid] < target <= values[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1


if __name__ == "__main__":
    data = [25, 33, 47, 1, 2, 3, 5, 11]
    print("Flank pos:", find_flank_pos(data))
    print("Min:", min_value(data))
    print("Max:", max_value(data))
    print("Search 5:", search_in_rotated(data, 5))
