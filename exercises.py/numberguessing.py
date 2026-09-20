import random
import time

print("~`~`~`~` NUMBER GUESSING GAME !! ~`~`~`~`")
print() 

low=input("select a low number: ")
print()
high=input("select a high number: ")
print()
low=int(low)
high=int(high)
guesses=0
endgame=False
is_prise=True
computer_num=random.randint(low,high)
 

while endgame==False:
 user_num=input(f"Now guess a number between({low} and {high}): ")
 while not user_num.isdigit():
   print("invalid guess!!")
   time.sleep(1.20)
   print()
   user_num=input(f" please guess a number between({low} and {high}): ")
 user_num = int(user_num)
 if computer_num<user_num:
   print("TOO HIGH!! try guessing a lower number")
   time.sleep(2.20)
   print()
   user_num = int(user_num)
   guesses+=1

 elif computer_num>user_num:
   print("TOO LOW!! try guessing a higher number")
   time.sleep(2.20)
   print()
   user_num = int(user_num)
   guesses+=1

 else:
   print(f"CORRECT!! {computer_num} is the right number indeed")
   time.sleep(2.20)
   endgame=True

while is_prise:
 if guesses <= 3:
   print()
   print(f"you guesses: {guesses} times !! so you get a : MYTHIC 🥇")
   is_prise=False
 elif guesses >3 and guesses<=6:
   print()
   print(f"you guesses: {guesses} times !! so you get a : LEGENDARY 🥈")
   is_prise=False
 if guesses > 6:
   print()
   print(f"you guesses: {guesses} times !! so you get a : EPIC 🥉")
   is_prise=False
print()
print("thank you for playig the game!! here is a cookie 🍪")

