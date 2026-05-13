def calc_checksum(digits):
    if not digits.isdigit():
        raise ValueError("illegal chars: not only digits")
    crc = 0
    for i, ch in enumerate(digits):
        crc += int(ch) * (i + 1)
    return crc % 10


if __name__ == "__main__":
    print(calc_checksum("11111"))
    print(calc_checksum("87654321"))
