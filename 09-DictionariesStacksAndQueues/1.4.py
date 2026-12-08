person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming","excursions"],
   "married": True,
   "phone":{"landline":"123444321","mobile":"777888999"}
}

person["surname"] = "Nowak"
person["married"] = False
person["gender"] = "male"
person["hobby"].append("bicycle")
person["phone"]["work_mobile"] = "313131444"

print(person['name'])
print(person['hobby'])
print(person)
print(person["surname"])
print(person['married'])
print(person['gender'])
print(person["hobby"])
print(person["phone"])
for key,value in person.items():
    print(f"{key}:{value}")

