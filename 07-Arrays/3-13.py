arr = [15, 38, 7, 23, 14]
number = int(input("Enter your number to check if it's in the array: "))

def occurs(number, array):
    return number in array

print(f"number {number} appears in the array: {occurs(number, arr)}")