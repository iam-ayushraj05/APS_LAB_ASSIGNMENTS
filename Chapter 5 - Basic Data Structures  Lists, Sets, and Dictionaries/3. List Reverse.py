def reverse(values):
    result = []
    for i in range(len(values) - 1, -1, -1):
        result.append(values[i])
    return result


def reverse_inplace(values):
    left, right = 0, len(values) - 1
    while left < right:
        values[left], values[right] = values[right], values[left]
        left += 1
        right -= 1


def reverse_with_stack(values):
    stack = []
    for v in values:
        stack.append(v)
    result = []
    while stack:
        result.append(stack.pop())
    return result


if __name__ == "__main__":
    print(reverse([1, 2, 3, 4]))
    lst = [1, 2, 3, 4]
    reverse_inplace(lst)
    print(lst)
