import tkinter as tk
from tkinter import Listbox

from player import MusicPlayer


class MusicPlayerGUI:

    def __init__(self, root, folder):

        self.player = MusicPlayer(folder)

        self.root = root

        self.root.title("Python Music Player")

        self.root.geometry("500x400")

        self.root.config(bg="#121212")

        # TITLE

        title = tk.Label(
            root,
            text="Music Player",
            font=("Arial", 20, "bold"),
            bg="#121212",
            fg="white"
        )

        title.pack(pady=10)

        # SONG LIST

        self.song_listbox = Listbox(
            root,
            width=50,
            height=12,
            bg="#1e1e1e",
            fg="white",
            selectbackground="#00aaff",
            font=("Arial", 12)
        )

        self.song_listbox.pack(pady=10)

        self.load_songs()

        # BUTTON FRAME

        button_frame = tk.Frame(
            root,
            bg="#121212"
        )

        button_frame.pack(pady=20)

        # BUTTONS

        play_btn = tk.Button(
            button_frame,
            text="Play",
            command=self.play_song,
            width=10
        )

        pause_btn = tk.Button(
            button_frame,
            text="Pause",
            command=self.player.pause_song,
            width=10
        )

        resume_btn = tk.Button(
            button_frame,
            text="Resume",
            command=self.player.unpause_song,
            width=10
        )

        next_btn = tk.Button(
            button_frame,
            text="Next",
            command=self.next_song,
            width=10
        )

        prev_btn = tk.Button(
            button_frame,
            text="Previous",
            command=self.previous_song,
            width=10
        )

        # PLACE BUTTONS

        play_btn.grid(row=0, column=0, padx=5)
        pause_btn.grid(row=0, column=1, padx=5)
        resume_btn.grid(row=0, column=2, padx=5)
        prev_btn.grid(row=1, column=0, pady=10)
        next_btn.grid(row=1, column=1)

    def load_songs(self):

        for song in self.player.songs:
            self.song_listbox.insert(tk.END, song)

    def play_song(self):

        selected_song = self.song_listbox.curselection()

        if selected_song:

            self.player.current_song = selected_song[0]

            self.player.play_song()

    def next_song(self):

        self.player.next_song()

        self.song_listbox.selection_clear(0, tk.END)

        self.song_listbox.selection_set(
            self.player.current_song
        )

    def previous_song(self):

        self.player.previous_song()

        self.song_listbox.selection_clear(0, tk.END)

        self.song_listbox.selection_set(
            self.player.current_song
        )