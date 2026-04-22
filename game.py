from tkinter import *
import random
window = Tk()
window.title("камень,ножницы,бумага")
window.geometry("500x500")
window.resizable(width= False, height= False)
userScores = 0
botScores = 0
images = [
PhotoImage(file="stone.png"),
PhotoImage(file="scissors.png"),
PhotoImage(file="paper.png"),
]
def button1(userImage):
    global images
    user.config(image=userImage)
    botImage = random.choice(images)
    bot.config(image=botImage)
    if userImage == botImage:
        LabelText.config(text="ничья",bg = "green")
    elif userImage == images[0] and botImage == images[1]:
        winUser()
    elif userImage == images[1] and botImage == images[2]:
        winUser()
    elif userImage == images[2] and botImage == images[0]:
        winUser()
    elif botImage == images[1] and userImage == images[2]:
        winBot()
    elif botImage == images[2] and userImage == images[0]:
        winBot()
    elif botImage == images[0] and userImage == images[1]:
        winBot()

def winUser():
    global userScores
    LabelText.config(text= "победил игрок", bg = "yellow" )
    userScores +=1 
    userScoresLabel.config(text= userScores)

def winBot():
    global botScores
    LabelText.config(text= "победил бот*_+_*", bg = "blue" )
    botScores +=1 
    botScoresLabel.config(text= botScores)

frame = Frame(window, bg="#4682B4")
frame.place(x=0,y=0, width=1000, height=1000)
LabelText = Label(frame, bg = "#FFE4B5", font=50, text="игра началась") 
LabelText.place(x=100, y=100, width=300, height=50)
user = Label(frame, bg="red")
user.place(x=100, y = 170, width=100, height=100)
bot = Label(frame, bg="red")
bot.place(x=300, y = 170, width=100, height=100)
b1 = Button(frame, bg = "red", fg="blue", image=images[0] ,font=10,command=lambda:button1(images[0]) )
b1.place(x=50, y=350, height=50)
b2 = Button(frame, bg = "red", fg="blue",image=images[1],font=10,command=lambda:button1(images[1]) )
b2.place(x=200, y=350, height=50)
b3 = Button(frame, bg = "red", fg="blue", image=images[2],font=10,command=lambda:button1(images[2]) )
b3.place(x=350, y=350, height=50)
userScoresLabel = Label(frame, bg= "#FFE4B5",  font= 50, text="0")
userScoresLabel.place(x=10, y=10, width=80, height=50)
botScoresLabel = Label(frame, bg= "#FFE4B5",  font= 50, text="0")
botScoresLabel.place(x=410, y=10, width=80, height=50)
window.mainloop()