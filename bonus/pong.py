import pygame

pygame.init()

screen = pygame.display.set_mode((1280,1080))

clock = pygame.time.Clock()

color = 255

temp = 0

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
    if temp == 1:
        color-=3
    if temp == 0:
        color+=3
    if color >= 255:
        temp = 1
    if color <= -255:
        temp = 0
    screen.fill(color)
    screen.blit(perso, (-100,30))
    screen.blit(perso2, (1050,30))

    # Refresh managment
    pygame.display.flip()
    clock.tick(60)