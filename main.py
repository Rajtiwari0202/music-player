import tkinter as tk

from gui import MusicPlayerGUI


def main():

    root = tk.Tk()

    app = MusicPlayerGUI(
        root,
        "music"
    )

    root.mainloop()


if __name__ == "__main__":
    main()