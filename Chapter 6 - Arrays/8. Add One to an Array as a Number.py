def add_one(digits):
    carry = 1
    for i in range(len(digits) - 1, -1, -1):
        total = digits[i] + carry
        digits[i] = total % 10
        carry = total // 10
    if carry:
        digits.insert(0, carry)
    return digits


if __name__ == "__main__":
    print(add_one([1, 3, 2, 4]))
    print(add_one([9, 9, 9, 9]))
