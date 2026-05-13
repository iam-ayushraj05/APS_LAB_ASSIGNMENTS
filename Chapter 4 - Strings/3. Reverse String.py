def reverse(text):
    result = ""
    for i in range(len(text) - 1, -1, -1):
        result += text[i]
    return result


if __name__ == "__main__":
    print(reverse("ABCD"))
    print(reverse("OTTO"))
