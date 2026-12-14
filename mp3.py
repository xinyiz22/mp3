# <!-- In this project you will be leveraging two libraries in Python to create a
# music player. You will need to download 3 mp3 files and Album Art into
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
play("v.mp3")
# def pop_up():
#     import pygame
#     window = tk.Tk()
#     window.geometry("300x200")

#     tk.Label(window, text="Top", bg="lightblue").pack(fill="x")
#     tk.Label(window, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
#     tk.Label(window, text="Bottom", bg="lightpink").pack(fill="x")

#     window.mainloop()

#     button_row = tk.Frame(window)
#     button_row.pack(pady=10)
# pop_up()


# pygame.mixer.music.load() 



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










# label = tk.Label(
#     window,
#     text="Welcome!",
#     font=("Arial", 18, "bold"),
#     fg="white",          # text color
#     bg="#2b6cb0",        # background color
#     padx=20, pady=10,    # space inside the label
# )
# label.pack(pady=10)


# pygame.mixer.music.load()
# load(filename) 
# load(fileobj, namehint="")

# tk.Button(button_row, text="OK").pack(side="left", padx=5)
# tk.Button(button_row, text="Cancel").pack(side="left", padx=5)



# import tkinter as tk

# window = tk.Tk()
# window.title("Sign Up")

# tk.Label(window, text="Name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
# name_entry = tk.Entry(window)
# name_entry.grid(row=0, column=1, padx=5, pady=5)

# tk.Label(window, text="Email:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
# email_entry = tk.Entry(window)
# email_entry.grid(row=1, column=1, padx=5, pady=5)

# tk.Button(window, text="Submit").grid(row=2, column=0, columnspan=2, pady=10)

# window.mainloop()

