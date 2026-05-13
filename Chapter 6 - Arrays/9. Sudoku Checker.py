def is_sudoku_valid(board):
    for i in range(9):
        if sorted(board[i]) != list(range(1, 10)):
            return False
        col = [board[r][i] for r in range(9)]
        if sorted(col) != list(range(1, 10)):
            return False
    for br in range(3):
        for bc in range(3):
            block = []
            for r in range(3):
                for c in range(3):
                    block.append(board[br*3+r][bc*3+c])
            if sorted(block) != list(range(1, 10)):
                return False
    return True


if __name__ == "__main__":
    valid = [[5,3,4,6,7,8,9,1,2],[6,7,2,1,9,5,3,4,8],[1,9,8,3,4,2,5,6,7],
             [8,5,9,7,6,1,4,2,3],[4,2,6,8,5,3,7,9,1],[7,1,3,9,2,4,8,5,6],
             [9,6,1,5,3,7,2,8,4],[2,8,7,4,1,9,6,3,5],[3,4,5,2,8,6,1,7,9]]
    print(is_sudoku_valid(valid))
