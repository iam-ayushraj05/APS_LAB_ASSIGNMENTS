def contains_rotation(str1, str2):
    doubled = (str1 + str1).lower()
    return str2.lower() in doubled


if __name__ == "__main__":
    print(contains_rotation("ABCD", "ABC"))
    print(contains_rotation("ABCDEF", "EFAB"))
    print(contains_rotation("BCDE", "EC"))
    print(contains_rotation("Challenge", "GECH"))
