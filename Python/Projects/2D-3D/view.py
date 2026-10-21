from settings import *
from prop import prop


def activate_view():

    launch = Launch(w = 900, h = 900)
    view = prop()
    view.fill(launch.colour().random_colour())


    def run():

        while True:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:

                    pygame.quit()
                    return

                # render
                launch.screen.blit(view, (0, 0))
                pygame.display.update()


    return run()


activate_view()