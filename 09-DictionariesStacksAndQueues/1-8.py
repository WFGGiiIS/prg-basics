price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}

total = 0
total_after_disc = 0
list = []
discounted_list = []

for i in price_list.items():
    list.append(i)
    total += i[1]

for i in price_list.items():
    discounted = round(int(i[1]) - int(i[1]) * 0.1, 2)
    total_after_disc += discounted
    discounted_list.append(i[0])
    discounted_list.append(discounted)

print(price_list)
print(round(total,2))
print(discounted_list)
print(round(total_after_disc, 2))
