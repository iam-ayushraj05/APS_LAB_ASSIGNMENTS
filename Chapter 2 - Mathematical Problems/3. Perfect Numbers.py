def calc_perfect_numbers(max_exclusive):
    results = []
    for num in range(2, max_exclusive):
        divisor_sum = 1
        for i in range(2, num // 2 + 1):
            if num % i == 0:
                divisor_sum += i
        if divisor_sum == num:
            results.append(num)
    return results


if __name__ == "__main__":
    print(calc_perfect_numbers(10000))
