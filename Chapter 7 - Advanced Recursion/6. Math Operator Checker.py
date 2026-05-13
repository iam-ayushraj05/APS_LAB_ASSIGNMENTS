def find_all_combinations(values):
    results = {}

    def solve(pos, expression, current_val):
        if pos == len(values):
            try:
                result = eval(expression)
                results[expression] = result
            except:
                pass
            return
        digit = str(values[pos])
        solve(pos + 1, expression + digit, 0)
        solve(pos + 1, expression + "+" + digit, 0)
        solve(pos + 1, expression + "-" + digit, 0)

    solve(1, str(values[0]), 0)
    return results


def all_combinations_with_value(target):
    all_combos = find_all_combinations(list(range(1, 10)))
    return [expr for expr, val in all_combos.items() if val == target]


if __name__ == "__main__":
    combos = find_all_combinations([1, 2, 3])
    for expr, val in combos.items():
        print(f"{expr}={val}")
    print("\nCombinations for 100:")
    for expr in all_combinations_with_value(100):
        print(f"  {expr}")
