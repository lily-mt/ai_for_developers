text = " PyThOn basics".strip().lower()

names = ["Ana", "Nika", "Luka", "Ana"]

prices = [12, 7, 25, 9]

days = ("Mon", "Tue", "Wed", "Thu", "Fri")

#01
print(text)
#02
print(names.count("Ana"))
names.remove("Ana")
print(names)

#03
print(max(prices))
print(min(prices))
print(sum(prices))

#04
print(days[0], days[4], days.index("Wed"))