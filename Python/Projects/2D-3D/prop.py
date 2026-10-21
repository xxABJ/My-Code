from settings import *


def i_prpt(x = False, y = False):

    if x != False and y != False:
        x = int(x)
        y = int(y)

    elif x and y == False:
        x = int(x)
        y = 0

    elif y and x == False:
        y = int(y)
        x = 0

    else:
        x = 0
        y = 0

    i_prpt_tl = (0 + x, 0 + y)
    i_prpt_tr = (W + x, 0 + y)

    i_prpt_bl = (0 + x, H + y)
    i_prpt_br = (W + x, H + y)

    tl = i_prpt_tl
    tr = i_prpt_tr
    bl = i_prpt_bl
    br = i_prpt_br

    view = pygame.Surface((tr[0] - tl[0], bl[1] - tl[1]))

    return view


def prop(x = False, y = False):

    view = i_prpt(x, y)
    return view