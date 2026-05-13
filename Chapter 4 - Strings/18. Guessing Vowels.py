def translate_vowel(text, replacement):
    vowels = "aeiouAEIOU"
    result = ""
    for ch in text:
        if ch in vowels:
            result += replacement
        else:
            result += ch
    return result


if __name__ == "__main__":
    print(translate_vowel("Hello World", "_"))
    print(translate_vowel("Python", "*"))
