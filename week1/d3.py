# A = {"Ana", "Nika", "Luka"}
# B = {"Nika", "Luka", "Mariam"} 
# C = {"Luka", "Mariam", "Gio"}

# print((B & (A | C)) - (A & B & C))


# text1 = "Python is fun and Python is useful" .lower().strip()
# text2 = "  PYTHON   is powerful  ".lower().strip()
# t1=set(text1.split())
# t2=set(text2.split())
# result=t1&t2
# print(result)

res=0
x=int(input(": "))
while x>0:
    num=x%10
    res=res*10+num
    x=x//10
print(res)
