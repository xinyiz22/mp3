# <!--leveraging two libraries in Python download 3 mp3 files and Album Art into
# your python project.
# Then you will do the following
# -Create a playlist data structure to hold the song location, information and
# album art link.
# -Allow the user to select a song from the playlist and play the song
# -Skip to another song
# -Show album art when a song loads
# EXTENSION
# Make new file copy code over
# Add tkinter GUI -->

import os
import pygame 
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from pygame import mixer
mixer.init()

def play(filename):
    mixer.music.load(filename)
    mixer.music.play()
    while mixer.music.get_busy() == True:
        continue
play("rotten_miracle.mp3")
#Ctrl-c to cancel

def stop():
    mixer.music.stop()

def pop_up():
    window = tk.Tk()
    window.geometry("300x200")

    tk.Label(window, text="Top", bg="lightblue").pack(fill="x")
    tk.Label(window, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
    tk.Label(window, text="Bottom", bg="lightpink").pack(fill="x")

    window.mainloop()

    button_row = tk.Frame(window)
    button_row.pack(pady=10)
pop_up()


# def beautification():              #make a function to beautify the pop up
# beautification()

# def music_pieces():                #show the music pieces in the pop up
# music_pieces()

# def art():                         #connect each art piece with the music pieces in the pop up
# art()