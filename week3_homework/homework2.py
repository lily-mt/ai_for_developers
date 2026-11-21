students = [

("Ana", 19, 92),

("Nika", 16, 58),

("Luka", 21, 76),

("Mari", 17, 88)
]

#01
for name, age, grade in students:
    if age>=18:
        print(f"სრულწლოვანი{name}")

#02
for name, age, grade in students:
    if grade>=60:
        print(f"ქულა 60-ზე მეტი {name}")

#03
cnt=0
for name, age, grade in students:
    if age>=18:
        cnt+=1
print(f"count 18> {cnt}")

#04
max_age=0
for name, age, grade in students:
    if age>max_age:
        max_age=age
    
for name, age, grade in students:
    if age==max_age:
        print(f"oldest {name}")
