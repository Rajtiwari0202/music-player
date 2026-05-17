import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"

from player import MusicPlayer


def main():

    folder = "music"

    player = MusicPlayer(folder)

    while True:

        print("\n==== MUSIC PLAYER ====")
        print("1. Show Songs")
        print("2. Play")
        print("3. Pause")
        print("4. Resume")
        print("5. Stop")
        print("6. Next")
        print("7. Previous")
        print("8. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            player.show_songs()

        elif choice == "2":

            player.show_songs()

            num = int(input("\nEnter song number: "))

            player.current_song = num - 1

            player.play_song()

        elif choice == "3":
            player.pause_song()

        elif choice == "4":
            player.unpause_song()

        elif choice == "5":
            player.stop_song()

        elif choice == "6":
            player.next_song()

        elif choice == "7":
            player.previous_song()

        elif choice == "8":
            player.stop_song()
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()