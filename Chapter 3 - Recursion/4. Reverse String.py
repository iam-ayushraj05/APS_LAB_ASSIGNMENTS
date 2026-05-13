def reverse_string(text):
    if len(text) <= 1:
        return text
    return reverse_string(text[1:]) + text[0]


if __name__ == "__main__":
    print(reverse_string("ABC"))
    print(reverse_string("abcdefghi"))
