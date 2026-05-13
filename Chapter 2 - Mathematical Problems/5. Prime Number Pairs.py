def calc_primes_up_to(max_value):
    is_prime = [True] * (max_value + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, max_value // 2 + 1):
        if is_prime[i]:
            for j in range(i + i, max_value + 1, i):
                is_prime[j] = False
    return [n for n in range(2, max_value + 1) if is_prime[n]]


def calc_pairs(max_value, distance):
    primes = set(calc_primes_up_to(max_value + distance))
    return {n: n + distance for n in range(2, max_value)
            if n in primes and (n + distance) in primes}


if __name__ == "__main__":
    print("Twins:", calc_pairs(50, 2))
    print("Cousins:", calc_pairs(50, 4))
    print("Sexy:", calc_pairs(50, 6))
