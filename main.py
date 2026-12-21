import pygame
import random
from Player_sprites import hero, Platform, Coin, flip_image, Enemy, menu_player, menu_enemy
from Backdrop_sprites import BackgroundSprite, Cloud, Hill
from Level1 import get_coin_plan, get_platform_plan, get_enemy_plan
from World_update_fun import (
    move_world,
    ensure_ground,
    spawn_platforms,
    spawn_coins,
    spawn_enemies,
    spawn_menu_platforms
)
from menu import get_menu_platform_plan
from button_class import button, make_click_sound, update_hover, set_hand_cursor
game_over = False
score = 0
timer = 0
WIDTH = 800
HEIGHT = 600
FPS = 60
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("mygame")
clock = pygame.time.Clock()
camera_border_x = WIDTH//3
spawn_distance = 300
world_offset = 0
next_ground_x = 0
coin_images_original = []
for i in range(17, 25):
    image = pygame.image.load(f"Tiles/{i}.png").convert_alpha()
    coin_images_original.append(image)
enemy_spawn_distance = 50
font = pygame.font.SysFont('arial', 36)
big_font = pygame.font.SysFont('arial', 72, bold=True)

black = (0, 0, 0)
white = (255, 255, 255)
red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
purple = (128,0,128)
orange = (255,165,0)
brown = (165,42,42)
lemonsomething = (255,250,205)
yellow = (255,255,0)
cyan = (0,255,255)
dark_green = (6,64,43)
sky_blue = (135, 206, 235)
ground_y = HEIGHT -50
TILE_SIZE = 41
gravity = 0.3

game_state = "Menu"

start_button_img = pygame.image.load('Tiles/3start.png').convert_alpha()
exit_button_img = pygame.image.load('Tiles/1exit.png').convert_alpha()
rules_button_img = pygame.image.load('Tiles/2rules.png').convert_alpha()
rules_exit_button_img = pygame.image.load('Tiles/exitbutton2.png').convert_alpha()
menu_img = pygame.image.load('Tiles/MARIO.png').convert_alpha()
ground_img = pygame.image.load('Tiles/ground.png').convert_alpha()
platform_img = pygame.image.load('Tiles/platform.png').convert_alpha()
player_img = pygame.image.load('Tiles/player.png').convert_alpha()
ground1_img = pygame.image.load('Tiles/ground1,2,3layers.png').convert_alpha()
realcoin_img = pygame.image.load('Tiles/realcoin.png').convert_alpha()
startrun_img = pygame.image.load('Tiles/startrun.png').convert_alpha()
startrun1_img = pygame.image.load('Tiles/startrun1.png').convert_alpha()
run_img = pygame.image.load('Tiles/run.png').convert_alpha()
run1_img = pygame.image.load('Tiles/run1.png').convert_alpha()
endrun_img = pygame.image.load('Tiles/endrun.png').convert_alpha()
jump_img = pygame.image.load('Tiles/jump.png').convert_alpha()
jump_img1 = pygame.image.load('Tiles/jump1.png').convert_alpha()
jump_img2 = pygame.image.load('Tiles/jump2.png').convert_alpha()

start_button_img = pygame.transform.scale(start_button_img, (100, 80))
exit_button_img = pygame.transform.scale(exit_button_img, (100, 80))
rules_button_img = pygame.transform.scale(rules_button_img, (100, 80))
rules_exit_button_img = pygame.transform.scale(rules_exit_button_img, (100, 80))
menu_img = pygame.transform.scale(menu_img, (800, 600))
ground_img = pygame.transform.scale(ground_img, (TILE_SIZE, TILE_SIZE))
platform_img = pygame.transform.scale(platform_img, (TILE_SIZE, TILE_SIZE/2))
player_img = pygame.transform.scale(player_img, (40, 50))
ground1_img = pygame.transform.scale(ground1_img, (TILE_SIZE, TILE_SIZE))
realcoin_img = pygame.transform.scale(realcoin_img, (TILE_SIZE, TILE_SIZE))
startrun_img = pygame.transform.scale(startrun_img, (40, 50))
startrun1_img = pygame.transform.scale(startrun1_img, (40, 50))
run_img = pygame.transform.scale(run_img, (40, 50))
run1_img = pygame.transform.scale(run1_img, (40, 50))
endrun_img = pygame.transform.scale(endrun_img, (40, 50))
jump_img = pygame.transform.scale(jump_img, (40, 40))
jump_img1 = pygame.transform.scale(jump_img1, (40, 50))
jump_img2 = pygame.transform.scale(jump_img2, (40, 50))

start_button = button(start_button_img, (500, 415))
exit_button = button(exit_button_img, (590, 380))
rules_button = button(rules_button_img, (680, 345))
rules_exit_button = button(rules_exit_button_img, (680, 500))
menu_buttons = [start_button, exit_button, rules_button]
rules_buttons = [rules_exit_button]
click_sound = make_click_sound()
cursor_is_hand = False




sky1 = BackgroundSprite(0, 0, WIDTH, HEIGHT, sky_blue, 0.05, WIDTH)
sky2 = BackgroundSprite(WIDTH, 0, WIDTH, HEIGHT, sky_blue, 0.05,WIDTH)
hill1 = Hill(0, 360, 0.9, green, dark_green, WIDTH)
hill2 = Hill(500, 370, 0.9, green, dark_green, WIDTH)
hill3 = Hill(1000, 350, 0.9, green, dark_green, WIDTH)
cloud1 = Cloud(100, 80, 0.4, white, WIDTH)
cloud2 = Cloud(450, 140, 0.4, white, WIDTH)
cloud3 = Cloud(850, 90, 0.4, white, WIDTH)



platform_plan = get_platform_plan(platform_img)
coin_plan = get_coin_plan(coin_images_original)
enemy_plan = get_enemy_plan()




platforms = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
coins = pygame.sprite.Group()
background_sprites = pygame.sprite.Group()
world_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()
player_idle_right = player_img

player_jump_right = [
    jump_img,
    jump_img1,
    jump_img2,
]

player_walk_right = [
    startrun_img,
    startrun1_img,
    run_img,
    run1_img,
    endrun_img,
]

player_idle_left = flip_image(player_idle_right)

player_jump_left = []

for image in player_jump_right:
    player_jump_left.append(flip_image(image))

player_walk_left = []

for image in player_walk_right:
    player_walk_left.append(flip_image(image))


menu_sprites = pygame.sprite.Group()
menu_sprites.add(menu_player, menu_enemy)
all_sprites.add(platforms)
all_sprites.add(hero)

background_sprites.add(
    sky1,
    sky2,
    hill1,
    hill2,
    hill3,
    cloud1,
    cloud2,
    cloud3
)

next_ground_x = ensure_ground(
    next_ground_x,
    world_offset,
    WIDTH,
    HEIGHT,
    TILE_SIZE,
    ground_img,
    ground1_img,
    Platform,
    all_sprites,
    world_sprites,
    platforms,
)
menu_platforms = pygame.sprite.Group()
def spawn_all():
    spawn_platforms(
        platform_plan,
        world_offset,
        WIDTH,
        spawn_distance,
        TILE_SIZE,
        Platform,
        all_sprites,
        world_sprites,
        platforms,
    )
    spawn_coins(
        coin_plan,
        world_offset,
        WIDTH,
        spawn_distance,
        Coin,
        all_sprites,
        world_sprites,
        coins
    )
    spawn_enemies(
        enemy_plan,
        world_offset,
        WIDTH,
        enemy_spawn_distance,
        gravity,
        Enemy,
        platforms,
        all_sprites,
        world_sprites,
        enemies,
    )

spawn_all()
menu_plan = get_menu_platform_plan(platform_img)
spawn_menu_platforms(
        menu_plan,
        0,
        WIDTH,
        spawn_distance,
        TILE_SIZE,
        Platform,
        menu_platforms
        )
menu_player.platforms = menu_platforms
menu_enemy.platforms = menu_platforms
running = True
while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if game_state == "Menu":

            if start_button.handle_event(event, click_sound):
                game_state = "game"
                set_hand_cursor(False)
                cursor_is_hand = False
            if exit_button.handle_event(event, click_sound):
                pygame.time.wait(100)
                running = False
            if rules_button.handle_event(event, click_sound):
                game_state = "Rules"
                set_hand_cursor(False)
                cursor_is_hand = False
        if rules_exit_button.handle_event(event, click_sound):
            game_state = "Menu"
            set_hand_cursor(False)
            cursor_is_hand = False
        if event.type == pygame.QUIT:
            running = False

    if game_state == "Menu":
        menu_sprites.update()

        screen.blit(menu_img, (0, 0))
        menu_sprites.draw(screen)
        menu_platforms.draw(screen)
        update_hover(menu_buttons, pygame.mouse.get_pos())
        for button in menu_buttons:
            button.draw(screen)
        hand_needed = any(button.hover for button in menu_buttons)
        if hand_needed != cursor_is_hand:
            set_hand_cursor(hand_needed)
            cursor_is_hand = hand_needed

    if game_state == "Rules":
        menu_sprites.update()

        screen.blit(menu_img, (0, 0))
        menu_sprites.draw(screen)
        menu_platforms.draw(screen)

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        screen.blit(overlay, (0, 0))
        rules_text = font.render("Bro I don't believe u don't ", True, white)
        rules_text1 = font.render("know how to play Mario. Like come on", True, white)

        rules_rect = rules_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(rules_text, rules_rect)
        rules_rect1 = rules_text1.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
        screen.blit(rules_text1, rules_rect1)
        update_hover(rules_buttons, pygame.mouse.get_pos())
        for button in rules_buttons:
            button.draw(screen)
        hand_needed = any(button.hover for button in rules_buttons)
        if hand_needed != cursor_is_hand:
            set_hand_cursor(hand_needed)
            cursor_is_hand = hand_needed
    if game_state == "game":
        platforms.update()
        coins.update()
        background_sprites.update()
        world_sprites.update()
        enemies.update()
        hero.update(platforms, WIDTH, gravity)

    #-----#
        if hero.rect.centerx > camera_border_x:
            camera_dx = hero.rect.centerx - camera_border_x
            hero.rect.centerx = camera_border_x
            world_offset += camera_dx
            move_world(camera_dx, world_sprites, background_sprites)
        spawn_all()
        next_ground_x = ensure_ground(
            next_ground_x,
            world_offset,
            WIDTH,
            HEIGHT,
            TILE_SIZE,
            ground_img,
            ground1_img,
            Platform,
            all_sprites,
            world_sprites,
            platforms,
        )
        collected_coins = pygame.sprite.spritecollide(hero, coins, True)
        for coin in  collected_coins:
            score += coin.price

        if pygame.sprite.spritecollide(hero, enemies, True):
            game_state = "game_over"


        timer += 1
        screen.fill(white)
        background_sprites.draw(screen)
        all_sprites.draw(screen)
        score_text = font.render(f'Coins: {score}', True, black)
        time_text = font.render(f'Time: {timer}', True, black)
        distance_text = font.render(f'Distance: {int(world_offset)}', True, black)

        screen.blit(score_text, (20, 20))
        screen.blit(time_text, (500, 20))
        screen.blit(distance_text, (20, 60))


    if game_state == "game_over":
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))

        game_over_text = big_font.render('GAME OVER', True, white)
        game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(game_over_text, game_over_rect)

    pygame.display.flip()

pygame.quit()
