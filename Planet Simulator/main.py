from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title('Planet Simualtor')
root.config(bg='black')
root.geometry(f"{root.winfo_screenwidth()}x{root.winfo_screenheight()}+0+0")


#Configure the colomns
root.columnconfigure((0,2), weight=2)
root.columnconfigure(1,weight=4)
root.rowconfigure((0,1,2,3,4), weight=2)

#Images
logo_path = r"C:\Users\dimaa\Downloads\Alexandru Projects\Planet Simulator\Images\logo-removebg-preview.png"
logo_open = Image.open(logo_path)
tk_logo =ImageTk.PhotoImage(logo_open)
logo = Label(root, image=tk_logo)
logo.pack()



root.mainloop()