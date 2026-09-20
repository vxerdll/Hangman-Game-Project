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

def topics():
  print("╔══════════════════════════════╗")
  print("        🎮 hangman game         ")
  print("╚══════════════════════════════╝")
  print()
  print("1. 🍎 fruits / فاكهة")
  print("2. 🐇 animals / حيوانات")
  print("3. 🚪 things / اشياء")
  print()
  topic=input("choose a topic to play: ")
  while topic not in ("1" ,"2" ,"3"):
    topic=input("please choose a topic to play(1-3): ")

  match topic:
    case "1":
      print()
      print("Category: 🍎 fruits / فاكهة")
      print()
      return fruits
    case "2":
      print()
      print("Category:🐇 animals / حيوانات")
      print()
      return animals
    case "3":
      print()
      print("Category: 🚪 things / اشياء")
      print()
      return things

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

def dificulty(topic):
  easy=[]
  medium=[]
  hard=[]

  print("**********************")
  print("1. Easy")
  print("2. Medium")
  print("3. Hard")
  difficulty=input("enter the dificulty: ")
  while difficulty not in ("1","2","3"):
    difficulty=input("please enter the dificulty (1-3): ")

  match difficulty:
    case "1":
     easy = [words for words in topic if len(words) < 4]
     return random.choice(easy)
    case "2":
     medium= [ words for words in topic if len(words)<6 and len(words)>=4]
     return random.choice(medium)
    case "3":
     hard= [words for words in topic if len(words)>=6]
     return random.choice(hard)


def printing_hangman(wrong_gessing):
  print("*********************")
  print("hangman💀💀:")
  for x in hangman[wrong_gessing]:
   print(x)
  print("*********************")

def hints(hint_help,wrong_gessing ,hintss,gessed_letters,random_choice,score):
   if hintss>0:
          print("*****************************")
         
   if hint_help=="Y":
              hint_letter=random.choice(list(random_choice))
              while hint_letter in gessed_letters:
                hint_letter=random.choice(list(random_choice))
              gessed_letters.append(hint_letter)
              print(f"the letter is: {hint_letter}")
              print("****************************")
              hintss
              return hintss-1,score-5
   else:
              print("you refused the hint.")
              return hintss+0,score+0





def main():
  topic=topics()
  random_choice = dificulty(topic)

  print("Choosing a word...")
  time.sleep(1)
  print("Get ready! 🎮")
  time.sleep(1)
  print("the word: ")
  hint(random_choice)
  
  is_runing=True
  wrong_guessing=0
  guessed_letters=[]
  hearts=6
  score=0
  hintss=2
  while is_runing:
    print()
    
    for _ in range(hearts):
      print("♥",end=" ")
    print()
    print(f"score: {score}")

    letter = input("guess a letter: ").lower()

    print()
    print("*********************")
    time.sleep(1.2)

    while letter in guessed_letters:
      print("you already gessed that letter!")
      letter = input("guess a letter: ").lower()
    
    while not letter.isalpha() or len(letter)!=1:
      print()
      print("*********************")
      print("invalid message")
      print("*********************")
      print()
      letter = input(" please guess a single letter: ").lower()
      print("*********************")

    

    if letter in random_choice:
      print("correct!!")
      guessed_letters.append(letter)
      word(guessed_letters,random_choice)
      score+=10
      print("+10!!")
    else:
      print("wrong!!")
      printing_hangman(wrong_guessing)
      wrong_guessing+=1
      hearts-=1
      if score>0:
        score-=5
        print("📛-5")
      if wrong_guessing>2 and wrong_guessing!=len(hangman):
           hint_help=input("do you want a hint? it will cost you -5 point !! (y/n)? ").upper()
           while not hint_help.isalpha() or len(hint_help)!=1:
             hint_help=input("do you want a hint? it will cost you -5 point !! please enter (y/n)? ").upper()
           hintss,score=hints(hint_help,wrong_guessing ,hintss,guessed_letters,random_choice,score)
     

      if wrong_guessing<len(hangman):
            print("the word:")
            word(guessed_letters,random_choice)
            print()
      if wrong_guessing==len(hangman):
        print("💀 GAME OVER 💀")
        time.sleep(1)
        print(f"you lose!! the right answer is {random_choice}")
        if score>0:
          score-=20
          print("📛-20")
          print(f"score:{score}")
        is_runing=False

    
    win=True
    for ch in random_choice:
      if ch not in guessed_letters:
       win=False
       break  
    if win:
     print(f"you win and you get +50 !! the right answer is {random_choice}")
     score+=50
     print(f"🏆 your score now is: {score}")
     is_runing=False

""" if is_runing==False:
      play_agin=input("do you want to play again (y/n)? ").upper()
      while play_agin not in ("Y","N") or len(play_agin)!=1:
        play_agin=input("do you want to play again? enter (y/n): ").upper()
      if play_agin=="N":
        is_runing=False
        print("thank you for playing!")
      elif play_agin=="Y":
          is_runing=True
          wrong_guessing=0
          guessed_letters=[]
          hearts=6
          hintss=2"""

       
         



      
if __name__ == "__main__":
   main()
   

