import os
import tkinter as tk
from tkinter import filedialog

import pygame

pygame.mixer.init()

songs = []
current = 0
paused = False

BG = "gray12"
PANEL = "gray22"
TEXT = "gray90"
BLUE = "light sky blue"
GREEN = "pale green"
YELLOW = "light goldenrod"
RED = "light coral"
DARK = "black"


def add_songs():
    files = filedialog.askopenfilenames(
        title="Choose songs",
        filetypes=[("Music files", "*.mp3 *.wav *.ogg")],
    )
    for f in files:
        songs.append(f)
        playlist_box.insert(tk.END, "  " + os.path.basename(f))


def remove_song():
    global current
    selected = playlist_box.curselection()
    if not selected:
        status_label.config(text="Click a song to remove first")
        return
    index = selected[0]
    if index == current:
        stop()
    elif index < current:
        current -= 1
    songs.pop(index)
    playlist_box.delete(index)
    if current >= len(songs):
        current = 0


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


def make_button(parent, text, color, command, width=9):
    return tk.Button(
        parent,
        text=text,
        command=command,
        width=width,
        bg=color,
        fg=DARK,
        activebackground=TEXT,
        font=("Arial", 10, "bold"),
        relief="flat",
        cursor="hand2",
        pady=6,
    )


window = tk.Tk()
window.title("My Music Player")
window.geometry("460x540")
window.configure(bg=BG)
window.resizable(False, False)

title_label = tk.Label(window, text="My Music Player", font=("Arial", 20, "bold"), bg=BG, fg=BLUE)
title_label.pack(pady=(18, 4))

status_label = tk.Label(
    window,
    text="Add some songs to start",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT,
    wraplength=400,
)
status_label.pack(pady=(0, 10))

playlist_box = tk.Listbox(
    window,
    width=48,
    height=12,
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 11),
    selectbackground=BLUE,
    selectforeground=DARK,
    borderwidth=0,
    highlightthickness=0,
    activestyle="none",
)
playlist_box.pack(padx=20, pady=5)

list_buttons = tk.Frame(window, bg=BG)
list_buttons.pack(pady=10)

make_button(list_buttons, "+ Add Songs", BLUE, add_songs, 14).grid(row=0, column=0, padx=6)
make_button(list_buttons, "- Remove Song", PANEL, remove_song, 14).grid(row=0, column=1, padx=6)

controls = tk.Frame(window, bg=BG)
controls.pack(pady=15)

make_button(controls, "<< Prev", BLUE, previous_song, 7).grid(row=0, column=0, padx=4)
make_button(controls, "Play", GREEN, play, 7).grid(row=0, column=1, padx=4)
make_button(controls, "Pause", YELLOW, pause, 7).grid(row=0, column=2, padx=4)
make_button(controls, "Stop", RED, stop, 7).grid(row=0, column=3, padx=4)
make_button(controls, "Next >>", BLUE, next_song, 7).grid(row=0, column=4, padx=4)

window.mainloop()
