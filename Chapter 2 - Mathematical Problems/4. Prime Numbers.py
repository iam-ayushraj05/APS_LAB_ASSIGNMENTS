def calc_primes_up_to(max_value):
    is_prime = [True] * (max_value + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, max_value // 2 + 1):
        if is_prime[i]:
            for j in range(i + i, max_value + 1, i):
                is_prime[j] = False
    return [n for n in range(2, max_value + 1) if is_prime[n]]


if __name__ == "__main__":
    print(calc_primes_up_to(50))
