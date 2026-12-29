import os
import time

REPEAT_INTERVAL = 3600

while True:
    command = ''' osascript -e 'say *hello world!*'; osascript -e 'display alert *hello world* '''
    os.system(command)
    time.sleep(REPEAT_INTERVAL)