array = [-15, 8, -31, 47, -2, 19]
count = 0
max = 0
min = 0
extra_num = 0

while count < len(array):
    if array[count] > extra_num and array[count] > max:
        max = array[count]
    elif array[count] < extra_num and array[count] < min:
        min = array[count]
    extra_num = array[count]
    count += 1

print(max, min)