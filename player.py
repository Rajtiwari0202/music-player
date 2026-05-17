import pygame
import os


class MusicPlayer:

    def __init__(self, folder):

        try:
            pygame.mixer.init()
            self.audio_available = True

        except pygame.error:
            print("Audio device not available.")
            self.audio_available = False

        self.folder = folder
        self.songs = os.listdir(folder)

        self.current_song = 0

    def show_songs(self):

        print("\nSongs:\n")

        for index, song in enumerate(self.songs):
            print(f"{index + 1}. {song}")

    def play_song(self):

        if not self.audio_available:
            print("Cannot play audio in Codespaces.")
            return

        song_path = os.path.join(
            self.folder,
            self.songs[self.current_song]
        )

        pygame.mixer.music.load(song_path)
        pygame.mixer.music.play()

        print(f"\nPlaying: {self.songs[self.current_song]}")
    def set_volume(self, volume):
        if self.audio_available:
            pygame.mixer.music.set_volume(
            volume
            )
    def stop_song(self):

        if self.audio_available:
            pygame.mixer.music.stop()

    def pause_song(self):

        if self.audio_available:
            pygame.mixer.music.pause()

    def unpause_song(self):

        if self.audio_available:
            pygame.mixer.music.unpause()

    def next_song(self):

        self.current_song = (
            self.current_song + 1
        ) % len(self.songs)

        self.play_song()

    def previous_song(self):

        self.current_song = (
            self.current_song - 1
        ) % len(self.songs)

        self.play_song()