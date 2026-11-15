# name=str(input("enter your name: "))
# age=int(input("enter your age: "))
# card=int(input("how much card u wsant: "))
# Vip=bool(input("is the buyer a VIP? (true/false): "))
# spendingMoney=int(input("how much money u want to spend: "))
# cardPrice=0
# totalPrice=0
# newprice=0
# sale=0
# float(sale)
# check=False
# for i in range(card):
#     buyerAge=int(input("enter the age of the buyer: "))
    
   
#     if buyerAge<12:
#        cardPrice=5
#        totalPrice+=cardPrice
#     elif buyerAge<=17:
#        cardPrice=8
#        totalPrice+=cardPrice
#     elif buyerAge<=59:
#        cardPrice=12
#        totalPrice+=cardPrice
#     else:
#        cardPrice=6
#        totalPrice+=cardPrice

# if card>=3 and card<=5:
#     newprice=totalPrice*0.9
#     sale=0.1
# elif card>5:
#     newprice=totalPrice*0.8
#     sale=0.2
# if Vip:
#     newprice=totalPrice*0.95
#     sale=sale+0.05

    
# if spendingMoney>=newprice:
#     print(f"your change is {spendingMoney-newprice}")
#     check=True
        
# else:
#         print(f"you need to spend {newprice-spendingMoney} more")
        


# print(f"name {name}, card {card}, firstprice {totalPrice}, sale {round(sale*100)}%, newprice {round(newprice,2)}, check { check} ")

    

day=int(input("what day were u born: ")) 
dcmonth=int(input("wich month were u born: "))
month=month*30+day
year=int(input("what year were u born: "))
tomonth=331
toyear=2026

if tomonth>=month:
    tomonth-=month

else:
    tomonth=360-(month-tomonth)
    toyear-=1



print(f"year {toyear-year} , month {tomonth//30}, day {tomonth%30}")


