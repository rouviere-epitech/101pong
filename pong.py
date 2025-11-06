import math
# import pygame
import sys

while True:
    # pygame.init()
    try:
        try:
            if sys.argv[8] != None:
                exit(84)
        except:
            if sys.argv[1] == "-h":
                print("Usage")
                print("     ./101pong x0 y0 z0 x1 y1 z1 n")
                print()
                print()
                print("Description")
                print("     x0 ball abscissa at time t - 1")
                print("     y0 ball ordinate at time t - 1")
                print("     z0 ball altitude at time t - 1")
                print("     x1 ball abscissa at time t")
                print("     y1 ball ordinate at time t")
                print("     z1 ball altitude at time t")
                print("     n time shift (greater than or equal to zero, integer)")
                break
            x1 = float(sys.argv[1])
            y1 = float(sys.argv[2])
            z1 = float(sys.argv[3])
            x2 = float(sys.argv[4])
            y2 = float(sys.argv[5])
            z2 = float(sys.argv[6])
            t = int(sys.argv[7])
            paddle = float(30)
            paddle2 = float(-30)
            re1 = x2 - x1
            re2 = y2 - y1
            re3 = z2 - z1
            res = math.sqrt(re1**2+re2**2+re3**2)
            if res != 0:
                angle = math.asin(abs(y1)/res)*180/math.pi
            else:
                angle = 0
            print("The velocity vector of the ball is:")
            print("(", end = "")
            print("%.2f" % re1, end = "")
            print(", ", end = "")
            print("%.2f" % re2, end = "")
            print(", ", end = "")
            print("%.2f" % re3, end = "")
            print(")")
            print("At time t +", t," ball coordinates will be:")
            print("(", end = "")
            print("%.2f" % (re1*float(t)+x2), end = "")
            print(", ", end = "")
            print("%.2f" % (re2*float(t)+y2), end = "")
            print(", ", end = "")
            print("%.2f" % (re3*float(t)+z2), end = "")
            print(")")
            angle_correct = int(angle * 100)
            if re1*float(t) >= paddle or re1*float(t) <= paddle2:
                print("The incidence angle is:")
                print(float(angle_correct/100), "degrees")
            else:
                print("The ball won't reach the paddle.")

            # screen = pygame.display.set_mode((1280,1080))

            # clock = pygame.time.Clock()

            # color = 255

            # temp = 0

            # pygame.init()


            # while True:
            #     # Leave game managment
            #     for event in pygame.event.get():
            #         if event.type == pygame.QUIT:
            #             pygame.quit()
            #             raise SystemExit
            #     if pygame.key.get_pressed()[pygame.K_ESCAPE]:
            #         pygame.quit()
            #         raise SystemExit

            #     # Color background managment
            #     if pygame.key.get_pressed()[pygame.K_a]:
            #         color += 2
            #     if pygame.key.get_pressed()[pygame.K_z]:
            #         color -= 2
            #     if temp == 1:
            #         color-=3
            #     if temp == 0:
            #         color+=3
            #     if color >= 255:
            #         temp = 1
            #     if color <= -255:
            #         temp = 0
            #     screen.fill(color)
            #     screen.blit(perso, (-100,30))
            #     screen.blit(perso2, (1050,30))

            #     # Refresh managment
            #     pygame.display.flip()
            #     clock.tick(60)
            break
    except:
        exit(84)

    

    