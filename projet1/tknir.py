from tkinter import *
from tkinter import messagebox



def Click():
  message=entry.get()
  print("your message is " +message)
  entry.config(state=DISABLED)    # ida ktbt 7aga w b3tha y7bss


def clicker():
  messagebox.showwarning(title='warning',message='youyouyouyouyoyu')
  messagebox.askyesno(title='asking',message="do you want to live?") 

window = Tk()

window.title("warda yayy :3")
window.config(background="#ff0037")
icon = PhotoImage(file='projet1/Cheng Xiaoshi.png')
window.iconphoto(True,icon)


photo=PhotoImage(file='projet1/cheng xiaoshi2.png')
photo=photo.subsample(3,3)  #ys5r l photo
photo2=PhotoImage(file='projet1/958140889510588633.png')
photo2=photo2.subsample(10,10)  #ys5r l photo


button=Button(window,
               text ='submit your messsage!!',
               command= clicker,
               font=("comic sans",5),
               relief=RAISED, #ism l 7dod
               bd=10, #7dod
               padx=5, #msafat 7dod
               pady=5,
               fg='#ffffff',
               bg="#022352",
               activeforeground='#ffffff',  #bash mayflashich n7b nbdl lon 3adi :)
               activebackground="#022352",
               state=ACTIVE,  # m3naha rah ymchi,, DISABLED l3akss
               image=photo2,
               compound='bottom')
   
button.pack(side=LEFT)


entry=Entry(window,
            font=('Arial',20),
            show="*")

entry.insert(0,"type here")
entry.pack(side=RIGHT)


label=Label(window,
            text="im new here!!",
            font=('Bagel Fat One',40,'bold'),
            fg='#ffffff',
            bg='#ff0037',
            image=photo,
            compound="bottom")
label.pack(side=LEFT)


frame=Frame(window,bg='pink',bd=5,relief=SUNKEN)
frame.pack(side=TOP)


Button(frame,text="W",font=("Arial",45),fg='black').pack(side=TOP)
Button(frame,text="A",font=("Arial",45),fg='black').pack(side=LEFT)
Button(frame,text='S',font=("Arial",45),fg='black').pack(side=LEFT)
Button(frame,text='D',font=("Arial",45),fg='black').pack(side=LEFT)








window.mainloop()