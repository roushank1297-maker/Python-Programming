"""
from pygame import mixer
from datetime import datetimefrom time import time
def musiconloop(file, stopper):
    mixer.init()
    mixer.music.load(file)
    mixer.music.play()
    while True:
        a = input
        if a == stopper:
            mixer.music.stop()
            break

def log_now(msg):
    with open("mylogs.txt", "a") as f:
        f.write(f"{msg} {datetime.now()}")

if __name__ == '__main__':
    musiconloop("water.mp3", "stop")
    init_water = time()
    initeyes = time()
    init_exercise = time()
    watersecs = 5
    exsecs = 10
    eyessecs = 20

    while True:
        if time() - init_water > watersecs:
            print("Water Drinking time. Enter 'drank' to stop the alarm.")
            musiconloop('water.mp3', 'drank')
            init_water = time()
            log_now("drank water at")
"""

