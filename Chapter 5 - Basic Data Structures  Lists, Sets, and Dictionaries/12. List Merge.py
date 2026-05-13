def merge(values1, values2):
    result = []
    i, j = 0, 0
    while i < len(values1) and j < len(values2):
        if values1[i] <= values2[j]:
            result.append(values1[i])
            i += 1
        else:
            result.append(values2[j])
            j += 1
    result.extend(values1[i:])
    result.extend(values2[j:])
    return result


if __name__ == "__main__":
    print(merge([1, 4, 7, 12, 20], [10, 15, 17, 33]))
