def bubblesort(array):
    n = len(array)
    for i in range(n-1):
        for j in range(n-i-1):
            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
    return array

print(bubblesort([5, 1, 0, 78, 34, 12, 7]))
print(bubblesort([90, 34, 14, 75, 43, 50]))
print(bubblesort([67, 61, 10, 2, 4, 9, 5]))