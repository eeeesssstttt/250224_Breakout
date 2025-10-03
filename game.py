import pgzrun


WIDTH = 800
HEIGHT = 600
TITLE = "BreakOut"

ball = Actor("ball")
ball.pos = [400, 300]
ball_speed = [3, -3]

player = Actor("normal_player1")
player.pos = [400, 550]
# player_images = ["normal_player1", "normal_player2", "normal_player3"]
# pygame helper can use this to make an animated sprite

def change_player_image():
    if player.image == "normal_player1":
        player.image = "normal_player2"
    else:
        player.image = "normal_player1"


clock.schedule_interval(change_player_image, 0.5)

_4hp_bricks = []
for y in range (0, 60, 30):
    for x in range(0, 800, 100):
        brick = Actor("red_brick", anchor = ["left", "top"])
        brick.pos = [x, y]
        _4hp_bricks.append(brick)
_3hp_bricks = []
for y in range (60, 120, 30):
    for x in range(0, 800, 100):
        brick = Actor("orange_brick", anchor = ["left", "top"])
        brick.pos = [x, y]
        _3hp_bricks.append(brick)
_2hp_bricks = []
for y in range (120, 180, 30):
    for x in range(0, 800, 100):
        brick = Actor("yellow_brick", anchor = ["left", "top"])
        brick.pos = [x, y]
        _2hp_bricks.append(brick)
_1hp_bricks = []
for y in range (180, 240, 30):
    for x in range(0, 800, 100):
        brick = Actor("green_brick", anchor = ["left", "top"])
        brick.pos = [x, y]
        _1hp_bricks.append(brick)

circle_position = [400, 300]

def invert_horizontal_speed():
    ball_speed[0] *= -1

def invert_vertical_speed():
    ball_speed[1] *= -1

def update():
    ball.x += ball_speed[0]
    ball.y += ball_speed[1]

    if ball.y < 10 or ball.y > HEIGHT - 10:
        invert_vertical_speed()

    if ball.x < 10 or ball.x > WIDTH - 10:
        invert_horizontal_speed()

    if ball.colliderect(player):
        invert_vertical_speed()

    for brick in _1hp_bricks:
        if ball.colliderect(brick):
            invert_vertical_speed()
            _1hp_bricks.remove(brick)
    for brick in _2hp_bricks:
        if ball.colliderect(brick):
            invert_vertical_speed()
            brick.image = "green_brick"
            _2hp_bricks.remove(brick)
            _1hp_bricks.append(brick)
    for brick in _3hp_bricks:
        if ball.colliderect(brick):
            invert_vertical_speed()
            brick.image = "yellow_brick"
            _3hp_bricks.remove(brick)
            _2hp_bricks.append(brick)
    for brick in _4hp_bricks:
        if ball.colliderect(brick):
            invert_vertical_speed()
            brick.image = "orange_brick"
            _4hp_bricks.remove(brick)
            _3hp_bricks.append(brick)



def draw():
    screen.clear()
    for brick in _4hp_bricks:
        brick.draw()
    for brick in _3hp_bricks:
        brick.draw()
    for brick in _2hp_bricks:
        brick.draw()
    for brick in _1hp_bricks:
        brick.draw()
    ball.draw()
    player.draw()

def on_mouse_move(pos):
    player.x = pos[0]

pgzrun.go()