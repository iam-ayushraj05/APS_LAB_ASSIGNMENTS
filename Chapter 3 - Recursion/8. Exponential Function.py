def is_power_of_2(n):
    if n == 1:
        return True
    if n <= 0 or n % 2 != 0:
        return False
    return is_power_of_2(n // 2)


def power_of(value, exponent):
    if exponent == 0:
        return 1
    return value * power_of(value, exponent - 1)


def power_of_iterative(value, exponent):
    result = 1
    for _ in range(exponent):
        result *= value
    return result


if __name__ == "__main__":
    print(is_power_of_2(16))
    print(is_power_of_2(10))
    print(power_of(4, 2))
    print(power_of_iterative(2, 8))
