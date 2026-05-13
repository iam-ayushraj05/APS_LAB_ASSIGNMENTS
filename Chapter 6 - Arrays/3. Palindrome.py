def is_palindrome(values):
    left, right = 0, len(values) - 1
    while left < right:
        if values[left] != values[right]:
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    print(is_palindrome(["One", "Test", " - ", "Test", "One"]))
    print(is_palindrome(["Max", "Mike", "Mike", "Max"]))
    print(is_palindrome(["Tim", "Tom", "Mike", "Max"]))
