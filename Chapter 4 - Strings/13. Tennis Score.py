def tennis_score(score, player1_name, player2_name):
    points = {"0": "Love", "1": "Fifteen", "2": "Thirty", "3": "Forty"}
    p1, p2 = map(int, score.split(":"))

    if p1 >= 3 and p2 >= 3:
        if p1 == p2:
            return "Deuce"
        elif p1 - p2 == 1:
            return f"Advantage {player1_name}"
        elif p2 - p1 == 1:
            return f"Advantage {player2_name}"
        elif p1 - p2 >= 2:
            return f"Game {player1_name}"
        else:
            return f"Game {player2_name}"

    if p1 >= 4 and p1 - p2 >= 2:
        return f"Game {player1_name}"
    if p2 >= 4 and p2 - p1 >= 2:
        return f"Game {player2_name}"

    return f"{points[str(p1)]} {points[str(p2)]}"


if __name__ == "__main__":
    print(tennis_score("1:0", "Micha", "Tim"))
    print(tennis_score("3:3", "Micha", "Tim"))
    print(tennis_score("6:4", "Micha", "Tim"))
