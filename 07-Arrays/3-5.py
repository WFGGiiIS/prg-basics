array = [15, 8, 31, 47, 2, 19]
mean = 0

for i in array:
    mean += i
mean = mean / len(array)

print(array, round(mean, 2))