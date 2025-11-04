import math
import pygame

pygame.init()

# x1 = float (input("Coordonées x1 : "))
# y1 = float (input("Coordonées y1 : "))
# z1 = float (input("Coordonées z1 : "))
# x2 = float (input("Coordonées x2 : "))
# y2 = float (input("Coordonées y2 : "))
# z2 = float (input("Coordonées z2 : "))
# t = input("Time shift : ")

# paddle = float(input("Coordonéex x paddle de droite : "))
# paddle2 = float(input("Coordonéex x paddle de gauche : "))
# re1 = x2 - x1
# re2 = y2 - y1
# re3 = z2 - z1

# res = math.sqrt(re1**2+re2**2+re3**2)
# if res != 0:
#     angle = math.asin(abs(y1)/res)*180/math.pi
# else:
#     angle = 0
# print("The velocity vector of the ball is:")
# print("(", re1, ",", re2, ",", re3, ")")
# print("At time t +", t," ball coordinates will be:")
# print("(", re1*float(t), ",", re2*float(t), ",", re3*float(t), ")")
# angle_correct = int(angle * 100)
# if re1*float(t) >= paddle or re1*float(t) <= paddle2:
#     print("The incidence angle is:")
#     print(float(angle_correct/100), "degrees")
# else:
#     print("The ball won't reach the paddle.")

screen = pygame.display.set_mode((1280,1080))

clock = pygame.time.Clock()

color = 255

import pygame
from pygame.locals import *

pygame.init()


while True:
    # Leave game managment
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
    if pygame.key.get_pressed()[pygame.K_ESCAPE]:
        pygame.quit()
        raise SystemExit

    # Color background managment
    if pygame.key.get_pressed()[pygame.K_a]:
        color += 2
    if pygame.key.get_pressed()[pygame.K_z]:
        color -= 2
    screen.fill(color)
    if color > 255:
        color = 255
    if color < -255:
        color = -255
    screen.blit(perso, (-100,30))
    screen.blit(perso2, (1050,30))

    # Refresh managment
    pygame.display.flip()
    clock.tick(60)
