def remove_duplicates(text):
    seen = set()
    result = ""
    for ch in text:
        if ch.lower() not in seen:
            seen.add(ch.lower())
            result += ch
    return result


if __name__ == "__main__":
    print(remove_duplicates("bananas"))
    print(remove_duplicates("lalalamama"))
