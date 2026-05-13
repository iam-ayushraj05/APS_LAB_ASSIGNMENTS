def find_proper_divisors(n):
    divisors = []
    for i in range(1, n // 2 + 1):
        if n % i == 0:
            divisors.append(i)
    return divisors


def calc_friends(max_exclusive):
    friends = {}
    for i in range(2, max_exclusive):
        sum1 = sum(find_proper_divisors(i))
        sum2 = sum(find_proper_divisors(sum1))
        if i == sum2 and sum1 != sum2:
            friends[i] = sum1
    return friends


if __name__ == "__main__":
    print(calc_friends(300))
