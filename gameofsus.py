import pgzrun
GREEN = 0, 200, 90
UP = False
LEFT = False
RIGHT = False
gravity = -9.81
WIDTH = 800
HEIGHT = 590
velocity = 0
base_speed = 0.1
speed_increase = 0.15
speed = base_speed
key_lifted = False
ups = 0
slow = False
pasta = Actor('pasta-removebg-preview.png')
pasta.pos = 100, 400
BOX = Rect((0, 400 + pasta.height/2), (800, 590))
def update():
    global UP, LEFT, RIGHT, gravity, ups, velocity, speed, base_speed, speed_increase, key_lifted
    velocity -= 1
    pasta.pos = pasta.pos[0], pasta.pos[1] - velocity
    pasta.left += speed
    if pasta.pos[1] > 400:
        pasta.pos = pasta.pos[0], 400
    if RIGHT:
        speed += speed_increase
    if LEFT:
        speed -= speed_increase
    if not RIGHT and not LEFT:
        speed = speed*0.79641
def draw():
    screen.fill((0, 191, 255))
    screen.clear
    pasta.draw()
    screen.draw.filled_rect(BOX, GREEN)
def on_key_down(key):
    global UP, LEFT, RIGHT, velocity, slow, key_lifted, speed
    if key == key.D:
        speed = base_speed
        RIGHT = True
        key_lifted = False
    if key == key.A:
        speed = -base_speed
        LEFT = True
        key_lifted = False
    if key == key.W:
        UP = True
        if pasta.pos[1] == 400:
            velocity = 20

def on_key_up(key):
    global UP, LEFT, RIGHT, gravity, ups, velocity, speed, slow, key_lifted
    if key == key.D:
        RIGHT = False
        key_lifted = True
    if key == key.A:
        LEFT = False
        key_lifted = True
pgzrun.go()