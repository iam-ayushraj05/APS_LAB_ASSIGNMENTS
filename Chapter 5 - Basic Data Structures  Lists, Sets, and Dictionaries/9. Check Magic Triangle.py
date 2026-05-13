def is_magic_triangle(values):
    n = len(values)
    side_len = n // 3
    if n % 3 != 0 or side_len < 2:
        return False
    side1 = values[0:side_len + 1]
    side2 = values[side_len:2 * side_len + 1]
    side3 = [values[2 * side_len]] + values[2 * side_len + 1:] + [values[0]]
    s1 = sum(side1)
    s2 = sum(side2)
    s3 = sum(side3)
    return s1 == s2 == s3


if __name__ == "__main__":
    print(is_magic_triangle([1, 5, 3, 4, 2, 6]))
