def to_binary(n):
    if n <= 1:
        return str(n)
    return to_binary(n // 2) + str(n % 2)


def to_octal(n):
    if n < 8:
        return str(n)
    return to_octal(n // 8) + str(n % 8)


def to_hex(n):
    hex_chars = "0123456789ABCDEF"
    if n < 16:
        return hex_chars[n]
    return to_hex(n // 16) + hex_chars[n % 16]


if __name__ == "__main__":
    print(to_binary(42))
    print(to_octal(42))
    print(to_hex(77))
