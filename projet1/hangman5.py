import random
from tkinter import *
import customtkinter as ctk
import time
from PIL import Image
from words import fruits,animals,things

guessed_letters=[]
word_letters=[]
wrong_guessing=0
lifes_remaning=7

drifting_hangman={
        0:ctk.CTkImage( light_image=Image.open("projet1/hangman0.png"),
        size=(300,170)),
    
        1:ctk.CTkImage( light_image=Image.open("projet1/hangman1.png"),
        size=(300,170)),

        2:ctk.CTkImage(
        light_image=Image.open("projet1/hangman2.png"),
        size=(300,170)),

        3:ctk.CTkImage(
        light_image=Image.open("projet1/hangman3.png"),
        size=(300,170)),

        4:ctk.CTkImage(
        light_image=Image.open("projet1/hangman4.png"),
        size=(300,170)),

        5:ctk.CTkImage(
        light_image=Image.open("projet1/hangman5.png"),
        size=(300,170)),

        6:ctk.CTkImage(
        light_image=Image.open("projet1/hangman6.png"),
        size=(300,170)),
        7:ctk.CTkImage(
        light_image=Image.open("projet1/hangman7.png"),
        size=(300,170)),
        8:ctk.CTkImage(
        light_image=Image.open("projet1/hangman8.png"),
        size=(300,170))
        }



def open_pagedificilty(shossed_topic):
  global topic
  topic = shossed_topic
  

  page1.pack_forget()
  page2.pack(fill=BOTH,expand=TRUE)


def open_gamepage(shossed_difficulty):
    global difficulty
    global random_choice
    global guessed_letters
    global word_letters

    difficulty = shossed_difficulty
    random_choice=chose_randomchoice(difficulty,topic)


    for _ in range(len(random_choice)):
                    letter=ctk.CTkLabel(
                            shoosing_word,
                            text='_',
                            font=('Bagel Fat One',10,'bold'),
                            text_color= "#5B2B4A",
                            fg_color="#FFE4E9",
                            height=40,
                            width=30,
                            pady=1,
                            corner_radius=10,
                            border_width=2,
                            border_color="#E8B0C0"
                    )
                    letter.pack(padx=5,pady=5, side=LEFT)
    
                    word_letters.append(letter)
        

    page2.pack_forget()

    game.pack(fill=BOTH,expand=TRUE)

def chose_randomchoice(difficulty,topic):
   global random_choice
   match difficulty:
       case "easy":
         easy = [words for words in topic if len(words) < 4]
         return random.choice(easy)
       case "medium":
         medium= [ words for words in topic if len(words)<6 and len(words)>=4]
         return random.choice(medium)
       case "hard":
         hard= [words for words in topic if len(words)>=6]
         return random.choice(hard)


def word(letter,button):
      global word_letters
      global random_choice
      global guessed_letters
      global wrong_guessing
      global lifes_remaning


      if letter in random_choice:
          guessed_letters.append(letter)
          
          
          for i,ch in enumerate(random_choice):
              if ch in guessed_letters:
                  word_letters[i].configure(text=ch)
          button.configure(state=DISABLED,fg_color='#E8B0C0')

          if check_winning():
            chow_winning()
      else:
         button.configure(state=DISABLED, fg_color='#FFE4E9')   
         arthangman.configure(
             image=printing_hangman(wrong_guessing))
         wrong_guessing=wrong_guessing+1
         lifes_remaning-=1
         lifes.configure(text=f'lifes remaning: {lifes_remaning}/7')
         
         if wrong_guessing==7:
                   chow_loosing()
         
      
               
        
     

def printing_hangman(wrong_guessing):
  return drifting_hangman[wrong_guessing]
   
def chow_winning():

        global letter
        global random_choice
        global printing_hangman
        game.pack_forget()
        window_win=ctk.CTkFrame(window, fg_color='#FFE4E9')
        window_win.pack(fill=BOTH,expand=TRUE)

        message=ctk.CTkLabel(window_win,
                        text='YOU WIN!',
                        font=('Bagel Fat One',40),
                        text_color='#FF7E9B',
                        fg_color='#FFE4E9')
        message.pack(pady=20)

        message=ctk.CTkLabel(window_win,
                        text=' ★ YOU GEUSSED THE WORD ★',
                        font=('Bagel Fat One',20),
                        text_color='#5B2B4A',
                        fg_color='#FFE4E9')
        message.pack()

        arthangman=ctk.CTkLabel(window_win,
                       fg_color="#FFE4E9",
                       text="",
                       image=printing_hangman(7))
        arthangman.pack(pady=5)

        letters=ctk.CTkFrame(window_win,fg_color='#FFE4E9')
        letters.pack(pady=10)
        
        for letter in random_choice:
                        letter_list=ctk.CTkLabel(
                                letters,
                                text= letter,
                                font=('Bagel Fat One',19,'bold'),
                                text_color= "#5B2B4A",
                                fg_color="#FFE4E9",
                                height=40,
                                width=30,
                                pady=1,
                                corner_radius=10,
                                border_width=2,
                                border_color="#E8B0C0"
                        )
                        letter_list.pack(padx=5,pady=5,side=LEFT)

'''  button_agin=ctk.CTkButton(window_win,
                        text='PLAY AGIN',
                        font=('Bagel Fat One',25),
                        text_color='#5B2B4A',
                        fg_color='#FF7E9B',
                        hover_color="#FF6387",
                        corner_radius=25,
                        width=150,
                        height=60,
                        command=playing_agin
                        )
        button_agin.pack(pady=10)'''

def chow_loosing():
    
    global letter
    global random_choice
    global printing_hangman
    game.pack_forget()
    window_loose=ctk.CTkFrame(window, fg_color='#FFE4E9')
    window_loose.pack(fill=BOTH,expand=TRUE)
    
    message=ctk.CTkLabel(window_loose,
                    text='GAME OVER',
                    font=('Bagel Fat One',40),
                    text_color='#5B2B4A',
                    fg_color='#FFE4E9')
    message.pack(pady=20)
    
    message=ctk.CTkLabel(window_loose,
                    text=' ★ OH NO!! YOU LOSSED ★',
                    font=('Bagel Fat One',25),
                    text_color='#FF7E9B',
                    fg_color='#FFE4E9')
    message.pack()
   
    arthangman=ctk.CTkLabel(window_loose,
                   fg_color="#FFE4E9",
                   text="",
                   image=printing_hangman(8))
    arthangman.pack(pady=5)
   
    letters=ctk.CTkFrame(window_loose,fg_color='#FFE4E9')
    letters.pack(pady=10)
    for letter in random_choice:
                    letter_list=ctk.CTkLabel(
                            letters,
                            text= letter,
                            font=('Bagel Fat One',19,'bold'),
                            text_color= "#5B2B4A",
                            fg_color="#FFE4E9",
                            height=40,
                            width=30,
                            pady=1,
                            corner_radius=10,
                            border_width=2,
                            border_color="#E8B0C0"
                    )
                    letter_list.pack(padx=5,pady=5,side=LEFT)
    
'''    button_agin=ctk.CTkButton(window_loose,
                    text='TRY AGIN',
                    font=('Bagel Fat One',15),
                    text_color='#5B2B4A',
                    fg_color='#FF7E9B',
                    hover_color="#FF6387",
                    corner_radius=25,
                    width=150,
                    height=60,
                    command=playing_agin
                    )
    button_agin.pack(pady=10)'''
    
    
   
def check_winning():
  
   for ch in random_choice:
          if ch not in guessed_letters:
            return False
          
   return True           


'''def playing_agin():
     window_win.pack_forget()
     window_loose.pack_forget()
     page1.pack(fill=BOTH,expand=TRUE)'''
   
     
     
               
   
       


   
   








window=ctk.CTk()
window.geometry("500x570")
window.config(background='#FFE4E9')
window.title('hangman_game')

page1=ctk.CTkFrame(window,
            fg_color='#FFE4E9'
            )
page1.pack()


title=ctk.CTkLabel(page1,
            text='HANGMAN GAME!!',
            font=('Bagel Fat One',36),
            text_color='#5B2B4A',
            fg_color='#FFE4E9'
            )
title.pack(pady=50)

substule=ctk.CTkLabel(page1,
                      text="★ CHOOSE YOUR CATEGORY ★",
                      fg_color="#FFE4E9",
                      font=('Bagel Fat One',14),
                      text_color="#5B2B4A"
                      )
substule.pack()


things_topic=ctk.CTkFrame(page1,
                   fg_color='#FFE4E9',
                   width=300,
                   height=280
                   )
things_topic.pack(pady=10)
things_topic.pack_propagate(False)


button1=ctk.CTkButton(things_topic,
        text='FRUITS',
        font=('Bagel Fat One',15),
        text_color='#5B2B4A',
        fg_color='#FF7E9B',
        hover_color="#FF6387",
        corner_radius=25,
        width=220,
        height=60,
        command=lambda :open_pagedificilty(fruits)
        ) 
button1.pack(pady=5)


button2=ctk.CTkButton(things_topic,
        text='ANIMALS',
        font=('Bagel Fat One',15),
        text_color='#5B2B4A',
        fg_color='#FF7E9B',
        corner_radius=25,
        hover_color="#FF6387",
        width=220,
        height=60,
        command=lambda :open_pagedificilty(animals)
        )
button2.pack(pady=5)

button3=ctk.CTkButton(things_topic,
        text='THINGS',
        font=('Bagel Fat One',15),
        text_color='#5B2B4A',
        fg_color='#FF7E9B',
        corner_radius=25,
        hover_color="#FF6387",
        width=220,
        height=60,
        command=lambda :open_pagedificilty(things)
        )
button3.pack(pady=5)



page2=ctk.CTkFrame(window, fg_color='#FFE4E9')

title=ctk.CTkLabel(page2,
            text='HANGMAN GAME!!',
            font=('Bagel Fat One',36),
            text_color='#5B2B4A',
            fg_color='#FFE4E9'
            )
title.pack(pady=50)

substule=ctk.CTkLabel(page2,
                      text="★ CHOOSE YOUR DIFICULTY ★",
                      fg_color="#FFE4E9",
                      font=('Bagel Fat One',14),
                      text_color="#5B2B4A"
                      )
substule.pack()


difficulty_topic=ctk.CTkFrame(page2,
                   fg_color='#FFE4E9',
                   width=300,
                   height=280
                   )
difficulty_topic.pack(pady=10)
difficulty_topic.pack_propagate(False)


button1=ctk.CTkButton(difficulty_topic,
        text='EASY',
        font=('Bagel Fat One',15),
        text_color='#5B2B4A',
        fg_color='#FF7E9B',
        hover_color="#FF6387",
        corner_radius=25,
        width=220,
        height=60,
        command=lambda :open_gamepage("easy")
        )
button1.pack(pady=5)


button2=ctk.CTkButton(difficulty_topic,
        text='MEDIUM',
        font=('Bagel Fat One',15),
        text_color='#5B2B4A',
        fg_color='#FF7E9B',
        corner_radius=25,
        hover_color="#FF6387",
        width=220,
        height=60,
        command=lambda :open_gamepage("medium")
        )
button2.pack(pady=5)

button3=ctk.CTkButton(difficulty_topic,
        text='HARD',
        font=('Bagel Fat One',15),
        text_color='#5B2B4A',
        fg_color='#FF7E9B',
        corner_radius=25,
        hover_color="#FF6387",
        width=220,
        height=60,
        command=lambda :open_gamepage("hard")
        )
button3.pack(pady=5)



game=ctk.CTkFrame(window, fg_color='#FFE4E9')

title=ctk.CTkLabel(game,
            text='HANGMAN',
            font=('Bagel Fat One',36),
            text_color='#5B2B4A',
            fg_color='#FFE4E9'
            )
title.pack(pady=2) 

substule=ctk.CTkLabel(game,
                      text="★ GEUSS THE SELECTED WORD ★",
                      fg_color="#FFE4E9",
                      font=('Bagel Fat One',12),
                      text_color="#5B2B4A"
                      )

substule.pack(pady=2)

hangman=ctk.CTkFrame(game,fg_color='#FFE4E9')
hangman.pack(pady=5)




arthangman=ctk.CTkLabel(hangman,
                       fg_color="#FFE4E9",
                       text="",
                       image=printing_hangman(wrong_guessing))
arthangman.pack()



shoosing_word=ctk.CTkFrame(game,fg_color='#FFE4E9')
shoosing_word.pack()






lifes=ctk.CTkLabel(game,
                   font=('Bagel Fat One',15),
                   text=f"lifes remaning: {lifes_remaning}/7",
                   text_color="#5B2B4A")
lifes.pack()


alphabite=ctk.CTkFrame(game,fg_color='#FFE4E9')
alphabite.pack(pady=5,padx=5)

letters = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"

for i , letter in enumerate(letters):
  button=ctk.CTkButton(alphabite,
         text=letter,
         font=('Bagel Fat One',20),
         text_color= "#5B2B4A",
         fg_color="#FF7E9B",
         hover_color="#F0638B",
         height=50,
         width=40,
         corner_radius=10,
         border_width=2,
         border_color="#E8B0C0"
         )
  button.configure(command= lambda letter=letter ,button=button: word(letter,button))
  button.grid(row=i//9,column=i%9)

window_win=ctk.CTkFrame(window, fg_color='#FFE4E9')
window_loose=ctk.CTkFrame(window, fg_color='#FFE4E9')



window.mainloop()
