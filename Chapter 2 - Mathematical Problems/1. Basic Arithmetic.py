def calc(m, n):
    return m * n // 2 % 7


def calc_sum_and_count_all_numbers_div_by_2_or_7(max_exclusive):
    count = 0
    total = 0
    for i in range(1, max_exclusive):
        if i % 2 == 0 or i % 7 == 0:
            count += 1
            total += i
    return {"count": count, "sum": total}


def is_even(n):
    return n % 2 == 0


def is_odd(n):
    return n % 2 != 0


if __name__ == "__main__":
    print("calc(6,7):", calc(6, 7))
    print("calc(5,5):", calc(5, 5))
    print("div by 2 or 7 up to 8:", calc_sum_and_count_all_numbers_div_by_2_or_7(8))
    print("is_even(4):", is_even(4))
    print("is_odd(7):", is_odd(7))
