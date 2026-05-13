def check_no_duplicate_chars(text):
    seen = set()
    for ch in text.lower():
        if ch in seen:
            return False
        seen.add(ch)
    return True


if __name__ == "__main__":
    print(check_no_duplicate_chars("Otto"))
    print(check_no_duplicate_chars("Micha"))
    print(check_no_duplicate_chars("ABCDEFG"))
