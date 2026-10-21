import random
import pygame


## IRL
W = 800
H = 800


class Launch:

    SCREEN = W, H

    def __init__(self, w=W, h=H):

        pygame.init()
        self.SCREEN = w, h
        self.screen = pygame.display.set_mode(self.SCREEN)
        pygame.display.set_caption("2D-3D Project")
        self.clock = pygame.time.Clock()



    # Important settings
    def colour():

        def random_colour():

            return random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)

        def choose_colour(x, y, z):

            return x, y, z
        
        
    FPS = 60


