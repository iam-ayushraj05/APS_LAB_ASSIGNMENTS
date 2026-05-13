def is_binary_number(number):
    return all(ch in "01" for ch in number)


def binary_to_decimal(number):
    result = 0
    for ch in number:
        result = result * 2 + int(ch)
    return result


def hex_to_decimal(hex_str):
    hex_digits = "0123456789ABCDEF"
    result = 0
    for ch in hex_str.upper():
        result = result * 16 + hex_digits.index(ch)
    return result


if __name__ == "__main__":
    print(is_binary_number("10101"))
    print(binary_to_decimal("111"))
    print(hex_to_decimal("AB"))
