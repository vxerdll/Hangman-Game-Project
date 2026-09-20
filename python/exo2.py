

username=input("enter your username : ")
rule1=username.isdigit()
rule2=len(username) #t7sb tolo
rule3=username.find(" ")
if rule1=="true" or rule2>12 or rule3!="-1":
 print("unvalid")
else:
 print("valide")

