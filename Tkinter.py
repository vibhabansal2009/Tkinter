# PART 1 - Import Libraries and Set Up The Main Window
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
window = Tk()
window.title('ModelUN')
window.geometry('400x420')

# PART 2 - Add A Title Label and Display An Image 
title = Label(window, text='ModelUN', fg='white', bg='green', width=40)
title.pack(pady=10)
img_file = Image.open('MUN.jpg')
img_file = img_file.resize((300,180))
photo = ImageTk.PhotoImage(img_file)
pic = Label(window, image=photo)
pic.pack(pady=5)

# PART 3 - Create a Function To Show A message Box
def show_message():
    messagebox.showinfo('Great!', 'You Are Officially A Delegate!')
msg_btn = Button(window, text='Click To React', bg='blue', fg='white', command=show_message)
msg_btn.pack(pady=5)

# PART 4 - Create A Function To Open A New Window With Photo Details
def show_details():
    top = Toplevel()
    top.title('Delegate Details')
    top.geometry('200x120')
    info = Label(top, text='Registered on: 1 June 2026')
    info.pack(pady=10)
    place = Label(top, text='Location: Bishop Cotton Girls School')
    place.pack()
    top.mainloop()
details_btn = Button(window, text='See Details', bg='yellow', fg='white', command=show_details)
details_btn.pack(pady=5)

# PART 5 - Run The Main Window Loop
window.mainloop()