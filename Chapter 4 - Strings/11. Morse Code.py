def to_morse_code(text):
    morse_map = {
        "E": ".", "O": "- - -", "S": ". . .", "T": "-", "W": ". - -"
    }
    result = []
    for ch in text.upper():
        if ch in morse_map:
            result.append(morse_map[ch])
    return "   ".join(result)


if __name__ == "__main__":
    print(to_morse_code("SOS"))
    print(to_morse_code("TWEET"))
