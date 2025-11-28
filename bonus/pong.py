import pygame
import sys
import random

pygame.init()
clock = pygame.time.Clock()

screen_width = 1280
screen_height = 1000
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Pong')

back_c = (10,10,10)
back_col = (10,10,10)
back_col_1 = (248,248,248)
back_col_2 = (255,241,49)
back_col_3 = (0,163,218)
back_col_4 = (194,244,73)
light_c = (200,200,200)
light_grey = (200,200,200)
light_grey_1 = (0,0,0)
light_grey_2 = (251,73,43)
light_grey_3 = (250,159,224)
light_grey_4 = (5,5,7)
ball_c = (200, 200, 200)
ball_col = (200, 200, 200)
ball_col_1 = (89, 59, 254)
ball_col_2 = (17, 17, 17)
ball_col_3 = (26, 26, 42)
ball_col_4 = (0, 32, 238)


maw = random.randint(0, 5)

x_ball_speed = 6
y_ball_speed = 6
temp = 0
score_player = 1
score_opponent = 1
velocity_of_bars = 2
tempo = 0
tempos = 0
why = 0
maw = 0
pygame.init()

myfont = pygame.font.Font(None, 90)


ball = pygame.Rect(screen_width / 2 - 15, screen_height / 2 - 15, 30, 30)
player = pygame.Rect(screen_width - 30, screen_height / 2 - 75, 11, 150)
opponent = pygame.Rect(19, screen_height / 2 - 75, 11, 150)

while True:
    # Leave game managment
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    if pygame.key.get_pressed()[pygame.K_ESCAPE]:
        pygame.quit()
        sys.exit()
    if pygame.key.get_pressed()[pygame.K_UP] and player.top >= 0:
        player.y -= 10 * velocity_of_bars
    if pygame.key.get_pressed()[pygame.K_DOWN] and player.bottom <= screen_height:
        player.y += 10 * velocity_of_bars
    if pygame.key.get_pressed()[pygame.K_a] and opponent.top >= 0:
        opponent.y -= 10 * velocity_of_bars
    if pygame.key.get_pressed()[pygame.K_q] and opponent.bottom <= screen_height:
        opponent.y += 10 * velocity_of_bars

    ball.x += x_ball_speed
    ball.y += y_ball_speed
    if (ball.top <= 0 or ball.bottom >= screen_height):
        y_ball_speed *= -1
    if (ball.right >= screen_width - 30 and ball.bottom >= player.top and ball.top <= player.bottom):
        x_ball_speed *= -1.1
        velocity_of_bars *= 1.05
    if (ball.left <= 30 and ball.bottom >= opponent.top and ball.top <= opponent.bottom):
        x_ball_speed *= -1.1
        velocity_of_bars *= 1.05
    if (ball.right <= 0):
        ball.x = screen_width / 2 - 15
        ball.y = screen_height / 2 - 15
        x_ball_speed = 6
        score_player += 1
        velocity_of_bars = 2
        tempo -= 1
        print(tempo)
    if (ball.left >= screen_width):
        ball.x = screen_width / 2 - 15
        ball.y = screen_height / 2 - 15
        x_ball_speed = -6
        score_opponent += 1
        velocity_of_bars = 2
        tempo -= 1
        print(tempo)
    maw = random.randint(1, 5)
    if (score_opponent % 10 == 0 and tempo <= 0 or score_player % 10 == 0 and tempo <= 1):
        if (maw == 1):
            back_c = back_col_1
            light_c = light_grey_1
            ball_c = ball_col_1
        if (maw == 2):
            back_c = back_col_2
            light_c = light_grey_2
            ball_c = ball_col_2
        if (maw == 3):
            back_c = back_col_3
            light_c = light_grey_3
            ball_c = ball_col_3
        if (maw == 4):
            back_c = back_col_4
            light_c = light_grey_4
            ball_c = ball_col_4
        if (maw == 5):
            back_c = back_col
            light_c = light_grey
            ball_c = ball_col
        tempo = 11
    elif (tempo == 1):
        if (maw == 1):
            back_c = back_col_1
            light_c = light_grey_1
            ball_c = ball_col_1
        if (maw == 2):
            back_c = back_col_2
            light_c = light_grey_2
            ball_c = ball_col_2
        if (maw == 3):
            back_c = back_col_3
            light_c = light_grey_3
            ball_c = ball_col_3
        if (maw == 4):
            back_c = back_col_4
            light_c = light_grey_4
            ball_c = ball_col_4
        if (maw == 5):
            back_c = back_col
            light_c = light_grey
            ball_c = ball_col

    screen.fill(back_c)
    pygame.draw.rect(screen, light_c, player)
    pygame.draw.rect(screen, light_c, opponent)
    pygame.draw.aaline(screen, light_c, (screen_width / 2, screen_height), (screen_width / 2, 0), 5)
    pygame.draw.ellipse(screen, ball_c, ball)
    scoretext = myfont.render("{0}".format(score_player - 1), 1, (light_grey))
    screen.blit(scoretext, (2*screen_width/3, 10))
    scoretext = myfont.render("{0}".format(score_opponent - 1), 1, (light_grey))
    screen.blit(scoretext, (screen_width/3 - 75, 10))
    # Refresh managment
    pygame.display.flip()
    clock.tick(60)
