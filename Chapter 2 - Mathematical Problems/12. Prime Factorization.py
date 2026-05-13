def calc_prime_factors(value):
    factors = []
    divisor = 2
    remaining = value
    while remaining > 1:
        while remaining % divisor == 0:
            factors.append(divisor)
            remaining //= divisor
        divisor += 1
    return factors


if __name__ == "__main__":
    print(calc_prime_factors(8))
    print(calc_prime_factors(14))
    print(calc_prime_factors(1155))
