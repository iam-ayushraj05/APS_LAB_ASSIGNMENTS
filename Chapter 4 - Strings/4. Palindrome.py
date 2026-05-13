def is_palindrome(text):
    lower = text.lower()
    left, right = 0, len(lower) - 1
    while left < right:
        if lower[left] != lower[right]:
            return False
        left += 1
        right -= 1
    return True


def is_palindrome_sentence(text):
    cleaned = "".join(ch.lower() for ch in text if ch.isalpha())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    print(is_palindrome("Otto"))
    print(is_palindrome("ABCXcba"))
    print(is_palindrome_sentence("Was it a car or a cat I saw?"))
