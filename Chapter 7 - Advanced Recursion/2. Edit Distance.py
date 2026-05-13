def edit_distance(str1, str2):
    s1 = str1.lower()
    s2 = str2.lower()

    def helper(i, j):
        if i == 0:
            return j
        if j == 0:
            return i
        if s1[i-1] == s2[j-1]:
            return helper(i-1, j-1)
        insert = helper(i, j-1) + 1
        delete = helper(i-1, j) + 1
        replace = helper(i-1, j-1) + 1
        return min(insert, delete, replace)

    return helper(len(s1), len(s2))


if __name__ == "__main__":
    print(edit_distance("Micha", "Michael"))
