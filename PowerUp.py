from configs import *
from GameObject import *


class Powerup(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, self._img)
        self.__powerups = [Skin.POWERUP_BANANA_BOX, Skin.POWERUP_BOLT_BOX, Skin.POWERUP_ROCKET_BOX, Skin.POWERUP_SHIELD_BOX,
                           Skin.POWERUP_STAR_BOX]

    def draw(self, win):
        pass

    def draw_powerup_boxes(self):
        pass

    def randomize_powerup(self):
        pass