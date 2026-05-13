def value_count(values):
    histogram = {}
    for v in values:
        histogram[v] = histogram.get(v, 0) + 1
    return histogram


def sort_dict_by_value(dictionary):
    return dict(sorted(dictionary.items(), key=lambda x: x[1], reverse=True))


if __name__ == "__main__":
    hist = value_count([1, 2, 3, 4, 4, 4, 3, 3, 2, 4])
    print(hist)
    print(sort_dict_by_value(hist))
