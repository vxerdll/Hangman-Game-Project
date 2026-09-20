import random
import time
from words import fruits,animals,things
hangman={0:("     ",
           "     ",
           "     "),

         1:("   o  ",
           "     ",
           "     "),

         2:("   o  ",
           "   | ",
           "     "),

         3:("   o  ",
           "  /| ",
           "     "),

         4:("   o  ",  
           "  /|\\ ",
           "     "),

         5:("   o  " , 
           "  /|\\ ",
           "  /    "),

         6:("   o  "  ,
           "  /|\\ ",
           "  / \\ ")}

def word(gessed_letters,random_choice):
  
  for ch in random_choice :
   if ch in gessed_letters:
     print(ch,end=" ")
   else:
     print("_", end=" ")
  print()
 


def printing_hangman(wrong_gessing):
  print("*********************")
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
  print("1. 🚪 things / اشياء")
  print()
  topic=input("choose a topic to play:")
  while not topic.isdigit():
    topic=input("hello there!! shose a topic to play:")

  match topic:
    case "1":
      random_choice=random.choice(fruits)
    case "2":
      random_choice=random.choice(animals)
    case "3":
      random_choice=random.choice(things)
       
  
  is_runing=True
  wrong_gessing=0
  gessed_letters=[]
  while is_runing:
    
    
    print()
    print("*********************")
    letter = input("guess a letter: ").lower()
    print("*********************")
    print()
    time.sleep(1)

    while letter in gessed_letters:
      print("you allredy gessed that letter!")
      letter = input("guess a letter: ").lower()
    
    while not letter.isalpha() or len(letter)!=1:
      print("*********************")
      print("invalid messege")
      letter = input("guess a letter: ").lower()
      print("*********************")

    

    if letter in random_choice:
      print("correct!!")
      gessed_letters.append(letter)
      word(gessed_letters,random_choice)
    else:
      print("wrong!!")
      printing_hangman(wrong_gessing)
      wrong_gessing+=1

    if wrong_gessing==len(hangman):
        print("you lose!!")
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
   

