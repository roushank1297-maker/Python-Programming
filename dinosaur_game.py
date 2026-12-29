import pyautogui   # pip install pyautogi
from PIL import Image, ImageGrab  # Pip install pillow
# from numpy import asarray
import time

def hit(key):
    pyautogui.keyDown(key)
    return 

def iscollide(data):
    # Draw the rectangle for birds
    for i in range(300, 415):
        for j in range(600, 667):
            if data[i, j] < 100:
                hit("down")
                return True
    return False


    for i in range(300, 415):
            for j in range(600, 667):
                if data[i, j] < 100:
                    hit("up")
                    return True
    return False
    
def takeScreenshot():
    image = ImageGrab.grab().convert('L')
    image.show()
    return image

if __name__ == '__main__':
    print("Hey.. Dinosaur game about to start in 3 seconds")
    time.sleep(3)
    hit('up')

    while True:
        image = takeScreenshot()
        data = image.load()
        iscollide(data)

        # print(asarray(image))

        # Draw the rectangle for cactus
        for i in range(300, 415):
            for j in range(600, 667):
                data[i, j] = 71

        image.show()
        break
        