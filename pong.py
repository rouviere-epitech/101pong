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

screen = pygame.display.set_mode((1280,720))

clock = pygame.time.Clock()

while True:
    # Process player inputs.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    # Do logical updates here.

    if pygame.key.get_pressed()[pygame.K_ESCAPE]:
        pygame.quit()
        raise SystemExit

    # screen.fill("blue")  # Fill the display with a solid color

    # Render the graphics here.

    if pygame.key.get_pressed()[pygame.K_z]:
        screen.fill("black")
    if pygame.key.get_pressed()[pygame.K_s]:
        screen.fill("blue")
    if pygame.key.get_pressed()[pygame.K_d]:
        screen.fill("grey")
    if pygame.key.get_pressed()[pygame.K_q]:
        screen.fill("green")


    pygame.display.flip()  # Refresh on-screen display
    clock.tick(60)         # wait until next frame (at 60 FPS)
