def list_add(values1, values2):
    while len(values1) < len(values2):
        values1 = [0] + values1
    while len(values2) < len(values1):
        values2 = [0] + values2
    result = []
    carry = 0
    for i in range(len(values1) - 1, -1, -1):
        total = values1[i] + values2[i] + carry
        result.insert(0, total % 10)
        carry = total // 10
    if carry:
        result.insert(0, carry)
    return result


def list_add_inverse(values1, values2):
    result = []
    carry = 0
    max_len = max(len(values1), len(values2))
    for i in range(max_len):
        d1 = values1[i] if i < len(values1) else 0
        d2 = values2[i] if i < len(values2) else 0
        total = d1 + d2 + carry
        result.append(total % 10)
        carry = total // 10
    if carry:
        result.append(carry)
    return result


if __name__ == "__main__":
    print(list_add([1, 2, 3], [4, 5, 6]))
    print(list_add([9, 2, 7], [1, 3, 5]))
    print(list_add_inverse([3, 2, 1], [6, 5, 4]))
