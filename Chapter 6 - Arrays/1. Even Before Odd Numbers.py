def order_even_before_odd(numbers):
    evens = [n for n in numbers if n % 2 == 0]
    odds = [n for n in numbers if n % 2 != 0]
    return evens + odds


if __name__ == "__main__":
    print(order_even_before_odd([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
