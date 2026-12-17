# <!--leveraging two libraries in Python download 3 mp3 files and Album Art into
# your python project.
# Then you will do the following
# -Create a playlist data structure to hold the song location, information and
# album art link.
# -Create a virtual environment and install the pillow and pygame libraries.
# -Allow the user to select a song from the playlist and play the song
# -Skip to another song
# -Show album art when a song loads
# EXTENSION
# Make new file copy code over
# Add tkinter GUI -->


import pygame 
from pygame import mixer
mixer.init()
import tkinter as tk
def play(filename):
    mixer.music.load(filename)
    mixer.music.play()
    while mixer.music.get_busy() == True:
        continue
play("rotten_miracle.mp3")
#Ctrl-c to cancel


# def pop_up():
#     window = tk.Tk()
#     window.geometry("300x200")

#     tk.Label(window, text="Top", bg="lightblue").pack(fill="x")
#     tk.Label(window, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
#     tk.Label(window, text="Bottom", bg="lightpink").pack(fill="x")

#     window.mainloop()

#     button_row = tk.Frame(window)
#     button_row.pack(pady=10)
# pop_up()




# Install with	Import with
# pip install pillow	from PIL import Image
# pip install pygame-ce	import pygame


# def beautification():
# beautification()

# def music_pieces():
# music_pieces()

# def art():
# art()

#def usage():
#usage()