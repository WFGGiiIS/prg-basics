array = [34, 7, 19, 4, 21, 8]
count = 0
total = 0

while count < len(array):
    if array[count] % 2 == 0:
        total += 1
    count += 1

print(total)