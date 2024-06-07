import math
import random
from GameObject import *
from configs import *
from utils import *


class Bot(GameObject):
    START_POS = (507.008, 805.248)

    IMAGES_BY_TYPE = {
        "CAR": [Skin.BLACK_CAR, Skin.BLUE_CAR, Skin.GREEN_CAR, Skin.RED_CAR, Skin.YELLOW_CAR],
        "MOTORCYCLE": [Skin.BLACK_MOTORCYCLE, Skin.BLUE_MOTORCYCLE, Skin.GREEN_MOTORCYCLE, Skin.RED_MOTORCYCLE, Skin.YELLOW_MOTORCYCLE],
        "ROBOT": [Skin.BLUE_ROBOT, Skin.GREEN_ROBOT, Skin.RED_ROBOT, Skin.YELLOW_ROBOT],
        "SHIP": [Skin.BLACK_SHIP, Skin.YELLOW_SHIP, Skin.RED_SHIP, Skin.GREEN_SHIP, Skin.BLUE_SHIP],
        "SPACESHIP": [Skin.ORANGE_SPACESHIP, Skin.BLUE_SPACESHIP, Skin.GREEN_SPACESHIP, Skin.RED_SPACESHIP],
    }

    def __init__(self, x, y, max_vel, rotation_vel, path=[]):
        super().__init__(x, y, self.randomize_skin())
        self._path = path
        self.__current_point = 0
        self.__vel = max_vel
        self.__max_vel = max_vel
        self.__rotation_vel = rotation_vel
        self.__angle = -90
        self.__acceleration = 0.05
        self.current_point = 0
        self.lap_counted = False

    @staticmethod
    def randomize_skin():
        type = random.choice(list(Bot.IMAGES_BY_TYPE.keys()))
        vehicle = random.choice(Bot.IMAGES_BY_TYPE[type])
        return vehicle

    def draw(self, surface):
        blit_rotate_center(surface, self._img, (self._x, self._y), self.__angle)
        # self.draw_points(win)

    def draw_points(self, win):
        for point in self._path:
            pygame.draw.circle(win, (255, 0, 0), point, 5)

    def calculate_angle(self):
        target_x, target_y = self._path[self.__current_point]
        x_diff = target_x - self._x
        y_diff = target_y - self._y

        if y_diff == 0:
            desired_radian_angle = math.pi / 2
        else:
            desired_radian_angle = math.atan(x_diff / y_diff)

        if target_y > self._y:
            desired_radian_angle += math.pi

        difference_in_angle = self.__angle - math.degrees(desired_radian_angle)
        if difference_in_angle >= 180:
            difference_in_angle -= 360

        if difference_in_angle > 0:
            self.__angle -= min(self.__rotation_vel, abs(difference_in_angle))
        else:
            self.__angle += max(self.__rotation_vel, abs(difference_in_angle))

    def update_path_point(self):
        target = self._path[self.__current_point]
        target_rect = pygame.Rect(target[0] - 5, target[1] - 5, 10, 10)
        bot_rect = pygame.Rect(self._x, self._y, self._img.get_width(), self._img.get_height())

        if bot_rect.colliderect(target_rect):
            self.__current_point = (self.__current_point + 1) % len(self._path)

    def move_path(self):
        if self.__current_point > len(self._path):
            return

        self.calculate_angle()
        self.update_path_point()
        self.move()

    PATH = [(720, 843), (902, 859), (983, 842), (1022, 771), (1033, 681), (969, 627), (885, 586), (867, 497),
            (893, 406), (978, 365), (1037, 302), (1028, 223), (971, 167), (885, 151), (782, 156), (709, 175),
            (681, 211), (654, 304), (649, 400), (664, 454), (696, 502), (710, 578), (697, 620), (649, 642), (578, 644),
            (513, 633), (474, 605), (452, 559), (463, 507), (491, 467), (503, 412), (436, 373), (364, 368), (283, 364),
            (225, 367), (180, 410), (156, 486), (152, 559), (147, 633), (154, 722), (166, 774), (203, 824), (265, 841),
            (372, 824), (470, 821), (580, 819)]

    def move(self):
        if self.current_point >= len(self.path):
            return

        self.calculate_angle()
        self.update_path_point()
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

    def collide(self, mask, x=0, y=0):
        car_mask = pygame.mask.from_surface(self._img)
        offset = (int(self._x - x), int(self._y - y))
        point_of_interest = mask.overlap(car_mask, offset)
        return point_of_interest

    def get_overlaping_area(self, image, offset_x, offset_y):
        self_mask = pygame.mask.from_surface(self._img)
        who_mask = pygame.mask.from_surface(image)
        return who_mask.overlap_area(self_mask, [self._x - offset_x, self._y - offset_y])

    def collides_with(self, who):
        who_mask = who.get_mask()
        return who_mask.get_overlaping_area(self._img, self._x, self._y) > 0

    def bounce(self):
        self.__vel = -self.__vel / 3
        self.move()

    @property
    def path(self):
        return self._path

    def reset(self):
        self._x, self._y = self.START_POS
        self.__angle = 0
        self.__vel = 0
