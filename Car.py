import math
from GameObject import *
from configs import *


class Car(GameObject):
    START_POS = (536.832, 836)

    def __init__(self, x, y, max_vel, rotation_vel):
        super().__init__(x, y, Skin.BLACK_CAR)
        self.__vel = 0
        self.__max_vel = max_vel
        self.__rotation_vel = rotation_vel
        self.__angle = -90
        self.__acceleration = 0.05
        self.__lap_counted = False

    def draw(self, surface):
        blit_rotate_center(surface, self._img, (self._x, self._y), self.__angle)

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

    def get_overlaping_area(self, image, offset_x, offset_y):
        self_mask = pygame.mask.from_surface(self._img)
        who_mask = pygame.mask.from_surface(image)
        return who_mask.overlap_area(self_mask, [self._x - offset_x, self._y - offset_y])

    def collides_with(self, who):
        return who.get_overlaping_area(self._img, self._x, self._y) > 0

    def reset(self):
        self._x, self._y = self.START_POS
        self.__angle = 0
        self.__vel = 0
