customer=str(input("enter your name: "))
customer_age=int(input("enter your age: "))
buy=int(input("how much product do u want: "))
price=0
sale=0
fast_service=str(input("fast service(yes or no): ")).lower()
promcode=str(input("do u have a promcode (yes or no): ")).lower()
delivery_price=0
new_price=0
spending_money=int(input("how much money do u want to spend: "))
buyed=0


for i in range(buy):
    product_name=str(input("enter product name: "))
    product_price=int(input("enter product price: "))
    product_quantity=int(input("enter product quantity: "))
   
    if product_price < 0:
        product_price = 0
    if product_quantity <= 0:
        product_quantity = 0
    
    buyed+=product_quantity
    item_price=product_quantity*product_price
    price+=item_price
    

    if product_quantity>=5:
        item_price*=0.9
        sale+=0.1
    new_price+=item_price

if new_price>=100 and new_price<=200:
    new_price*=0.95
    sale+=0.05
elif new_price>200:
    new_price*=0.9
    sale+=0.1

if fast_service=="no" and new_price<300:
    delivery_price=5
elif fast_service=="yes" and new_price<300:
    delivery_price=15

if promcode=="yes":
    code=str(input("enter code: ")).upper()
    if code=="PYTHON10":
        new_price*=0.9
        sale+=0.1

new_price+=delivery_price

if new_price<=spending_money:
    change=round(spending_money-new_price)
    payment_status = "წარმატებული"
    
else:
    payment_status = "წარუმატებელი"
    print(f"u need to add {new_price-spending_money}")



print(f"customer name is {customer}, buyed {buyed}, first price {price}, sale {round(sale*100)}%, delivery price {delivery_price}, final price {new_price}, payment status {payment_status} ")




v



