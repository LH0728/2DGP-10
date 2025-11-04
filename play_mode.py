from pico2d import *

from bird import Bird
from boy import Boy
from grass import Grass
import game_world

import game_framework


boy = None

def handle_events():
    global running

    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        else:
            boy.handle_event(event)

def init():
    global boy
    global running

    running = True
    grass = Grass()
    game_world.add_object(grass, 0)

    boy = Boy()
    game_world.add_object(boy, 1)


    for i in range(10):
        bird = Bird(x = 100 + i * 20, y= 200 + i * 40 )
        game_world.add_object(bird, 1)

def update():
    game_world.update()
    #강제로 delay를 줘서 느리게 만들어보자
    #delay(0.8)

def draw():
    clear_canvas()
    game_world.render()
    update_canvas()

def finish():
    game_world.clear()

def pause(): pass
def resume(): pass

