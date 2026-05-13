def count_substrings(text, value_to_find):
    if len(text) < len(value_to_find):
        return 0
    if text[:len(value_to_find)] == value_to_find:
        return 1 + count_substrings(text[len(value_to_find):], value_to_find)
    return count_substrings(text[1:], value_to_find)


if __name__ == "__main__":
    print(count_substrings("xhixhix", "x"))
    print(count_substrings("xhixhix", "hi"))
    print(count_substrings("xxxxyz", "xx"))
