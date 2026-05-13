def remove_duplicates(values):
    seen = set()
    result = []
    for v in values:
        if v not in seen:
            seen.add(v)
            result.append(v)
    return result


if __name__ == "__main__":
    print(remove_duplicates([1, 1, 2, 3, 4, 1, 2, 3]))
    print(remove_duplicates([7, 5, 3, 5, 1]))
