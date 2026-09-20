print("*** CALCULATER PROGRAM ***")
operater =input("enter your operater (+, -, *, /): ")
a=float(input("enter the first number: "))
b=float(input("enter the second number: "))
if operater == "+":
   r=a+b
   print(f"the result is : {r}")
elif operater == "-":
   r=a-b
   print(f" the result is : {r}")
elif operater == "*":
   r=a*b
   print(f" the result is : {r}")
elif operater == "/":
    if b==0:
     print("can not do that in math !")
  
    else:
     r=a/b
     print(f" the result is : {r}")