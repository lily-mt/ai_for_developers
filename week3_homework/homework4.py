numbers = [12, 7, 25, 9] 
grades = {"Ana": 92, "Nika": 58, "Luka": 76, "Mari": 88}


#01
def calculate_total(numbers):
    return sum(numbers)

print(calculate_total(numbers))

#02

def is_adult(age):
   return age>18

for n in numbers:
    print(n, is_adult(n))
        


#03

def find_max_grade(grades):
    max_grade = 0
    name = ""
    for key, value in grades.items():
        if value > max_grade:
            max_grade = value
            name = key
    return name
print(find_max_grade(grades))

#04
def passed_students(grades):
    new_students=dict()
    for key, value in grades.items():
        if value>=60:
            new_students[key]=value
    return new_students

print(passed_students(grades))


