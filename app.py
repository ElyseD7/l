import pygame
import PIL
import time
from tkinter import ttk
pygame.init()

from PIL import Image, ImageTk

import tkinter as tk

songs = ['bad.mp3', 'offthewall.mp3', 'rockmyworld.mp3']
images = ['bad.jpg', 'offthewall.jpg', 'j.jpeg']

def play(x, y):
    pygame.mixer.music.load(x)
    pygame.mixer.music.play()
    img = Image.open(y)
    img = img.resize((250, 250))
    tk_img = ImageTk.PhotoImage(img)
    image_label.config(image=tk_img)
    image_label.image = tk_img

current_index = 0

def next_song():
    global current_index
    current_index = (current_index + 1) % len(songs) # wrap around
    song = songs[current_index]
    img = images[current_index]
    play(song, img)

def previous_song():
    global current_index
    current_index = (current_index - 1) % len(songs) # wrap around
    song = songs[current_index ]
    img = images[current_index ]
    play(song, img)


def pause():
    pygame.mixer.music.pause()
def unpause():
    pygame.mixer.music.unpause()

window = tk.Tk()
window.title("MP3 Player")
window.geometry("500x700")

tk.Label(window, text="MP3 Player", bg="lightblue", font=("Arial", 16)).pack(fill="x")

image_label = tk.Label(window)
image_label.pack(pady=10)



frm = ttk.Frame(window, padding = 10)
frm.pack()
ttk.Label(frm, text = "Jackson").grid(column = 0, row = 0, pady = 5)

ttk.Button(frm, text = "Bad",
           command = lambda: play("bad.mp3", "bad.jpg")).grid(column=0, row=1, pady = 2)
ttk.Button(frm, text = 'Off the Wall',
           command = lambda : play("offthewall.mp3", "offthewall.jpg")).grid(column=0, row=2, pady = 2)
ttk.Button(frm, text = 'Rock my World',
           command = lambda : play("rockmyworld.mp3", "j.jpeg")).grid(column=0, row=3, pady =2)

ttk.Button(frm, text="Next Song", 
           command=next_song).grid(column=0, row=4, pady=5)
ttk.Button(frm, text="Previous song", 
           command = previous_song).grid(column=0, row=5, pady=5)
ttk.Button(frm, text="⏸", 
           command = pause).grid(column=0, row=6, pady=5)
ttk.Button(frm, text="⏯", 
           command = unpause).grid(column=0, row=7, pady=5)





# songs = ["bad.mp3", "offthewall.mp3", "rockmyworld.mp3"]
# for i in range(len(songs)):
#     print(f'{songs[i]} {i+1}')
#     label = tk.Label(window, )

# x = int(input('Select a song '))
# if x == 1:
#     img = Image.open("bad.jpg")
#     img.show()
#     play("bad.mp3")
# elif x == 2:
#     img = Image.open("offthewall.jpg")
#     play("offthewall.mp3")
#     img.show()
# elif x == 3:
#     img = Image.open("j.jpeg")
#     play("rockmyworld.mp3")
#     img.show()


window.mainloop()
#pygame.mixer.music.unload()
#Tkinter