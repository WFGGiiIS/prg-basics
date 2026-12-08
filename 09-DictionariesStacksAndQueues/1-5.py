countries = [
    {"name": "Poland", "population": 38000000},
    {"name": "China", "population": 1500000000}, 
    {"name": "India", "population": 1500000000},
    {"name": "Ukraine", "population": 45000000},
    {"name": "USA AMERICAAAAA", "population": 319000000}
]

print("COUNTRY     POPULATION")
for k in countries:
    c = k['name']
    p = k['population']
    print(c,  p)