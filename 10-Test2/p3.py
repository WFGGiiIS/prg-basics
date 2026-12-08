def f(array2D):
    totalrows = 0
    totalcolumns = 0

    n = len(array2D[0])
    for r in range(n):
        for c in range(len(array2D)):
            totalcolumns += array2D[r][c]
    return totalcolumns

print(f([[3,7,2], [4,2,5], [5,2,1]]))