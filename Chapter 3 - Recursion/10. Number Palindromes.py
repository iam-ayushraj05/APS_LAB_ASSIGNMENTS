def is_number_palindrome(number):
    if number < 0:
        return False
    if number < 10:
        return True
    num_digits = 0
    temp = number
    while temp > 0:
        num_digits += 1
        temp //= 10
    divisor = 10 ** (num_digits - 1)
    first = number // divisor
    last = number % 10
    if first != last:
        return False
    remaining = (number % divisor) // 10
    return is_number_palindrome(remaining)


if __name__ == "__main__":
    print(is_number_palindrome(7))
    print(is_number_palindrome(171))
    print(is_number_palindrome(47742))
