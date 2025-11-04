from pico2d import *
import game_world
import game_framework

class Bird:
    image = None

    def __init__(self, x = 800, y = 300, speed = 10):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x, self.y = x, y
        self.speed = speed
    def draw(self):
        pass
    def update(self):
        pass