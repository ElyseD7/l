import pygame
import PIL
import time
import tkinter as ttk
pygame.init()

from PIL import Image, ImageTk

import tkinter as tk



def play(x, y):
    pygame.mixer.music.load(x)
    pygame.mixer.music.play()
    img = Image.open(y)
    img = img.resize((250, 250))
    tk_img = ImageTk.PhotoImage(img)
    image_label.config(image=tk_img)
    image_label.image = tk_img

window = tk.Tk()
window.title("MP3 Player")
window.geometry("400x400")

tk.Label(window, text="MP3 Player", bg="lightblue", font=("Arial", 16)).pack(fill="x")

image_label = tk.Label(window)
image_label.pack(pady=10)

root = Tk()

frm = ttk.Frame(root, padding = 10)
frm.grid()
ttk.Label(frm, text = "Jackson")grid.(column = 0 row = 0)

def plays():
    print('test')
ttk.Button(frm, text = 'Michael Jackson').grid(column = 0 row = 0)

songs = ["bad.mp3", "offthewall.mp3", "rockmyworld.mp3"]
for i in range(len(songs)):
    print(f'{songs[i]} {i+1}')
    label = tk.Label(window, )

x = int(input('Select a song '))
if x == 1:
    img = Image.open("bad.jpg")
    img.show()
    play("bad.mp3")
elif x == 2:
    img = Image.open("offthewall.jpg")
    play("offthewall.mp3")
    img.show()
elif x == 3:
    img = Image.open("j.jpeg")
    play("rockmyworld.mp3")
    img.show()


window.mainloop()
#pygame.mixer.music.unload()
#Tkinter