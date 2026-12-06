from tkinter import *
from datetime import date

window = Tk()
window.title("getting started with widgets")
window.geometry("400x300")

level1 = Label(text = "hey there, ", fg = "white", bg = "#072f5f", height = 1, width = 300 )
label2 = Label(text = "full name", bg = "#3895d3")
nameentry = Entry()
textbox = Text(height = 3)

def display():
    name = nameentry.get()
    global message
    message = "hello " + name + " welcome to the world of python"
    greet = "today's date is " + str(date.today())
    textbox.insert(END, message + "\n" + greet)
    
button1 = Button(text = "click me", command = display, height = 1, bg = "#1261a0", fg = "white")

level1.pack()
label2.pack()
nameentry.pack()
textbox.pack()
button1.pack()

window.mainloop()
