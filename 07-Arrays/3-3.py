array = [8, 2, 5, 1, 9]
count = 0

while count < len(array):
    array[count] = array[count] ** 2
    count += 1

print(array)