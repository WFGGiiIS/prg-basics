tuple = (50, 20, 40, 50, 30, 50)

for i in tuple:
    c = tuple.count(i)
    if c > 1:
        print(f"Value: {i}, Number of occurancies: {c}")
        break