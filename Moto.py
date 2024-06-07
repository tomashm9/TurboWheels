import math
from GameObject import *
from configs import *


class Car(GameObject):
    START_POS = (536.832, 836)

    def __init__(self, x, y, max_vel, rotation_vel):
        super().__init__(x, y, Skin.GREEN_MOTORCYCLE)
        self.__vel = 0
        self.__max_vel = max_vel
        self.__rotation_vel = rotation_vel
        self.__angle = -90
        self.__acceleration = 0.05

    def draw(self, win):
        blit_rotate_center(win, self._img, (self._x, self._y), self.__angle)

    def move(self):
        horizontal = self.__vel * math.sin(math.radians(self.__angle))
        vertical = self.__vel * math.cos(math.radians(self.__angle))

        self._x -= horizontal
        self._y -= vertical

    def move_forward(self):
        self.__vel = min(self.__vel + self.__acceleration, self.__max_vel)
        self.move()

    def move_backward(self):
        self.__vel = max(self.__vel - self.__acceleration, -self.__max_vel / 2)
        self.move()

    def reduce_speed(self):
        self.__vel = max(self.__vel - self.__acceleration / 2, 0)
        self.move()

    def rotate(self, rotate_left=False, rotate_right=False):
        if rotate_left:
            self.__angle += self.__rotation_vel
        elif rotate_right:
            self.__angle -= self.__rotation_vel

    def bounce(self):
        self.__vel = -self.__vel / 3
        self.move()

    def collide(self, mask, x=0, y=0):
        car_mask = pygame.mask.from_surface(self._img)
        offset = (int(self._x - x), int(self._y - y))
        point_of_interest = mask.overlap(car_mask, offset)
        return point_of_interest

    def reset(self):
        self._x, self._y = self.START_POS
        self.__angle = 0
        self.__vel = 0
