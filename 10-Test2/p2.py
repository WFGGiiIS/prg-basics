def f(arr):
    sus_number = 0
    prev_number = arr[0]
    if len(arr) >= 3:
        for i in arr:
            if i != prev_number:
                sus_number_count = arr.count(i)
                if sus_number_count == 1:
                    sus_number = i
                    return sus_number
            prev_number = i

print(f([7,7,7,7,7,8,7,7]))