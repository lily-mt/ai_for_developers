#string methods and list

# text="  PYTHON is FUN and python is USEFUL  ".strip()
# count=text.lower().count("python")
# newText=text.lower().replace("python", "java").title()

# print(count , newText)

# countred=0
# countblue=0
# cntpy=0
# text2="  red blue RED green red BLUE".strip().lower().split()

# for x in text2:
#     if x =="red":
#         countred+=1
#     if x=="blue":
#         countblue+=1

# if countred>=3:
#     print("Red is popular")
# else:
#     print("Not enough red")
# print(f"red {countred}, blue {countblue}")


# text3="  python makes coding fun PYTHON is useful  ".strip().lower().split()

# for i in text3:
#     if i=="python":
#         cntpy+=1
# if cntpy>=2:
#     print("keyword repeated")
# else:
#     print("keyword not repeated")


    
#while loops
cnt=0

num=int(input("enter natural namber: "))

while num!=0:
    if num%2==1:
        cnt+=num
    num-=1

print(cnt)