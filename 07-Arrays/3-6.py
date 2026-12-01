array = [15, 8, 31, 47, 2, 19]
count = 0
mean = 0

while count < len(array):
    mean += array[count]
    count += 1
mean = mean / len(array)

print(array, round(mean, 2))