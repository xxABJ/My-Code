###
# ABJ's Prime Generator State Machine <3
###


# Addition 1: one of initial conditions; check through PD if any pair of numbers == ien, by started at round_down(ien/2)
# Addition 2: divisible by 3 check (not patch) -> in the correct place  MAYBE NOT REQUIRED DUE TO ADDITION 1

###

#func to find the slips
slips = [33, 95, 185, 391, 1027]

##



def tempPD(PD, ien):

    def round_down_half_ien(ien):

        ien = int(ien / 2)


        if str(ien)[-1] in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:
            tempPD_start = ien - int(str(ien)[-1])
            return tempPD_start

        else:
            tempPD_start = ien
            return tempPD_start

    tempPD_start = round_down_half_ien(ien)


    for prime in PD:
        if prime < tempPD_start:
            continue

        else:
            startprime = PD.index(prime)
            break


    tempPD = PD[startprime:]
    return tempPD


def check_tempPD(tempPD, ien):

    for i in range(len(tempPD)):

        for j in range(i, len(tempPD)):

            if tempPD[i] + tempPD[j] == ien:
                return True, (tempPD[i], tempPD[j])
    
    return False, (None, None)


## def np1 & np2 from check_tempPD(tempPD, ien)
# basic starting point at ien/2, probably wrong
def MC(PD, np2, ien):

    check_prime_combination_is_answer, np1_np2 = check_tempPD(tempPD(PD, ien), ien)
    
    if check_prime_combination_is_answer:
        return True, (np1_np2[0], np1_np2[1])
    
    else:
        return False, (np2, ien)


def find_slips(np1, np2, slips, area, symbol):

    if np1 in slips:
        print(f"{area}\n{symbol}\nNP1\nNP1\nNP1\nNP1\nNP1\n")
        return np1

    elif np2 in slips:
        print(f"{area}\n{symbol}\nNP2\nNP2\nNP2\nNP2\nNP2\n")
        return np2
    
    return False



PD = []

EN = 2

ien = 2

ns = False
pairs = False
pair = 0
dfpd_output = False


while ien < 10000:

    def np(x):

        print(f"np(x)\n{"="*10}\n Adding new prime/candidate   {x}   in PD...")
        PD.append(x)
        print(f"\nPD = {PD}\n{"+"*10}\n")


    def start():

        print(f"start()\n{"="*10}\nNext ien = {ien}\n and PD = {PD}\n{"+"*10}\n")


    def en(x):

        d_ien = x
        print(f"en(x)\n{"="*10}\nReaching the ending number when dividing by EN...\n")
        print(f"IEN = {x}\n")
        print("expression:")
        print(f"{d_ien} / {EN} = {d_ien  / EN}\n")


        print(f"---\nbefore while loops\n{x}\n\nafter while loops")
        loops = 0
        while True:
            # d_ien = d_ien 
            # print(f"{d_ien} / {EN} = {d_ien  / EN}")
            # print(str(new_d_ien).split('.')[-1][0])

            loops += 1
            new_d_ien = d_ien / EN
            print(f"{new_d_ien}")


            if str(new_d_ien).split('.')[-1][0] == '0':
                if new_d_ien > 2:
                    d_ien = new_d_ien
                    #input()
                    continue

                # x == 4 , d_ien == 2 after one division by EN = 2
                else:
                    print(f"\n *2* Ending number reached when dividing by EN = {d_ien}.\nLoops = {loops}\n---\n{"+"*10}\n")
                    return new_d_ien, loops

            else:
                print(f"\nEnding number reached when dividing by EN = {d_ien}.\nLoops = {loops}\n---\n{"+"*10}\n")
                return d_ien, loops


    # This is to get f -> bPD (biggest Prime in PD) * EN (Exponential number = 2)
    def bPD(_bPD, EN):

        return _bPD * EN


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


        ## key?
        if ms_amount == ms_sp_amount:

            print(f"\nmain shape = {main_shape} and main shape sp = {main_shape_sp} are the same.\n")
            print(f"WE DO NOT subtract EN from ien2.\n")
            return False


        elif ms_amount != ms_sp_amount:

            print(f"\nmain shape = {main_shape} is larger than main shape sp = {main_shape_sp}.\n")
            print(f"WE MAY need to subtract EN from ien2.\n")
            return True


    def divisible_from_PD(x, PD, output: bool = False):

        if output:
            print(f"divisible_from_PD(x)\n{'='*10}\nChecking if {x} is divisible by any prime in PD.\n")

        for _ in PD:

            if x % _ == 0 and x != _:

                if output:
                    print(PD)
                    print(f"-> {_} from PD List is a divisor of {x}.\n{'+'*10}\n")
                return _

        if output:
            print(f"No divisors found for {x} in PD.\n{'+'*10}\n")
        return False


    def divisible_by_7(x):

        d = x / 7
        if str(d).split('.')[-1][0] == '0':

                print(f"\n{x} is a multiple of 7.\n")
                return True

        print(f"\n{x} is not a multiple of 7.\n")
        return False

    # if ien in [2, 4, 8, 16, 32, 64]:

    #     input("ien in 2^n")
    #     continue


#########
##START##
#########

    print()
    print(f"*\n*\n****START***\n*\n*")
    print()

    PD = sorted(PD)
    primes = PD


    if primes == []:

        print("No primes found yet.\nAdding Exceptional number (2).\n")
        np(2)

    # elif ien == 4:

    #     print("\nlogic later, 4 = (2, 2).\n")
    #     #continue

    # elif ien == 6:

    #     print("\nlogic later, 6 = (3, 3).\n")
    #     np(3)
    #     #continue


    else:

        start()

        _en, loops = en(ien)

        print(f"   en = {_en}\n")


        ## Initial Even Number (IEN) == 4
        if loops <= ien / 2 and ien == 4:

            print(f"Prime pairs are:\n  ( {_en} , {_en} ) = \n")
            if _en not in PD:
                np(int(_en))
            print(PD)
            input()
            ien += 2
            pairs = True
            pair = _en
            continue


        ## Initial Even Number (IEN) / 2 == Two prime halves
        #6, 10, 14, 22, 26, 34, 38, 46
        elif loops <= ien / 2 and _en != 2 and divisible_from_PD(_en, PD, dfpd_output) == False and ien - _en == _en:

            print(f"Prime pairs are:\n  ( {_en} , {_en} ) = \n")
            if _en not in PD:
                np(int(_en))
            print(PD)
            input()
            ien += 2
            pairs = True
            pair = _en
            continue


        ## General case for other Initial Even Number (IEN) even numbers
        else:
            #_en = _en[0]

            # if int(_en) != 2:
            #     if _en not in PD:
            #         np(int(_en))
            #     print(PD)


            #     _bPD = PD[-1]
            #     print(f"\nLast prime in PD = {_bPD}\n")

            #     print("expression: bPD * EN = f")
            #     print(f"{_bPD} / {EN} = {_bPD / EN}\n")
            #     f = bPD(_bPD, EN)
            #     print(f"f = {f}\n")
            
            # For terminal calculations
            dfpd_output = True


            # Temperary insertion of _en into PD to go through the remaining calculations
            if _en not in PD:
                print("   OLD PD list", PD)
                print(f"\n   {_en} is not in PD, temporarily adding it as a prime.\n")
                #print(f"How is that possible?")
                np(int(_en))
                print("   TEMP_NEW PD list", PD, "\n")


            # Check if _en is divisible by any prime in PD
            dfpd = divisible_from_PD(_en, PD, dfpd_output)
            print(f"   (dfpd) Divisible from PD result for {_en} = {dfpd}\n")
            dfpd_output = False


            # 18, 30 ... Addition 1 ??
            if dfpd != False and _en != dfpd:

                print(f"   {_en} is divisible by {dfpd} which is in PD.\n")
                print(f"   Therefore {_en} is not a prime number.\n")


                # Remove _en from PD if it exists,
                # This should not happen after implementing Addition 1
                if _en in PD:
                    print(f"   {_en} in PD, Removing it.")
                    PD.remove(_en)
                    print(f"   {_en} removed from PD.\n")

                print(f"   PD = {PD}\n")

                print(f"old _en = {_en}  ,   we (dfpd = {dfpd}) * (_en/dfpd = {int(_en/dfpd)})\n")
                _en = dfpd * int(_en/dfpd)
                print(f"new _en = {_en}\n")

            
                input()


            _bPD = PD[-1]
            print(f"\nLast prime in PD = {_bPD}\n")




            if pairs == True:
                print(f"PAIR USED\npair = {pair} _bPD = {_bPD}")
                print("expression: pair * EN = f")
                print(f"{pair} * {EN} = {pair * EN}\n")
                f = pair * EN
                print(f"f = {f}\n")


            else:
                print("expression: bPD * EN = f")
                print(f"{_bPD} * {EN} = {_bPD * EN}\n")
                f = bPD(_bPD, EN)
                print(f"f = {f}\n")




            # NEW STANDPOINT
            if (f - _en) % 2 == 0:

                print("-----------------------------------NEW STANDPOINT (sp) required?")
                print(f"sp = {f} = ien2")

                ien2 = f

                if int(ien2 / 2) % 2 != 0 and shape_checker(int(ien2)) == True:


                    print(f"\nold ien2 = {ien2}")

                    # ien2 - 2
                    # print(f"ien2 - EN = {ien2} - {EN} = {ien2 - EN}")

                    ien2 = ien2 - _en
                    print(f"ien2 - _en = {ien2 + _en} - {_en} = {ien2}")

                    print(f"new ien2 = {ien2}\n")


                    print(f"\nien2 = {ien2}\n")

                    print(f"{'-'*10}")
                    _en, loops = en(ien2)


                else:

                    print(f"\nien2 = {ien2}\n")


                    print(f"{'-'*10}")
                    _en, loops = en(ien2)

                    ## if _en not in PD: ??

                    if (f - _en) % 2 == 0:

                        input("EXTRA SP REQUIRED")
                        MC()
                        break

                ns = True



            # use check_tempPD()
            ## an extra +2 in the end? and why?

            # BIGGER
            if f - _en > ien:
                print("BIGGER\nBIGGER\nBIGGER\nBIGGER\nBIGGER\nBIGGER\nBIGGER\nBIGGER\nBIGGER\nBIGGER\nBIGGER\n")
                print(f"\n{f} - {_en} = {f - _en} > {ien}\nwe add new axiom?\n")
                _np = _bPD
                print(f"BIGGER\nNP1\nien{ien} - _np{_np} = {ien - _np}\n")
                np1 = ien - _np


                ## an extra +2 in the end? and why?
                np2 = ien - np1
                print(f"NP2\n{ien} - {np1} = {ien - np1}\n")


                ## need a check after [+2] with PD list (the "external" primechecker)
                ## if not then we [+2]
                ## if not then we [+- 3]???
                ## is [] depending on actual primes? or the gaps?



                #@# 1

                if (np1 == 1 and divisible_by_7(np2 + 1)) or (np2 == 1 and divisible_by_7(np1 + 1)): # incrementing by multiples of 7 - related to 7

                    print(f"\n{np1} is not a prime number.\n")

                    print(f"\n{f} - {_en} = {f - _en} -> + 1 = {f - _en + 1}\nwe add new axiom?\n")
                    increment = int((f - _en + 1) / 7)
                    print(f"Unique patter in drawing as well !\n Incrementing bPD by {increment} ((f - _en + 1) / 7) \n bPD ({_bPD})= {_bPD} + {increment} = {_bPD + increment}\n")
                    print(f"NP1\nien - (_bPD + {increment}) = {ien} - {_bPD + increment} = {ien - (_bPD + increment)}\n")
                    np1 = ien - (_bPD + increment)

                    if np1 not in PD:
                        np(int(np1))

                    np2 = ien - np1
                    
                    if np2 not in PD:
                        np(int(np2))


                    if find_slips(np1, np2, slips, "BIGGER", "#@# 1"):
                        print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in BIGGER, #@# 1\n")
                        MC()
                    


                #@# 2
                #32(ns46,44), 52(second prime skip 47 + invalid prime candidate 49 in list)
                if divisible_from_PD(np1, PD, dfpd_output) != False and np1 != divisible_from_PD(np1, PD, dfpd_output):

                    d_np1 = divisible_from_PD(np1, PD, dfpd_output)

                    print(f"\n{np1} is divisible by {d_np1} in PD.\n")
                    print(f"Therefore {np1} is not a prime number.\n")

                    print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

                    #print(f"old np1 = {ien - np2}  ,   we {divisible_from_PD(np2)} * {divisible_from_PD(np2)}\n")
                    print(f"original np1 = (ien - _np) {np1}\nwe np1 ({np1}) / divisor ({d_np1})\n")
                    np1 = int(np1 / int(d_np1))
                    print(f"new np1 = {np1}\n")


                    # maybe np2 is used too later
                    mc_bool, mc_np1_np2 = MC(PD, np2, ien)


                    #@# 2.1
                    if mc_bool == True:

                        print(f"MC returned True with np1_np2 = {mc_np1_np2}\nNP1 = {mc_np1_np2[0]}\nNP2 = {mc_np1_np2[1]}\n")

                        if find_slips(np1, np2, slips, "BIGGER", "#@# 2.1"):
                            print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in BIGGER, #@# 2.1\n")
                            MC()


                    #@# 2.2
                    elif mc_bool == False and divisible_from_PD(np2, PD, dfpd_output) == False:

                        dfpd_output = True
                        divisible_from_PD(np2, PD, dfpd_output)
                        dfpd_output = False

                        
                        if np1 not in PD:
                            np(int(np1))

                        print(f"MC returned False with np1 = {np1} and np2 = {np2}\n")
                        print(f"divisible_from_PD returned FALSE for np2 = {np2}\n")
                        print(f"Recalculating np2 as ien - np1 ...\n")

                        print(f"NP1\n{np1}\n")
                        np2 = ien - np1
                        print(f"NP2\nien ({ien}) - np1 ({np1}) = {ien - np1}\n")

                        if np2 not in PD:
                            np(int(np2))


                        if find_slips(np1, np2, slips, "BIGGER", "#@# 2.2"):
                            print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in BIGGER, #@# 2.2\n")
                            MC()


                    #@# 2.3
                    ###### +2 to divisor (which makes it 5) maybe because EN?
                    ###### or +4 to divisor (which makes it 7) maybe because of ien can not have a NEW STANDPOINT due to it being the very first pairs primes and it is the one that triggers the variable pairs = True. ???
                    elif mc_bool == False and divisible_from_PD(np2, PD, dfpd_output) != False:

                        dfpd_output = True
                        divisible_from_PD(np2, PD, dfpd_output)
                        dfpd_output = False


                        print(f"MC returned False with np1 = {np1} and np2 = {np2}\n")
                        print(f"divisible_from_PD returned TRUE for np2 = {np2}\n")
                        #MC()


                        #guessing with divisor subtraction
                        print(f"Trying to guess np1 and np2 by subtracting the divisor of np2 from np2 ...\n")
                        divisor_valid = divisible_from_PD(int(d_np1), PD, dfpd_output)
                        print(f"Divisor valid check for d_np1 (divisible_from_PD(int(d_np1), PD, dfpd_output) = {d_np1}: {divisor_valid}\n")
                        if not divisor_valid:
                            np2 = ien - int(d_np1)
                            np1 = ien - np2


                            #@# 2.3.1
                            if divisible_from_PD(np2, PD, dfpd_output) != False and int(d_np1) in [3, 5]:

                                if int(d_np1) == 3:
                                
                                    print(f"New np2 = {np2} is divisible by {divisible_from_PD(np2, PD, dfpd_output)} in PD.\n")
                                    print(f"we add +2 to divisor due to -EN-")
                                    d_np1 = int(d_np1) + 2

                                    print(f"New divisor for np1 after adding 2: {d_np1}\n")
                                    print(f"new np2 = ien ({ien}) - divisor ({d_np1}) = {ien - int(d_np1)}\n")
                                    np2 = ien - int(d_np1)

                                    print(f"Updated np2 after adjusting divisor: {np2}\n")
                                    print(f"new np1 = ien ({ien}) - np2 ({np2}) = {ien - np2}\n")
                                    np1 = ien - np2

                                    print(f"After adjusting divisor, np1 = {np1}, np2 = {np2}\n")
                                    print(f"Checking if new np2 = {np2} is divisible by PD after adjustment...\n")
                                    divisor_valid = divisible_from_PD(int(d_np1), PD, dfpd_output)
                                    print(f"Divisor valid check for d_np1 (divisible_from_PD(int(d_np1), PD, dfpd_output) = {d_np1}: {divisor_valid}\n")

                                   
                                    # new divisor = int(d_np1) + 2 = (5)
                                    if not divisor_valid:
                                        np2 = ien - int(d_np1)
                                        np1 = ien - np2

                                        print(f"BIGGER\n#@# 2.3.1\n1X Adjustment\nNP1 = {np1}\n NP2 = {np2}\n")


                                    # new divisor = int(d_np1) + 2 = 5 -> +2 = (7) ,, +2 again because of IEN 4 ?:
                                    else:
                                        
                                        print(f"New np2 = {np2} is divisible by {divisible_from_PD(np2, PD, dfpd_output)} in PD.\n")
                                        print(f"we add +2 to divisor due to -EN-")
                                        d_np1 = int(d_np1) + 2

                                        print(f"New divisor for np1 after adding 2: {d_np1}\n")
                                        print(f"new np2 = ien ({ien}) - divisor ({d_np1}) = {ien - int(d_np1)}\n")
                                        np2 = ien - int(d_np1)

                                        print(f"Updated np2 after adjusting divisor: {np2}\n")
                                        print(f"new np1 = ien ({ien}) - np2 ({np2}) = {ien - np2}\n")
                                        np1 = ien - np2


                                        print(f"*2X*\nAfter adjusting divisor, np1 = {np1}, np2 = {np2}\n")
                                        print(f"Checking if new np2 = {np2} is divisible by PD after adjustment...\n")
                                        divisor_valid = divisible_from_PD(int(d_np1), PD, dfpd_output)
                                        print(f"Divisor valid check for d_np1 (divisible_from_PD(int(d_np1), PD, dfpd_output) = {d_np1}: {divisor_valid}\n")
                                        if not divisor_valid:
                                            np2 = ien - int(d_np1)
                                            np1 = ien - np2

                                            print(f"BIGGER\n#@# 2.3.1\n2X Adjustment\nNP1 = {np1}\n NP2 = {np2}\n")


                                        else:
                                            print(f"BIGGER\n#@# 2.3.1\nAFTER 2 ADJUSTEMENTS STILL DIVISIBLE BY PD\n")
                                            MC()


                                #@# 2.3.2
                                elif int(d_np1) == 5:
                                
                                    print(f"New np2 = {np2} is divisible by {divisible_from_PD(np2, PD, dfpd_output)} in PD.\n")
                                    print(f"we add +2 to divisor due to -EN-")
                                    d_np1 = int(d_np1) + 2

                                    print(f"New divisor for np1 after adding 2: {d_np1}\n")
                                    print(f"new np2 = ien ({ien}) - divisor ({d_np1}) = {ien - int(d_np1)}\n")
                                    np2 = ien - int(d_np1)

                                    print(f"Updated np2 after adjusting divisor: {np2}\n")
                                    print(f"new np1 = ien ({ien}) - np2 ({np2}) = {ien - np2}\n")
                                    np1 = ien - np2

                                    print(f"After adjusting divisor, np1 = {np1}, np2 = {np2}\n")
                                    print(f"Checking if new np2 = {np2} is divisible by PD after adjustment...\n")
                                    divisor_valid = divisible_from_PD(int(d_np1), PD, dfpd_output)
                                    print(f"Divisor valid check for d_np1 (divisible_from_PD(int(d_np1), PD, dfpd_output) = {d_np1}: {divisor_valid}\n")

                                   
                                    # new divisor = int(d_np1) + 2 = (7)
                                    if not divisor_valid:
                                        np2 = ien - int(d_np1)
                                        np1 = ien - np2

                                        print(f"BIGGER\n#@# 2.3.2\n1X Adjustment\nNP1 = {np1}\n NP2 = {np2}\n")


                                    # new divisor = int(d_np1) + 2 = 5 -> +2 = (9) ,, +2 again because of IEN 4 ?:
                                    else:
                                        
                                        print(f"New np2 = {np2} is divisible by {divisible_from_PD(np2, PD, dfpd_output)} in PD.\n")
                                        print(f"we add +2 to divisor due to -EN-")
                                        d_np1 = int(d_np1) + 2

                                        print(f"New divisor for np1 after adding 2: {d_np1}\n")
                                        print(f"new np2 = ien ({ien}) - divisor ({d_np1}) = {ien - int(d_np1)}\n")
                                        np2 = ien - int(d_np1)

                                        print(f"Updated np2 after adjusting divisor: {np2}\n")
                                        print(f"new np1 = ien ({ien}) - np2 ({np2}) = {ien - np2}\n")
                                        np1 = ien - np2


                                        print(f"*2X*\nAfter adjusting divisor, np1 = {np1}, np2 = {np2}\n")
                                        print(f"Checking if new np2 = {np2} is divisible by PD after adjustment...\n")
                                        divisor_valid = divisible_from_PD(int(d_np1), PD, dfpd_output)
                                        print(f"Divisor valid check for d_np1 (divisible_from_PD(int(d_np1), PD, dfpd_output) = {d_np1}: {divisor_valid}\n")
                                        if not divisor_valid:
                                            np2 = ien - int(d_np1)
                                            np1 = ien - np2

                                            print(f"BIGGER\n#@# 2.3.2\n2X Adjustment\nNP1 = {np1}\n NP2 = {np2}\n")


                                        else:
                                            print(f"BIGGER\n#@# 2.3.2\nAFTER 2 ADJUSTEMENTS STILL DIVISIBLE BY PD\n")
                                            MC()




                            print(f"BIGGER\n#@# 2.3\nNew np1 = {np1}, New np2 = {np2}\n")


                            if find_slips(np1, np2, slips, "BIGGER", "#@# 2.3"):
                                print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in BIGGER, #@# 2.3\n")
                                MC()                            


                        # else:
                        #     print(f"BIGGER\n#@# 2.3\nDivisor subtraction did not yield a valid guess for np1 and np2.\n")
                        #     MC(PD)



                #@# 3
                elif divisible_from_PD(np2, PD, dfpd_output) != False and np2 != divisible_from_PD(np2, PD, dfpd_output):

                    d_np2 = divisible_from_PD(np2, PD, dfpd_output)

                    print(f"\n{np2} is divisible by {d_np2} in PD.\n")
                    print(f"Therefore {np2} is not a prime number.\n")

                    print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

                    #print(f"old np2 = {ien - np1}  ,   we {divisible_from_PD(np1)} * {divisible_from_PD(np1)}\n")
                    print(f"original np2 = {ien - np1}  ,   we f ({f}) - original np2 ({np2})\n")
                    np1 = f - np2
                    print(f"new np1 = {np1}\n")

                    if np1 not in PD:
                        np(int(np1))

                    np2 = ien - np1
                    print(f"NP2\nien ({ien}) - np1 ({np1}) = {ien - np1}\n")

                    if np2 not in PD:
                        np(int(np2))


                    if find_slips(np1, np2, slips, "BIGGER", "#@# 3"):
                        print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in BIGGER, #@# 3\n")
                        MC()                        



                #@# 4
                #20, 44, 50(is checking here for check_tempPD correct?), 
                else:

                    if np1 not in PD:
                        np(int(np1))

                    if np2 not in PD:
                        np(int(np2))


                    if find_slips(np1, np2, slips, "BIGGER", "#@# 4"):
                        print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in BIGGER, #@# 4\n")
                        MC()



            #SMALLER OR EQUAL
            elif f - _en <= ien:
                print("SMALLER OR EQUAL\nSMALLER OR EQUAL\nSMALLER OR EQUAL\nSMALLER OR EQUAL\nSMALLER OR EQUAL\nSMALLER OR EQUAL\nSMALLER OR EQUAL\nSMALLER OR EQUAL\nSMALLER OR EQUAL\nSMALLER OR EQUAL\nSMALLER OR EQUAL\n")
                np1 = f - _en
                print(f"SMALLER OR EQUAL\nNP1\n{f} - {_en} = {f - _en}\n")


                ## an extra +2 in the end? and why?
                np2 = ien - np1
                print(f"NP2\n{ien} - {np1} = {ien - np1}\n")


                ## need a check after [+2] with PD list (the "external" primechecker)
                ## if not then we [+2]
                ## if not then we [+- 3]???
                ## is [] depending on actual primes? or the gaps?


                #@# 1
                #42
                if (np1 == 1 and divisible_by_7(np2 + 1)) or (np2 == 1 and divisible_by_7(np1 + 1)): # incrementing by multiples of 7 - related to 7

                    print(f"\n{np1} is not a prime number.\n")

                    print(f"\n{f} - {_en} = {f - _en} -> + 1 = {f - _en + 1}\nwe add new axiom?\n")
                    increment = int((f - _en + 1) / 7)
                    print(f"Unique pattern in drawing as well !\n Incrementing bPD by {increment} ((f - _en + 1) / 7) \n bPD ({_bPD})= {_bPD} + {increment} = {_bPD + increment}\n")
                    print(f"NP1\nien - (_bPD + {increment}) = {ien} - {_bPD + increment} = {ien - (_bPD + increment)}\n")
                    np1 = ien - (_bPD + increment)

                    if np1 not in PD:
                        np(int(np1))

                    np2 = ien - np1
                    
                    if np2 not in PD:
                        np(int(np2))


                    if find_slips(np1, np2, slips, "SMALLER OR EQUAL", "#@# 1"):
                        print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in SMALLER OR EQUAL, #@# 1.1.1\n")
                        MC()


                #@# 1.1
                #if np1 in PD and np2 in PD:
                elif np1 == 1 or np2 == 1:

                    if np1 == 1:
                        print(f"np1 is 1, which is not a prime number.\n")
                        MC()


                    #@# 1.1.1
                    if np2 == 1:
                        print(f"np2 is 1, which is not a prime number.\n")


                        # maybe np1 is used too later??
                        mc_bool, mc_np1_np2 = MC(PD, np1, ien)


                        if mc_bool == True:
                            print(f"SMALLER OR EQUAL\n#@# 1.1\nMC returned True with np1_np2 = {mc_np1_np2}\nNP1 = {mc_np1_np2[0]}\nNP2 = {mc_np1_np2[1]}\n")

                            if find_slips(np1, np2, slips, "SMALLER OR EQUAL", "#@# 1.1.1"):
                                print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in SMALLER OR EQUAL, #@# 1.1.1\n")
                                MC()



                        else:
                            print(f"SMALLER OR EQUAL\n#@# 1.1\nMC returned False\n")
                            MC()



                #@# 2
                #36, 40
                elif divisible_from_PD(np1, PD, dfpd_output) != False and np1 != divisible_from_PD(np1, PD, dfpd_output):

                    d_np1 = divisible_from_PD(np1, PD, dfpd_output)

                    print(f"\n{np1} is divisible by {d_np1} in PD.\n")
                    print(f"Therefore {np1} is not a prime number.\n")

                    print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

                    #print(f"old np1 = {ien - np2}  ,   we {divisible_from_PD(np2)} * {divisible_from_PD(np2)}\n")
                    print(f"original np1 = (ien - _np) {np1}\nwe np1 ({np1}) / divisor ({d_np1})\n")
                    np1 = int(np1 / int(d_np1))
                    print(f"new np1 = {np1}\n")

                    # maybe np2 is used too later
                    mc_bool, mc_np1_np2 = MC(PD, np2, ien)


                    #@# 2.1
                    if mc_bool == True:

                        print(f"MC returned True with np1_np2 = {mc_np1_np2}\nNP1 = {mc_np1_np2[0]}\nNP2 = {mc_np1_np2[1]}\n")

                        if find_slips(np1, np2, slips, "SMALLER OR EQUAL", "#@# 2.1"):
                            print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in SMALLER OR EQUAL, #@# 2.1\n")
                            MC()


                    #@# 2.2
                    elif mc_bool == False and divisible_from_PD(np2, PD, dfpd_output) == False:

                        dfpd_output = True
                        divisible_from_PD(np2, PD, dfpd_output)
                        dfpd_output = False

                        
                        if np1 not in PD:
                            np(int(np1))

                        print(f"MC returned False with np1 = {np1} and np2 = {np2}\n")
                        print(f"divisible_from_PD returned FALSE for np2 = {np2}\n")
                        print(f"Recalculating np2 as ien - np1 ...\n")

                        print(f"NP1\n{np1}\n")
                        np2 = ien - np1
                        print(f"NP2\nien ({ien}) - np1 ({np1}) = {ien - np1}\n")

                        if np2 not in PD:
                            np(int(np2))


                        if find_slips(np1, np2, slips, "SMALLER OR EQUAL", "#@# 2.2"):
                            print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in SMALLER OR EQUAL, #@# 2.2\n")
                            MC()



                    #@# 2.3
                    elif mc_bool == False and divisible_from_PD(np2, PD, dfpd_output) != False:

                        dfpd_output = True
                        divisible_from_PD(np2, PD, dfpd_output)
                        dfpd_output = False


                        print(f"MC returned False with np1 = {np1} and np2 = {np2}\n")
                        print(f"divisible_from_PD returned TRUE for np2 = {np2}\n")


                        #guessing with divisor subtraction
                        print(f"Trying to guess np1 and np2 by subtracting the divisor of np2 from np2 ...\n")
                        divisor_valid = divisible_from_PD(int(d_np1), PD, dfpd_output)
                        print(f"Divisor valid check for d_np1 (divisible_from_PD(int(d_np1), PD, dfpd_output) = {d_np1}: {divisor_valid}\n")
                        if not divisor_valid:
                            np2 = ien - int(d_np1)
                            np1 = ien - np2
                            print(f"SMALLER OR EQUAL\n#@# 2\nNew NP1 = {np1}\n New NP22 = {np2}\n")


                            if find_slips(np1, np2, slips, "SMALLER OR EQUAL", "#@# 2.3"):
                                print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in SMALLER OR EQUAL, #@# 2.3\n")
                                MC()


                        else:
                            print(f"SMALLER OR EQUAL\n#@# 2\nDivisor subtraction did not yield a valid guess for np1 and np2.\n")
                            MC(PD)



                #@# 3
                #28
                elif divisible_from_PD(np2, PD, dfpd_output) != False and np2 != divisible_from_PD(np2, PD, dfpd_output):

                    d_np2 = divisible_from_PD(np2, PD, dfpd_output)

                    print(f"\n{np2} is divisible by {d_np2} in PD.\n")
                    print(f"Therefore {np2} is not a prime number.\n")

                    print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

                    #print(f"old np2 = {ien - np1}  ,   we {divisible_from_PD(np1)} * {divisible_from_PD(np1)}\n")
                    print(f"original np2 = {ien - np1}  ,   we f ({f}) - original np2 ({np2})\n")
                    np1 = f - np2
                    print(f"new np1 = {np1}\n")

                    if np1 not in PD:
                        np(int(np1))

                    np2 = ien - np1
                    print(f"NP2\nien ({ien}) - np1 ({np1}) = {ien - np1}\n")

                    if np2 not in PD:
                        np(int(np2))


                    if find_slips(np1, np2, slips, "SMALLER OR EQUAL", "#@# 3"):
                        print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in SMALLER OR EQUAL, #@# 3\n")
                        MC()




                #@# 4
                #ai 54, 60, 66, 72, 78, 84, 90, 96, 102, 108, 114, 120
                #8(ns6), 12, 16(ns14,12), 18, 24, 30, 48(first prime skip 41), 
                else:

                    if np1 not in PD:
                        np(int(np1))

                    if np2 not in PD:
                        np(int(np2))


                    if find_slips(np1, np2, slips, "SMALLER OR EQUAL", "#@# 4"):
                        print(f"Slip found for ien: {ien}\nnp1 = {np1}\nnp2 = {np2}\n  in SMALLER OR EQUAL, #@# 4\n")
                        MC()




            # why is this?
            elif pairs == True and ns == False:
                # to break it and see if it enters here
                divisible_from_PD(10)
                print(f"NP1\nexpression:\nien - pair = {ien} - {pair} = {ien - pair}\n")
                np1 = ien - pair


                # an extra +2 in the end? and why?
                np2 = ien - np1
                print(f"NP2\n{ien} - {np1} = {ien - np1}\n")


                # need a check after [+2] with PD list (the "external" primechecker)
                # if not then we [+2]
                # if not then we [+- 3]???
                # is [] depending on actual primes? or the gaps?




                if (np1 == 1 and divisible_by_7(np2 + 1)) or (np2 == 1 and divisible_by_7(np1 + 1)): # incrementing by multiples of 7 - related to 7

                    print(f"\n{np1} is not a prime number.\n")

                    print(f"\n{f} - {_en} = {f - _en} -> + 1 = {f - _en + 1}\nwe add new axiom?\n")
                    increment = int((f - _en + 1) / 7)
                    print(f"Unique patter in drawing as well !\n Incrementing bPD by {increment} ((f - _en + 1) / 7) \n bPD ({_bPD})= {_bPD} + {increment} = {_bPD + increment}\n")
                    print(f"NP1\nien - (_bPD + {increment}) = {ien} - {_bPD + increment} = {ien - (_bPD + increment)}\n")
                    np1 = ien - (_bPD + increment)

                    if np1 not in PD:
                        np(int(np1))

                    np2 = ien - np1
                    
                    if np2 not in PD:
                        np(int(np2))





                if divisible_from_PD(np1, PD, dfpd_output) != False and np1 != divisible_from_PD(np1, PD, dfpd_output):

                    d_np1 = divisible_from_PD(np1, PD, dfpd_output)

                    print(f"\n{np1} is divisible by {d_np1} in PD.\n")
                    print(f"Therefore {np1} is not a prime number.\n")

                    print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

                    #print(f"old np1 = {ien - np2}  ,   we {divisible_from_PD(np2)} * {divisible_from_PD(np2)}\n")
                    print(f"original np1 = (ien - _np) {np1}\nwe np1 ({np1}) / divisor ({d_np1})\n")
                    np1 = int(np1 / int(d_np1))
                    print(f"new np1 = {np1}\n")

                    if np1 not in PD:
                        np(int(np1))

                    np2 = ien - np1
                    print(f"NP2\nien ({ien}) - np1 ({np1}) = {ien - np1}\n")

                    if np2 not in PD:
                        np(int(np2))





                elif divisible_from_PD(np2, PD, dfpd_output) != False and np2 != divisible_from_PD(np2, PD, dfpd_output):

                    d_np2 = divisible_from_PD(np2, PD, dfpd_output)

                    print(f"\n{np2} is divisible by {d_np2} in PD.\n")
                    print(f"Therefore {np2} is not a prime number.\n")

                    print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

                    #print(f"old np2 = {ien - np1}  ,   we {divisible_from_PD(np1)} * {divisible_from_PD(np1)}\n")
                    print(f"original np2 = {ien - np1}  ,   we f ({f}) - original np2 ({np2})\n")
                    np1 = f - np2
                    print(f"new np1 = {np1}\n")

                    if np1 not in PD:
                        np(int(np1))

                    np2 = ien - np1
                    print(f"NP2\nien ({ien}) - np1 ({np1}) = {ien - np1}\n")

                    if np2 not in PD:
                        np(int(np2))




                else:

                    if np1 not in PD:
                        np(int(np1))

                    if np2 not in PD:
                        np(int(np2))                

            # else:
            #     np1 = f - _en
            #     print(f"NP1\n{f} - {_en} = {f - _en}\n")

            
            
            # # an extra +2 in the end? and why?
            # np2 = ien - np1
            # print(f"NP2\n{ien} - {np1} = {ien - np1}\n")


            # # need a check after [+2] with PD list (the "external" primechecker)
            # # if not then we [+2]
            # # if not then we [+- 3]???
            # # is [] depending on actual primes? or the gaps?




            # if (np1 == 1 and divisible_by_7(np2 + 1)) or (np2 == 1 and divisible_by_7(np1 + 1)): # incrementing by multiples of 7 - related to 7

            #     print(f"\n{np1} is not a prime number.\n")

            #     print(f"\n{f} - {_en} = {f - _en} -> + 1 = {f - _en + 1}\nwe add new axiom?\n")
            #     increment = int((f - _en + 1) / 7)
            #     print(f"Unique patter in drawing as well !\n Incrementing bPD by {increment} ((f - _en + 1) / 7) \n bPD ({_bPD})= {_bPD} + {increment} = {_bPD + increment}\n")
            #     print(f"NP1\nien - (_bPD + {increment}) = {ien} - {_bPD + increment} = {ien - (_bPD + increment)}\n")
            #     np1 = ien - (_bPD + increment)

            #     if np1 not in PD:
            #         np(int(np1))

            #     np2 = ien - np1
                
            #     if np2 not in PD:
            #         np(int(np2))



            # #32
            # if divisible_from_PD(np1, PD, dfpd_output) != False and np1 != divisible_from_PD(np1, PD, dfpd_output):

            #     d_np1 = divisible_from_PD(np1, PD, dfpd_output)

            #     print(f"\n{np1} is divisible by {d_np1} in PD.\n")
            #     print(f"Therefore {np1} is not a prime number.\n")

            #     print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

            #     #print(f"old np1 = {ien - np2}  ,   we {divisible_from_PD(np2)} * {divisible_from_PD(np2)}\n")
            #     print(f"original np1 = (ien - _np) {np1}\nwe np1 ({np1}) / divisor ({d_np1})\n")
            #     np1 = int(np1 / int(d_np1))
            #     print(f"new np1 = {np1}\n")

            #     if np1 not in PD:
            #         np(int(np1))

            #     np2 = ien - np1
            #     print(f"NP2\nien ({ien}) - np1 ({np1}) = {ien - np1}\n")

            #     if np2 not in PD:
            #         np(int(np2))




            # #28
            # elif divisible_from_PD(np2, PD, dfpd_output) != False and np2 != divisible_from_PD(np2, PD, dfpd_output):

            #     d_np2 = divisible_from_PD(np2, PD, dfpd_output)

            #     print(f"\n{np2} is divisible by {d_np2} in PD.\n")
            #     print(f"Therefore {np2} is not a prime number.\n")

            #     print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

            #     #print(f"old np2 = {ien - np1}  ,   we {divisible_from_PD(np1)} * {divisible_from_PD(np1)}\n")
            #     print(f"original np2 = {ien - np1}  ,   we f ({f}) - original np2 ({np2})\n")
            #     np1 = f - np2
            #     print(f"new np1 = {np1}\n")

            #     if np1 not in PD:
            #         np(int(np1))

            #     np2 = ien - np1
            #     print(f"NP2\nien ({ien}) - np1 ({np1}) = {ien - np1}\n")

            #     if np2 not in PD:
            #         np(int(np2))


            # else:

            #     if np1 not in PD:
            #         np(int(np1))

            #     if np2 not in PD:
            #         np(int(np2))


    ns = False
    pairs = False
    dfpd_output = False
    input()
    ien += 2
    continue




#slips: 33, 95, 185, 391, 1027