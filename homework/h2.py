numbers = [12, 7, 25, 9]
grades = {"Ana": 92, "Nika": 58, "Luka": 76, "Mari": 88}

def calculate_total(numbers):
    total=0
    for i in numbers:
        total+=i
    
    return total

print(calculate_total(numbers))

def is_adult(age):
    
    if age>=18:
        return True
    else:
        return False


print(is_adult(20))


def find_max_grade(grades):
    max_grade=0
    for key, value in grades.items():
        if value>max_grade:
            name = key
            max_grade=value

    return (name, max_grade)

print(find_max_grade(grades))

