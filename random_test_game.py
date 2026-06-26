import pgzrun
from math import floor
WIDTH = 800
HEIGHT = 590
key_pressed = None
num_of_keys = 0
keys_per_sec = 0
second = 0
seconds = 0
def update(dt):
    global num_of_keys, key_pressed, second, keys_per_sec, seconds
    second += dt
    seconds = divmod(second, 60)[1]
    if num_of_keys > 0:
        keys_per_sec = divmod(num_of_keys, seconds/60)
    else:
        keys_per_sec = 0
    print(keys_per_sec)
def draw():
    screen.fill((0, 191, 255))
    screen.clear

def on_key_down(key):
    global key_pressed, num_of_keys
    key_pressed = key
    if key:
       num_of_keys += 1
pgzrun.go()
