arr1 = [4, 36, 12, 28, 9, 44, 5]
arr2 = [5, 1, 36]
count = 0
result = ''

while count < len(arr1):
    if arr1[count] not in arr2:
        result = result + str(arr1[count]) + " "
    count += 1

print(result)