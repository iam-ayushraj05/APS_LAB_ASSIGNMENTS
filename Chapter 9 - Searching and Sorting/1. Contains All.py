def contains_all(values, search_values):
    for sv in search_values:
        found = False
        for v in values:
            if v == sv:
                found = True
                break
        if not found:
            return False
    return True


if __name__ == "__main__":
    print(contains_all([0,1,2,3,4,5,6,7,8,9], [7, 2]))
    print(contains_all([0,1,2,3,4,5,6,7,8,9], [5, 11]))
