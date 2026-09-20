import random

hangman=["    o     ",
         "    |    ",
         "   ─|─   ",
         "    |     ",
         "   / \    "]


def printing_beginning(random_choise):
  
  print("*********************")
  print()
  for _ in range(len(random_choise)):
    print("_",end=" ")
  print()
  print("*********************")  

def gessing(random_choise,x,guessed_letters):
  letter=input("guess a letter: ")
  while not letter.isalpha():
    letter=input("please guess a letter (a-z): ")
  if letter in random_choise:
   return letter, x
  else:
   return None , x+1
 
def printing_hangman(x):
  print("*********")
  for f in range(x+1):
   print(hangman[f])
  print("*********")


def printing_noun(random_choise,guessed_letters):
  print("*********************")
  print()
  for ch in random_choise:
   if ch in guessed_letters:
        print(ch, end=" ")
   else:
        print("_", end=" ")
  print()
  print("*********************")  

def check_winning(x,guessed_letters,random_choise):
  if x==4:
    print(f"you lose!! the word is {random_choise}")
    return input("do you want to play agin(y/n)? ").upper(),False
  
  else:
    for ch in random_choise:
      if ch not in guessed_letters:
       print(f"you lose!! the word is {random_choise}")
       return input("do you want to play agin(y/n)? ").upper(),False
      else:
       print(f"you win!!the word is {random_choise}")
       return input("do you want to play agin(y/n)? ").upper(),False

def main():
  print("*************************************************")
  print("           welcome to a hangman game!!           ")
  print("*************************************************")
  print()
  game="Y"
  while game=="Y":
    is_runing=True
    x=-1
    guessed_letters=[]
    choice=("apple","bnanna","orange","lemone","door","phone","televsion")
    random_choise=random.choice(choice)
    

    printing_beginning(random_choise)
    while is_runing:
     
      letter,x = gessing(random_choise,x,guessed_letters)
      if letter is not None:
       guessed_letters.append(letter)
       printing_noun(random_choise,guessed_letters)

      else:
       printing_hangman(x)

      game,is_runing=check_winning(x,guessed_letters,random_choise)  
  print("thank you!! and have a good day")    


if __name__ == "__main__":
    main()