from pynput.keyboard import Key, Controller

keyboard = Controller()
import time

for i in range(50):
    keyboard.press(Key.media_volume_down)
    keyboard.release(Key.media_volume_down)
    time.sleep(0.1)