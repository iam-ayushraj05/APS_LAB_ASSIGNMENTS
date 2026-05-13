def spiral_traversal(values2dim):
    result = []
    if not values2dim:
        return result
    top, bottom = 0, len(values2dim) - 1
    left, right = 0, len(values2dim[0]) - 1
    while top <= bottom and left <= right:
        for i in range(left, right + 1):
            result.append(values2dim[top][i])
        top += 1
        for i in range(top, bottom + 1):
            result.append(values2dim[i][right])
        right -= 1
        if top <= bottom:
            for i in range(right, left - 1, -1):
                result.append(values2dim[bottom][i])
            bottom -= 1
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(values2dim[i][left])
            left += 1
    return result


if __name__ == "__main__":
    nums = [[1,2,3,4],[12,13,14,5],[11,16,15,6],[10,9,8,7]]
    print(spiral_traversal(nums))
