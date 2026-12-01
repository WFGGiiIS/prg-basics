arr = [2, 3, 2, 5, 8, 1, 9, 8]
string = ''
index = 0

while index < len(arr):
    curr_num = arr[index]
    count = arr.count(curr_num)
    if count == 1:
        string = string + str(arr[index]) + ' '
    index += 1

print(string)