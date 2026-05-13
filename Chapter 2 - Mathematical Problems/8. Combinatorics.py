import math


def solve_a2_b2_c2():
    results = []
    for a in range(1, 100):
        for b in range(a, 100):
            c = int(math.sqrt(a * a + b * b))
            if c < 100 and a * a + b * b == c * c:
                results.append((a, b, c))
    return results


def solve_a2_b2_c2_d2():
    results = []
    for a in range(1, 20):
        for b in range(a, 20):
            for c in range(1, 20):
                value = a * a + b * b - c * c
                if value > 0:
                    d = int(math.sqrt(value))
                    if d < 20 and a * a + b * b == c * c + d * d:
                        results.append((a, b, c, d))
    return results


if __name__ == "__main__":
    for t in solve_a2_b2_c2()[:5]:
        print(t)
