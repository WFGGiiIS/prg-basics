def f(first_letter, last_letter):
    with open("10-Test2/data.txt", "r") as file:
        for i in file:
            print(i)

print(f("w", "d"))