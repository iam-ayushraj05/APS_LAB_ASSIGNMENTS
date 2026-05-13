def join(values, delimiter):
    result = ""
    for i, v in enumerate(values):
        result += v
        if i < len(values) - 1:
            result += delimiter
    return result


if __name__ == "__main__":
    print(join(["hello", "world", "message"], " +++ "))
