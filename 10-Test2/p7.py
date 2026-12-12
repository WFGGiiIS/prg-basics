def f(array):
    count = 0
    for i in array:
        if len(i) >= 4 and len(i) <= 12:
            check_variable = 0
            for char in i:
                if char.islower() or char.isdigit() or char == "_":
                    check_variable += 1
            if check_variable == len(i):
                count += 1
    return count

print(f(["uek", "water_7_x", "anna.may", "a_b_c_d_e_f"]))