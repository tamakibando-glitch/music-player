import os
import tkinter as tk
from tkinter import filedialog

import pygame

pygame.mixer.init()

songs = []
current = 0
paused = False


def add_songs():
    files = filedialog.askopenfilenames(
        title="Choose songs",
        filetypes=[("Music files", "*.mp3 *.wav *.ogg")],
    )
    for f in files:
        songs.append(f)
        playlist_box.insert(tk.END, os.path.basename(f))


def play_song(index):
    global current, paused
    current = index
    pygame.mixer.music.load(songs[current])
    pygame.mixer.music.play()
    paused = False

    playlist_box.selection_clear(0, tk.END)
    playlist_box.selection_set(current)
    status_label.config(text="Playing: " + os.path.basename(songs[current]))


def play():
    global paused
    if not songs:
        status_label.config(text="Add some songs first!")
        return
    if paused:
        pygame.mixer.music.unpause()
        paused = False
        status_label.config(text="Playing: " + os.path.basename(songs[current]))
        return
    selected = playlist_box.curselection()
    play_song(selected[0] if selected else current)


def pause():
    global paused
    if songs and pygame.mixer.music.get_busy():
        pygame.mixer.music.pause()
        paused = True
        status_label.config(text="Paused")


def stop():
    global paused
    pygame.mixer.music.stop()
    paused = False
    status_label.config(text="Stopped")


def next_song():
    if songs:
        play_song((current + 1) % len(songs))


def previous_song():
    if songs:
        play_song((current - 1) % len(songs))


window = tk.Tk()
window.title("My Music Player")
window.geometry("400x420")

status_label = tk.Label(window, text="Add some songs to start", font=("Arial", 12))
status_label.pack(pady=10)

playlist_box = tk.Listbox(window, width=50, height=12)
playlist_box.pack(padx=10, pady=5)

tk.Button(window, text="Add Songs", command=add_songs).pack(pady=5)

controls = tk.Frame(window)
controls.pack(pady=10)

tk.Button(controls, text="Previous", width=8, command=previous_song).grid(row=0, column=0, padx=3)
tk.Button(controls, text="Play", width=8, command=play).grid(row=0, column=1, padx=3)
tk.Button(controls, text="Pause", width=8, command=pause).grid(row=0, column=2, padx=3)
tk.Button(controls, text="Stop", width=8, command=stop).grid(row=0, column=3, padx=3)
tk.Button(controls, text="Next", width=8, command=next_song).grid(row=0, column=4, padx=3)

window.mainloop()
