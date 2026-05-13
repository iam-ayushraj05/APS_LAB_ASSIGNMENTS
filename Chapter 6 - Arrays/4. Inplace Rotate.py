def rotate_inplace(values2dim):
    n = len(values2dim)
    for i in range(n):
        for j in range(i + 1, n):
            values2dim[i][j], values2dim[j][i] = values2dim[j][i], values2dim[i][j]
    for row in values2dim:
        row.reverse()
    return values2dim


if __name__ == "__main__":
    matrix = [[1,2,3],[4,5,6],[7,8,9]]
    print("Original:", matrix)
    rotate_inplace(matrix)
    print("Rotated:", matrix)
