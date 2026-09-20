#ask the user for their name and remove spaces
#right aand left and capitlise

name = input("what is your name ?").title().strip()
#split name into first and last name 

first, last=name.split(" ")
print(f"hello {first}")

#integer 
age=input("whats your age?").strip()
print(f"you are gettting {age} next year") 

age = 25
age = str(age)
age += "1" #this one will work cusits string ""
'''age+=1  #will not work '''
print(age)

name=""
name=bool(name)
print(name) #this will gave me false if its empty

age=input("whats your age? ")
age=int(age) #ineed to put in integrs then calculate

age += 1
print(age)
age **= 2 #power 
"""




""" 
x=3.99
y= -4
z = 2
 result = round(x, 1) # 3.9 t7df al fwasel 
result = round(x)  #3
result = abs(y) # 4
result = pow(z, 2) #4
result = max( x, y, z)
result =math.sqrt(x) # al jther
result = math.ceil(x)  #4 ta9rib
resylt = math.floor(x) #3


import math #in the begning

print(math.pi)  #pi value
print(math.e)
 

if age>= 18:
    print("you are now sign up")
elif age<0:
    print("")
else:
    print("you must be 18 or higher")

age =25
 print("adult" if age>=18 else "minor")

\
 !!!!!! print(help(str)) #yorily swal7 n7taghm

\
credit_numbere = 1234-5678-9012
supsifc_digit= credit_numbere[0:5:2] [start: end: step]
supsifc_digit= credit_numbere[-1:-5:2] [start: end: step]
# al (-) ymchi bl3aks 
supsifc_digit= credit_numbere[-4:] [start: end: step]
#mn l5r w yji hapt
supsifc_digit= credit_numbere[::-1] [start: end: step]
#mn l5r w yji jay



 #fi blast round() 
 price=3.14545
 print(f"price is {price:.2f}") #output: 3,14
 print(f"price is {price:10}") #output:      3,14
 print(f"price is {price:010}") #output: 000003,14
 print(f"price is {price:<10}") #output: 3,14       
 print(f"price is {price:^10}") #output:   3,14( in the senter)
 print(f"price is {price:+}") #output +3,14 (ida (-)ydirha)
print(f"price is {price:,}") #output 3,145,450,
 

while x>0:
  x=floatngfgnfsk


  for x in range(1, 10 ,step):  ## n9der ndir reversed()
   print(x) ra7 yktn 1223445566

 criditnum=1234-567-809
 last_digit=criditnumber[-4:]
 print(f"xxxx-xxx-xx(last_digit)")


 #### format specific

price1=3.14566
price2=3.567
price3=12.77

print(f"price one is(price1:.2f))
print(f"price one is(price1:10))  ##space n9dr > ou < rghit or left
print(f"price one is(price1:+)) ydir al ishara 
print(f"price one is(price1:,)) ydir ,
print(f"price one is(price1:+,.2f)")
      
####dictionary

capitels={"usa:washington"
          "algeria:algeries"}
print(capitels.get("usa")) ## y3tini li m3aha
p(capitels.update({"germeni":"berlin"}))
capitels.pop("algeria") ##y7dfha
capitels.popitem() ##y7df a5r item
capitels.clear() ##y7df klsh
print(capitel.keys())##y3tini l usa algeria
print(capitel.values()) ## ya3tini l washentin   ##N9DR NST5DM L FOR 5IR


## while loop 
nst5dm break bach n5rj kaml 
nst5dm continue bach y3awd mn lfo9 


