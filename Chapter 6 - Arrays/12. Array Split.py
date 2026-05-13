def array_split(values, reference_element):
    left = [v for v in values if v < reference_element]
    right = [v for v in values if v >= reference_element]
    return left + [reference_element] + right


def array_split_inplace(values, reference_element):
    less = []
    greater_eq = []
    for v in values:
        if v < reference_element:
            less.append(v)
        else:
            greater_eq.append(v)
    return less + [reference_element] + greater_eq


if __name__ == "__main__":
    print(array_split([4, 7, 1, 20], 9))
    print(array_split([2, 14, 10, 1, 11, 12, 3, 4], 7))
