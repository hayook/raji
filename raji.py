#!/bin/python3

from random import randint
import os
import requests
from mpv import MPV
from data import quran_chapters

start_surah, end_surah = 1, 114
total_verses = sum(quran_chapters)

# Parsing args
try:
    if len(os.sys.argv) > 1:
        start_surah = int(os.sys.argv[1])
        if start_surah < 1 or start_surah > 114: raise Exception

    if len(os.sys.argv) > 2:
        end_surah = int(os.sys.argv[2])
        if end_surah < 1 or end_surah > 114 or end_surah < start_surah: raise Exception
except:
    print("Invalid arguments")


AUDIO_DIR = "audio"
player = MPV()
last_played_verse = -1

def get_random_aya_id_in_range(start_surah, end_surah):
    start_aya = sum(quran_chapters[:start_surah - 1]) + 1
    end_aya = sum(quran_chapters[:end_surah])
    return randint(start_aya, end_aya)

def play_aya(aya_id):
    global last_played_verse
    last_played_verse = aya_id
    file_name = f"{aya_id}.mp3"
    file_path = os.path.join(AUDIO_DIR, file_name)

    # Download file if not exists
    if not os.path.exists(file_path):
        print(f"Downloading {file_name}...")
        audio_url = f"https://cdn.islamic.network/quran/audio/64/ar.alafasy/{file_name}"
        r = requests.get(audio_url)
        with open(file_path, "wb") as f:
            f.write(r.content)
    else:
        print("cache hit")

    print(f"playing {file_name}...")
    player.play(file_path)

def print_help():
    print("Commands:")
    print("p: plays a random verse")
    print("r: repeat the last played verse")
    print("n: plays the next verse")
    print("i: prints info")
    print("?: prints help")
    print("c: clear console")
    print("q: quit")

def get_aya_range(start_surah, end_surah):
    start_aya = sum(quran_chapters[:start_surah - 1]) + 1
    end_aya = sum(quran_chapters[:end_surah])
    return start_aya, end_aya

def print_info():
    start_aya, end_aya = get_aya_range(start_surah, end_surah)
    print(f"Chapter range: {start_surah} - {end_surah}")
    print(f"Verse range: {start_aya} - {end_aya}")
    if last_played_verse != -1:
        print(f"Last played verse: {last_played_verse}")
    else:
        print("No verse has been played yet.")

def main():
    global last_played_verse
    while True:
        try:
            command = input("raji> ").strip().lower()
            if command == 'p':
                aya_id = get_random_aya_id_in_range(start_surah, end_surah)
                play_aya(aya_id)
            elif command == 'r':
                if last_played_verse != -1:
                    play_aya(last_played_verse)
                else:
                    print("No verse has been played yet.")
            elif command == 'n':
                if last_played_verse != -1:
                    if last_played_verse + 1 <= total_verses:
                        play_aya(last_played_verse + 1)
                    else:
                        print("You have reached the end of the Quran.")
                else:
                    print("No verse has been played yet. Playing a random one.")
                    aya_id = get_random_aya_id_in_range(start_surah, end_surah)
                    play_aya(aya_id)
            elif command == 'i':
                print_info()
            elif command == '?':
                print_help()
            elif command == 'c':
                os.system('clear')
            elif command == 'q':
                break
            else:
                if command:
                    print("Invalid command. Press '?' for help.")
        except (KeyboardInterrupt, EOFError):
            break

if __name__ == "__main__":
    main()
