from pico2d import *
import game_world
import game_framework

PIXEL_PER_METER = (10.0 / 0.3)
RUN_SPEED_KMPH = 5.0
RUN_SPEED_MPM = (RUN_SPEED_KMPH * 1000.0 / 60.0)
RUN_SPEED_MPS = (RUN_SPEED_MPM / 60.0)
RUN_SPEED_PPS = (RUN_SPEED_MPS * PIXEL_PER_METER)
TIME_PER_ACTION = 0.5
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 5

class Bird:
    image = None

    def __init__(self, x = 800, y = 300, speed = 10):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x, self.y = x, y
        self.speed = speed
        self.frame = 0
        self.sheet_level = 0
        self.face_dir = 1
        self.height = 336
        self.frame_init = 5
    def draw(self):
        # 183.6 168.6
        if self.face_dir == 1:
            flip = ' '
        else:
            flip = 'h'
        self.image.clip_composite_draw(int(self.frame)*184, int(self.height), 184, 168, 0, flip, self.x, self.y, 3*PIXEL_PER_METER, 3*PIXEL_PER_METER)

    def update(self):
        global frame_count
        match self.sheet_level:
            case 0:
                if self.frame >= 4:
                    self.sheet_level = 1
                    self.frame = 0
                self.height = 336
                frame_count = 5
            case 1:
                if self.frame >= 4:
                    self.sheet_level = 2
                    self.frame = 0
                self.height = 168
                frame_count = 5
            case 2:
                if self.frame >= 3:
                    self.sheet_level = 0
                    self.frame = 0
                self.height = 0
                frame_count = 4

        self.frame = (self.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % frame_count
        self.x += self.speed * game_framework.frame_time * RUN_SPEED_PPS
        if self.x > 1650:
            self.face_dir = -1
            self.speed = -self.speed
        elif self.x < 50:
            self.face_dir = 1
            self.speed = -self.speed
