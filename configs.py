from utils import *


class Skin:
    TRACK_1 = scale_image(pygame.image.load("imgs/maps/track_1.png"), 0.233)
    TRACK_2 = scale_image(pygame.image.load("imgs/maps/track_2.png"), 0.233)
    TRACK_3 = scale_image(pygame.image.load("imgs/maps/track_3.png"), 0.233)
    TRACK_4 = scale_image(pygame.image.load("imgs/maps/track_4.png"), 0.233)

    TRACK_1_BORDER = scale_image(pygame.image.load("imgs/maps/track_1_border.png"), 0.233)
    TRACK_2_BORDER = scale_image(pygame.image.load("imgs/maps/track_2_border.png"), 0.233)
    TRACK_3_BORDER = scale_image(pygame.image.load("imgs/maps/track_3_border.png"), 0.233)
    TRACK_4_BORDER = scale_image(pygame.image.load("imgs/maps/track_4_border.png"), 0.233)

    TRACK_1_FINISH = scale_image(pygame.image.load("imgs/maps/finish_line_1.png"), 0.233)
    TRACK_2_FINISH = scale_image(pygame.image.load("imgs/maps/finish_line_2.png"), 0.233)
    TRACK_3_FINISH = scale_image(pygame.image.load("imgs/maps/finish_line_3.png"), 0.233)
    TRACK_4_FINISH = scale_image(pygame.image.load("imgs/maps/finish_line_4.png"), 0.233)

    BOT_TYPES = ["CAR", "MOTORCYCLE", "ROBOT", "SHIP", "SPACESHIP"]
    COLORS = ["black", "blue", "orange", "green", "red", "yellow"]

    BLACK_CAR = scale_image(pygame.image.load("imgs/vehicles/Cars/car_black_5.png"), 0.233)
    BLUE_CAR = scale_image(pygame.image.load("imgs/vehicles/Cars/car_blue_5.png"), 0.233)
    GREEN_CAR = scale_image(pygame.image.load("imgs/vehicles/Cars/car_green_5.png"), 0.233)
    RED_CAR = scale_image(pygame.image.load("imgs/vehicles/Cars/car_red_5.png"), 0.233)
    YELLOW_CAR = scale_image(pygame.image.load("imgs/vehicles/Cars/car_yellow_5.png"), 0.233)

    BLACK_MOTORCYCLE = scale_image(pygame.image.load("imgs/vehicles/Motorcycles/motorcycle_black.png"), 0.233)
    BLUE_MOTORCYCLE = scale_image(pygame.image.load("imgs/vehicles/Motorcycles/motorcycle_blue.png"), 0.233)
    GREEN_MOTORCYCLE = scale_image(pygame.image.load("imgs/vehicles/Motorcycles/motorcycle_green.png"), 0.233)
    RED_MOTORCYCLE = scale_image(pygame.image.load("imgs/vehicles/Motorcycles/motorcycle_red.png"), 0.233)
    YELLOW_MOTORCYCLE = scale_image(pygame.image.load("imgs/vehicles/Motorcycles/motorcycle_yellow.png"), 0.233)

    BLUE_ROBOT = scale_image(pygame.image.load("imgs/vehicles/Robots/robot_3Dblue.png"), 0.233)
    GREEN_ROBOT = scale_image(pygame.image.load("imgs/vehicles/Robots/robot_3Dgreen.png"), 0.233)
    RED_ROBOT = scale_image(pygame.image.load("imgs/vehicles/Robots/robot_3Dred.png"), 0.233)
    YELLOW_ROBOT = scale_image(pygame.image.load("imgs/vehicles/Robots/robot_3Dyellow.png"), 0.233)

    BLACK_SHIP = scale_image(pygame.image.load("imgs/vehicles/Ships/ship (1).png"), 0.233)
    YELLOW_SHIP = scale_image(pygame.image.load("imgs/vehicles/Ships/ship (2).png"), 0.233)
    RED_SHIP = scale_image(pygame.image.load("imgs/vehicles/Ships/ship (3).png"), 0.233)
    GREEN_SHIP = scale_image(pygame.image.load("imgs/vehicles/Ships/ship (4).png"), 0.233)
    BLUE_SHIP = scale_image(pygame.image.load("imgs/vehicles/Ships/ship (5).png"), 0.233)

    ORANGE_SPACESHIP = scale_image(pygame.image.load("imgs/vehicles/Spaceships/playerShip1_orange.png"), 0.233)
    BLUE_SPACESHIP = scale_image(pygame.image.load("imgs/vehicles/Spaceships/playerShip1_blue.png"), 0.233)
    GREEN_SPACESHIP = scale_image(pygame.image.load("imgs/vehicles/Spaceships/playerShip1_green.png"), 0.233)
    RED_SPACESHIP = scale_image(pygame.image.load("imgs/vehicles/Spaceships/playerShip1_red.png"), 0.233)

    POWERUP_BOX = scale_image(pygame.image.load("imgs/Powerups/powerupRed_box.png"), 0.400)
    POWERUP_BANANA_BOX = scale_image(pygame.image.load("imgs/Powerups/powerupRed_banana.png"), 0.400)
    POWERUP_BOLT_BOX = scale_image(pygame.image.load("imgs/Powerups/powerupRed_bolt.png"), 0.400)
    POWERUP_ROCKET_BOX = scale_image(pygame.image.load("imgs/Powerups/powerupRed_rocket.png"), 0.400)
    POWERUP_SHIELD_BOX = scale_image(pygame.image.load("imgs/Powerups/powerupRed_shield.png"), 0.400)
    POWERUP_STAR_BOX = scale_image(pygame.image.load("imgs/Powerups/powerupRed_star.png"), 0.400)

    POWERUP_BANANA = scale_image(pygame.image.load("imgs/objects/banana.png"), 0.400)
    POWERUP_ROCKET = scale_image(pygame.image.load("imgs/objects/rocket.png"), 0.400)


class Window:
    FPS = 60
    WIDTH = Skin.TRACK_1.get_width()
    HEIGHT = Skin.TRACK_1.get_height()
    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
    TITLE = "Turbo Wheels"
    ICON = pygame.image.load("imgs/vehicles/Cars/car_red_icon.png")
