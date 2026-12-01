arr = [2, 6, 4, 9, 7]
count = 0

def star(n):
    return "*" * n

while count < len(arr):
    send_to_f = star(arr[count])
    print(f"{arr[count]}: {send_to_f}")
    count += 1