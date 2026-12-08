def f(player1, player2):
    total1 = 0
    total2 = 0
    for i in player1:
        if i == "A" or i == "K" or i == "Q" or i == "J" or i == "T":
            total1 += 10
        else:
            total1 += int(i)
    for i in player2:
        if i == "A" or i == "K" or i == "Q" or i == "J" or i == "T":
            total2 += 10
        else:
            total2 += int(i)
    return total1 >= total2

print(f("AQ674", "KKK23"))