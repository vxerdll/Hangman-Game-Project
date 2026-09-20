import random
import time
from words import fruits,animals,things
hangman={
         0:("   o  ",
           "     ",
           "     "),

         1:("   o  ",
           "   | ",
           "     "),

         2:("   o  ",
           "  /| ",
           "     "),

         3:("   o  ",  
           "  /|\\ ",
           "     "),

         4:("   o  " , 
           "  /|\\ ",
           "  /    "),

         5:("   o  "  ,
           "  /|\\ ",
           "  / \\ ")}


def hint(random_choice):
  for _ in range(len(random_choice)):
    print("_", end=" ")
  print()
def word(gessed_letters,random_choice):
  
  for ch in random_choice :
   if ch in gessed_letters:
     print(ch,end=" ")
   else:
     print("_", end=" ")
  print()
 


def printing_hangman(wrong_gessing):
  print("*********************")
  print("hangman💀💀:")
  for x in hangman[wrong_gessing]:
   print(x)
  print("*********************")


def main():
  print("╔══════════════════════════════╗")
  print("        🎮 hangman game         ")
  print("╚══════════════════════════════╝")
  print()
  print("1. 🍎 fruits / فاكهة")
  print("2. 🐇 animals / حيوانات")
  print("3. 🚪 things / اشياء")
  print()
  topic=input("choose a topic to play:")
  while topic not in ("1" ,"2" ,"3"):
    topic=input("please choose a topic to play(1-3):")

  match topic:
    case "1":
      print()
      random_choice=random.choice(fruits)
      print("Category: 🍎 fruits / فاكهة")
      print()
    case "2":
      print()
      random_choice=random.choice(animals)
      print("Category:🐇 animals / حيوانات")
      print()
    case "3":
      print()
      random_choice=random.choice(things)
      print("Category: 🚪 things / اشياء")
      print()

  print("Choosing a word...")
  time.sleep(1)
  print("Get ready! 🎮")
  time.sleep(1)
  print("the word: ")
  hint(random_choice)
  
  is_runing=True
  wrong_gessing=0
  gessed_letters=[]
  hearts=6

  while is_runing:
    print()
    for _ in range(hearts):
      print("♥",end=" ")
    
    print()
    letter = input("guess a letter: ").lower()
    print()
    print("*********************")
    time.sleep(1.2)

    while letter in gessed_letters:
      print("you allredy gessed that letter!")
      letter = input("guess a letter: ").lower()
    
    while not letter.isalpha() or len(letter)!=1:
      print()
      print("*********************")
      print("invalid messege")
      print("*********************")
      print()
      letter = input(" please guess a single letter: ").lower()
      print("*********************")

    

    if letter in random_choice:
      print("correct!!")
      gessed_letters.append(letter)
      word(gessed_letters,random_choice)
    else:
      print("wrong!!")
      printing_hangman(wrong_gessing)
      wrong_gessing+=1
      hearts-=1
      if wrong_gessing<len(hangman):
            print("the word:")
            word(gessed_letters,random_choice)
            print()
      elif wrong_gessing==len(hangman):
        print("💀 GAME OVER 💀")
        time.sleep(1)
        print(f"you lose!! the right answer is {random_choice}")
        is_runing=False

    
    win=True
    for ch in random_choice:
      if ch not in gessed_letters:
       win=False
       break  
    if win:
     print(f"you win!! the right answer is {random_choice}")
     is_runing=False


      
if __name__ == "__main__":
   main()
   

