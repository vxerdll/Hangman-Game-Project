print("****** CONCESSION ******")
concession={"POPCORN": 6.00,
            "HOTDOG": 5.00,
            "ASST CANDY": 5.00,
            "SODA": 4.00,
            "BOTTLED WATER": 1.00}

cart=[]
total=0

for key,value in concession.items():
  print(f"{key:13}:.......${value:.2f}")
print("*********************")
while True:
   order=input("enter your order (q for quit): ").upper()
   if order== "Q":
      break
   elif concession.get(order) is not None:
      cart.append(order)
print()
print("*******YOUR ORDER*******")
for order in cart:
  total=concession.get(order)+total
  print(order , end=" ")
print()
print(f"your total is ${total:.2f}")
