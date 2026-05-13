def max_revenue(prices):
    if len(prices) < 2:
        return 0
    min_price = prices[0]
    max_profit = 0
    for price in prices[1:]:
        profit = price - min_price
        if profit > max_profit:
            max_profit = profit
        if price < min_price:
            min_price = price
    return max_profit


if __name__ == "__main__":
    print(max_revenue([250, 270, 230, 240, 222, 260, 294, 210]))
    print(max_revenue([0, 10, 20, 30, 40, 50, 60, 70]))
    print(max_revenue([70, 60, 50, 40, 30, 20, 10, 0]))
