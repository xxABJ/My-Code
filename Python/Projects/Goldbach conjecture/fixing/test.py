import math


def shape_checker(x):
    """This is based on the BASE system and the so called 'shapes' assigned to each other number (odds for BASE10) to make up the required primes needed to make up that number.\n
    BASE10 primes are made of maybe principle shapes that have a 'tree' number that is uniquely there which is able to reach out to all of the remain numbers.\n
    0 1 2 3 4 5 6 7 8 9\n
    unique number = 7\n
    evolution of amounts of shapes increases when main numbers reaches the checkpoints.\n
    check points are in (1, 3, 5,) & (7, 9)\n
    Simply said, if numbers passes is 5 or below it can be made out of n amount of shapes.
    so a 4 can be made out of (is between 2 - 5 therefore n = 0 -> n+1 -> n=1), and due to evolution of this process, n now becomes 1, and if next number lands is a 7 or "8" or 9 (is between 6 - 9 therefore n already is 1 -> n+1 -> n=2), more simply that number can be made out of ATMOST 2 shapes (prime numbers).\n
    then if it was a 13 then n would be 3."""

    main_shape = x


    #brute force main shape
    ms_amount = 0
    for _ in range(1, main_shape, 1):

        if _ % 5 == 0:

            ms_amount += 1
            continue

        if _ % 10 == 0:

            ms_amount += 1
            continue


    #brute force sp
    main_shape_sp = int(main_shape / 2)

    ms_sp_amount = 0
    for _ in range(1, main_shape_sp, 1):

        if _ % 5 == 0:

            ms_sp_amount += 1
            continue

        if _ % 10 == 0:

            ms_sp_amount += 1
            continue

    if ms_sp_amount == 0:
        print(f"\nms_sp_amount = {ms_sp_amount} is set to 1.\nmain_shape_sp = int(main_shape / 2) = {main_shape_sp}\n")
        ms_sp_amount = 1


    print(f"ms_amount = {ms_amount} and ms_sp_amount = {ms_sp_amount}\n")


    ## key? (only for ien = 8?)
    if ms_amount == ms_sp_amount:

        print(f"\nmain shape = {main_shape} and main shape sp = {main_shape_sp} are the same.that is calculated by:\n\nms_amount = for _ in range(1, main_shape(  {main_shape}  ), 1)\n  if _ % 5 == 0:\n    ms_amount += 1\n  if _ % 10 == 0:\n    ms_amount += 1\n\nmain_shape_sp = int(main_shape(  {main_shape}  ) / 2).\n\nms_sp_amount = for _ in range(1, main_shape_sp(  {main_shape_sp}  ), 1)\n  if _ % 5 == 0:\n    ms_sp_amount += 1\n  if _ % 10 == 0:\n    ms_sp_amount += 1\n")
        print(f"\nWE DO NOT subtract EN from ien2.\n")
        return False


    elif ms_amount != ms_sp_amount:

        print(f"\nmain shape = {main_shape} is larger than main shape sp = {main_shape_sp} that is calculated by:\n\nms_amount = for _ in range(1, main_shape(  {main_shape}  ), 1)\n  if _ % 5 == 0:\n    ms_amount += 1\n  if _ % 10 == 0:\n    ms_amount += 1\n\nmain_shape_sp = int(main_shape(  {main_shape}  ) / 2).\n\nms_sp_amount = for _ in range(1, main_shape_sp(  {main_shape_sp}  ), 1)\n  if _ % 5 == 0:\n    ms_sp_amount += 1\n  if _ % 10 == 0:\n    ms_sp_amount += 1\n")
        print(f"\nWE MAY need to subtract EN from ien2.\n")
        return True


shape_checker(500)
shape_checker(900)
shape_checker(1000)

def shape_checker_incrementation(x):
    """This is based on the BASE system and the so called 'shapes' assigned to each other number (odds for BASE10) to make up the required primes needed to make up that number.\n
    BASE10 primes are made of maybe principle shapes that have a 'tree' number that is uniquely there which is able to reach out to all of the remain numbers.\n
    0 1 2 3 4 5 6 7 8 9\n
    unique number = 7\n
    evolution of amounts of shapes increases when main numbers reaches the checkpoints.\n
    check points are in (1, 3, 5,) & (7, 9)\n
    Simply said, if numbers passes is 5 or below it can be made out of n amount of shapes.
    so a 4 can be made out of (is between 2 - 5 therefore n = 0 -> n+1 -> n=1), and due to evolution of this process, n now becomes 1, and if next number lands is a 7 or "8" or 9 (is between 6 - 9 therefore n already is 1 -> n+1 -> n=2), more simply that number can be made out of ATMOST 2 shapes (prime numbers).\n
    then if it was a 13 then n would be 3."""

    main_shape = x


    #brute force main shape
    ms_amount = 0
    for _ in range(1, main_shape, 1):

        if _ % 5 == 0:

            ms_amount += 1
            continue

        if _ % 10 == 0:

            ms_amount += 1
            continue


    #brute force sp
    main_shape_sp = int(main_shape / 2)

    ms_sp_amount = 0
    for _ in range(1, main_shape_sp, 1):

        if _ % 5 == 0:

            ms_sp_amount += 1
            continue

        if _ % 10 == 0:

            ms_sp_amount += 1
            continue

    if ms_sp_amount == 0:
        print(f"\nms_sp_amount = {ms_sp_amount} is set to 1.\nmain_shape_sp = int(main_shape / 2) = {main_shape_sp}\n")
        ms_sp_amount = 1


    print(f"ms_amount = {ms_amount} and ms_sp_amount = {ms_sp_amount}\n")


    incrementation_source = math.ceil(ms_amount / 10) * 10
    print(f"getting increment value for ms_amount = {ms_amount}, by rounding ms_amount to nearest 10?\n incrementation_source = {math.ceil(ms_amount / 10) * 10}\n")
    increment_value = 1
    incrementation_counter = 100
    for increments in range(ms_amount, incrementation_source + 1, 1):

        if increments % 100 == 0 and incrementation_counter > incrementation_source:
            print(f"Breaking loop as increments % 100 == 0 and incrementation_counter > incrementation_source:\nincrements = {increments}\nincrementation_counter = {incrementation_counter}\nincrementation_value = {increment_value}\nincrementation_source = {incrementation_source}")
            break


        elif increments % 100 == 0 and incrementation_counter == incrementation_source:
            print(f"Breaking loop as increments % 100 == 0 and incrementation_counter == incrementation_source:\nincrements = {increments}\nincrementation_counter = {incrementation_counter}\nincrementation_value = {increment_value}\nincrementation_source = {incrementation_source}")
            break


        elif increments % 100 == 0 and incrementation_counter < incrementation_source:
            print(f"adding 1 to increment_value and 100 to incrementation_counter")
            increment_value += 1
            incrementation_counter += 100
            print(f"increment_value = {increment_value}\nincrementation_counter = {incrementation_counter}\n")
            continue


        else:
            break


    if incrementation_counter <= 100:
        print(f"incrementation_counter = {incrementation_counter} is less than or equal to 100.")
        print(f"required_increments will be = 1")
        required_increments = 1


    else:
        required_increments = int(10 / ((1 / incrementation_counter) * 1000))
        print(f"Calcualtion:\nrequired_increments = int(10 / ((1 / incrementation_counter) * 1000))")
        print(f"required_increments calculated as {required_increments} based on incrementation_counter = {incrementation_counter}")

    return required_increments

    