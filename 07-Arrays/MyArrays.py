def second_largest(arr):
    max = 0
    second_max = 0
    index = 0
    while index < len(arr):
        if arr[index] > max:
            max = arr[index]
        index += 1
    index = 0
    while index < len(arr):
        if arr[index] > second_max and arr[index] < max:
            second_max = arr[index]
        index += 1
    return second_max

def max_and_min(arr):
    max = 0
    min = arr[0]
    index = 0
    while index < len(arr):
        if arr[index] > max:
            max = arr[index]
        if arr[index] < max and arr[index] < min:
            min = arr[index]
        index += 1
    return min, max

def median(arr):
    arr = sorted(arr, key=None, reverse=False)
    if len(arr) % 2 != 0:
        result = arr[int((len(arr) - 1) / 2)]
        return result
    else:
        first_v = arr[int(len(arr) / 2)]
        second_v = arr.index(first_v)
        second_v += 1
        result = (first_v + second_v) / 2
        return result

def string(arr):
    string = ''
    for i in arr:
        if i == arr[int(len(arr) - 1)]:
            string = string + str(i)
        else:    
            string = string + str(i) + '-'
    return string
