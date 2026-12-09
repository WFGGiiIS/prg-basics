matrix = [
    [1, 2, 3],
    [2, 1, 3],
    [7, 0, 3]
]

sum_rows = [sum(row) for row in matrix]

num_cols = len(matrix[0])
total = 0

for j in range(num_cols):
    for i in range(len(matrix)):
        total += matrix[i][j] 
        print(i, j)

print(sum_rows, total)