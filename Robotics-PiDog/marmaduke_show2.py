
from pidog import Pidog
from time import sleep
import subprocess
import random

# MARMADUKE SHOW 2
# More sounds, sitting, stretching, and a little head shaking

actions = {
    1: "stand",
    2: "sit",
    3: "lie",
    4: "lie_with_hands_out",
    11: "stretch",
    13: "shake_head",
    15: "wag_tail"
}

# One head shake per round
dance = [
    1, 11, 2, 1, 2,
    11, 1, 11,
    2, 1, 2,
    4, 11, 1,
    13,
    2, 1, 2,
    11, 1, 11,
    3, 2, 1, 15
]

# All seven sounds from your original list
sounds = [
    (20, "growl_1"),
    (16, "angry"),
    (22, "howling"),
    (23, "pant"),
    (26, "snoring"),
    (25, "single_bark_2"),
    (27, "woohoo")
]

dog = None
music = None

def move(number):
    name = actions[number]
    print("MOVE:", number, name, flush=True)
    dog.do_action(name, step_count=1, speed=45)
    dog.wait_all_done()
    sleep(0.25)

def sound(number, name):
    print("SOUND:", number, name, flush=True)
    dog.speak(name)
    sleep(0.5)

try:
    print("MARMADUKE SHOW 2!")
    dog = Pidog()
    sleep(2)

    music = subprocess.Popen([
        "ffplay",
        "-nodisp",
        "-autoexit",
        "-loglevel", "quiet",
        "/home/user08/marmaduke_music.mp3"
    ])

    # Three rounds of dancing
    for round_number in range(3):
        print("ROUND:", round_number + 1)

        for index, number in enumerate(dance):
            move(number)

            # More sounds between movements
            if index in [2, 5, 9, 13, 18, 22]:
                sound(*random.choice(sounds))

    # Grand finale
    print("GRAND FINALE!")
    sound(16, "angry")
    sound(22, "howling")

    print("SHOW 2 COMPLETE!")

except KeyboardInterrupt:
    print("Show stopped!")

except Exception as e:
    print("Error:", e)

finally:
    if music is not None and music.poll() is None:
        music.terminate()
        try:
            music.wait(timeout=3)
        except subprocess.TimeoutExpired:
            music.kill()
            music.wait()

    if dog is not None:
        dog.close()

    print("Music stopped!")
