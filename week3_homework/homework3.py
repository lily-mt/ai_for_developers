products = {"apple": 3, "bread": 5, "milk": 4, "coffee": 12}


#01
products["cheese"]=8
products["coffee"]=14
print(products)

#02
for key, value in products.items():
    if products[key]>5:
        print(key, value)

#03
max_price=0
for key, value in products.items():
    if value>max_price:
        max_price=value
        name=key
print(f"max price: {name}, {max_price}")



students = {

1: {"name": "Ana", "grade": 92},

2: {"name": "Nika", "grade": 58},

3: {"name": "Luka", "grade": 76}

}

#04
for student in students.values():
    if student["grade"]>60:
        print(f"more than 60 {student["name"]}, {student["grade"]}")

#05
students["4"] = {
    "name": "Mari",
    "grade": 88
}
print(students)


