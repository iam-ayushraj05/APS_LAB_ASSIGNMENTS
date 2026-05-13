def is_anagram(str1, str2):
    return sorted(str1.lower()) == sorted(str2.lower())


if __name__ == "__main__":
    print(is_anagram("Otto", "Toto"))
    print(is_anagram("Mary", "Army"))
    print(is_anagram("Ananas", "Bananas"))
