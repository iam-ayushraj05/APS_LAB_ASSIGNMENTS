def count_digits(value):
    if value < 10:
        return 1
    return 1 + count_digits(value // 10)


def calc_sum_of_digits(value):
    if value < 10:
        return value
    return (value % 10) + calc_sum_of_digits(value // 10)


if __name__ == "__main__":
    print(count_digits(1234))
    print(calc_sum_of_digits(1234))
