import sys
from Car import *
from Bot import *
from utils import *

pygame.init()
pygame.display.set_caption(Window.TITLE)
pygame.display.set_icon(Window.ICON)


def show_winner_message(winner):
    font = pygame.font.SysFont(None, 100)
    text = font.render(f"{winner} Wins!", True, (255, 255, 255))
    text_rect = text.get_rect(center=(Window.WIDTH / 2, Window.HEIGHT / 2))
    Window.WIN.blit(text, text_rect)
    pygame.display.update()
    pygame.time.delay(3000)


clock = pygame.time.Clock()
game_images = [(Skin.TRACK_1, (0, 0)), (Skin.TRACK_1_FINISH, (573.7, 776.5))]
player_vehicle = Car(536.832, 836, 4, 4)
bot_vehicle = Bot(507.008, 805.248, 4, 7, Bot.PATH)
bot_lap_count = -1
player_lap_count = -1
NUM_LAPS_TO_WIN = 3
player_completed_first_lap = False
bot_completed_first_lap = False

run = True
while run:
    clock.tick(Window.FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        """if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            bot_vehicle.path.append(pos)

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()"""

    keys = pygame.key.get_pressed()
    moved = False

    if keys[pygame.K_LEFT]:
        player_vehicle.rotate(rotate_left=True)
    if keys[pygame.K_RIGHT]:
        player_vehicle.rotate(rotate_right=True)

    if keys[pygame.K_UP]:
        moved = True
        player_vehicle.move_forward()
    if keys[pygame.K_DOWN]:
        moved = True
        player_vehicle.move_backward()

    if not moved:
        player_vehicle.reduce_speed()

    if player_vehicle.collides_with(Skin.TRACK_1_BORDER):
        player_vehicle.bounce()

    if bot_vehicle.collides_with(Skin.TRACK_1_BORDER):
        bot_vehicle.bounce()

    bot_finish_collide = bot_vehicle.collides_with(Skin.TRACK_1_FINISH)
    if bot_finish_collide:
        if not bot_completed_first_lap:
            bot_lap_count += 1
            bot_completed_first_lap = True
            print(f"Bot Lap Count: {bot_lap_count}")
    else:
        bot_completed_first_lap = False

    player_finish_collide = player_vehicle.collides_with(Skin.TRACK_1_FINISH)
    if player_finish_collide:
        if not player_completed_first_lap:
            player_lap_count += 1
            player_completed_first_lap = True
            print(f"Player Lap Count: {player_lap_count}")
    else:
        player_completed_first_lap = False

    if bot_lap_count >= NUM_LAPS_TO_WIN:
        print("Computer Wins! Game Over.")
        show_winner_message("Computer")
        pygame.quit()
        sys.exit()

    if player_lap_count >= NUM_LAPS_TO_WIN:
        print("Player Wins! Game Over.")
        show_winner_message("Player")
        pygame.quit()
        sys.exit()

    for image, position in game_images:
        Window.WIN.blit(image, position)

    # Draw

    player_vehicle.draw(Window.WIN)
    bot_vehicle.draw(Window.WIN)
    bot_vehicle.draw_points()

    # Move

    bot_vehicle.move_path()

    pygame.display.update()

# print(bot_vehicle.path)
pygame.quit()

# def show_main_menu(screen):

# def select_vehicle_menu(screen):

# def select_track_menu(screen):

# def show_pause_menu(screen):

# def run_game():
