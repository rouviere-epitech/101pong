import pygame
import sys
import random

pygame.init()
clock = pygame.time.Clock()

screen_width = 1280
screen_height = 1000
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Pong')

back_col = pygame.Color('grey12')
light_grey = (200,200,200)

x_ball_speed = 6
y_ball_speed = 6
temp = 0
score_player = 0
score_opponent = 0
velocity_of_bars = 1
pygame.init()

myfont = pygame.font.Font(None, 90)


ball = pygame.Rect(screen_width / 2 - 15, screen_height / 2 - 15, 30, 30)
player = pygame.Rect(screen_width - 30, screen_height / 2 - 75, 20, 150)
opponent = pygame.Rect(10, screen_height / 2 - 75, 20, 150)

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
        velocity_of_bars = 1
    if (ball.left >= screen_width):
        ball.x = screen_width / 2 - 15
        ball.y = screen_height / 2 - 15
        x_ball_speed = 6
        score_opponent += 1
        velocity_of_bars = 1
    
    screen.fill(back_col)
    pygame.draw.rect(screen, light_grey, player)
    pygame.draw.rect(screen, light_grey, opponent)
    pygame.draw.aaline(screen, light_grey, (screen_width / 2, screen_height), (screen_width / 2, 0), 5)
    pygame.draw.ellipse(screen, light_grey, ball)
    scoretext = myfont.render("{0}".format(score_player), 1, (200,200,200))
    screen.blit(scoretext, (2*screen_width/3, 10))
    scoretext = myfont.render("{0}".format(score_opponent), 1, (200,200,200))
    screen.blit(scoretext, (screen_width/3 - 75, 10))
    # Refresh managment
    pygame.display.flip()
    clock.tick(60)
