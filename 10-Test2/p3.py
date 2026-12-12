def f(array2D):
    totalrows = []
    totalcolumns = []

    n = len(array2D[0])
    for c in range(n):
        total = 0
        for r in range(len(array2D)):
            total += array2D[r][c]
        totalcolumns.append(total)
    for r in range(n):
        total2 = 0
        for c in range(len(array2D)):
            total2 += array2D[r][c]
        totalrows.append(total2)
    return totalcolumns == totalrows

print(f([[3,7,2], [4,2,5], [9,2,1]]))

[3, 7, 2]
[4, 2, 5]
[5, 2, 1]