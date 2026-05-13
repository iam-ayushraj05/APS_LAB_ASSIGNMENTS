def find_common(values1, values2):
    result = set()
    for v in values1:
        if v in values2:
            result.add(v)
    return result


if __name__ == "__main__":
    print(find_common([1, 2, 4, 7, 8], [2, 3, 7, 9]))
    print(find_common([2, 4, 6, 8], [1, 3, 5, 7, 9]))
