###
# ABJ's Prime Generator State Machine <3
###

# Addition 1: one of initial conditions; check through PD if any pair of numbers == ien, by started at round_down(ien/2)
# Addition 2: divisible by 3 check (not patch) -> in the correct place  MAYBE NOT REQUIRED DUE TO ADDITION 1

###

#func to find the slips

##


#patching method 1, fix until it gets acurate but conditions varies with #BIGGER & #SMALLER
#my goal: make both conditions consistent (and maybe it's not even required, just like [#SMALLER 1 & #SMALLER 1.1])

###
###
###
#de Polignac's conjecture (minusing two primes to get ien)
#combining both doesn't make sense, but maybe required for the "state machine".
#first possiblitiy of combination at ien 162 (some before too, but -31 gets added in PD)
###
###
###



# ===== TRACKING VARIABLES =====
_2501_ien = None  # Will store when 2501 is added
# ==============================

def F_F_fix(character: str, np1, new_np1=False, second_recall=False, skip=False):
    # subtracting or adding exceptional number 2 to np1 and checking if it's in PD to make it the prime required to get np2.

    recall = False
    second_recall = second_recall


    if new_np1:
        print("New NP1 flag is set.")
        np1 = new_np1


    if character == "-":
    # OLD np1 - 2 = CORRECT np1
        print("\n\nSUBTRACTING 2 FROM NP1")
        print(f"OLD np1 ({np1}) -> \n NEW np1 = np1 - 2 = ({np1 - 2})")
        np1 = np1 - 2
        old_np = np1 + 2

        if np1 in PD:
            print(f"NEW np1 ({np1}) is in PD")
            return np1

        else:
            print(f"NEW np1 ({np1}) is not in PD")
            recall = True


    elif character == "+":
    # OLD np1 + 2 = CORRECT np1
        print("\n\nADDING 2 TO NP1")
        print(f"OLD np1 ({np1}) -> \n NEW np1 = np1 + 2 = ({np1 + 2})")
        np1 = np1 + 2
        old_np = np1 - 2

        if np1 in PD:
            print(f"NEW np1 ({np1}) is in PD")
            return np1
        else:
            print(f"NEW np1 ({np1}) is not in PD")
            recall = True


    if recall and not second_recall:
        print("Recall triggered. NP1 needs to be re-evaluated.\n\n")

        if character == "-":
            return F_F_fix("+", np1, new_np1=old_np, second_recall=True)
        elif character == "+":
            return F_F_fix("-", np1, new_np1=old_np, second_recall=True)
        
    if skip:
        print("Recall triggered. NP1 needs to be re-evaluated.\n\n")

        if character == "-":
            return F_F_fix("+", np1, new_np1, second_recall=True)
        elif character == "+":
            return F_F_fix("-", np1, new_np1, second_recall=True)


    else:
        print("\n\n*****\nRecall triggered but second recall already attempted. NP1 could not be fixed.\n*****\n\n")
        MC()
        



def ien_listing(ien, np1=None, np2=None):
    
    if np1 is not None and np2 is not None:
        if ien == np1 + np2:
            print(f"IEN {ien} is not skipped.\nAdding {ien} to IEN_notskipped")
            IEN_notskipped.append(ien)
            return
        elif ien != np1 + np2:
            print(f"IEN {ien} is skipped.\nAdding {ien} to IEN_skipped")
            IEN_skipped.append(ien)
            return
    
    elif pairs and np1 is None and np2 is None:
        print(f"IEN {ien} is not skipped and has valid pairs ({ien//2}, {ien//2}).\nAdding {ien} to IEN_notskipped")
        IEN_notskipped.append(ien)
        return

    else:
        print(f"Ien does not match any condition.\nien = {ien}\nnp1 = {np1}\nnp2 = {np2}")
        MC()



def tempPD(PD, ien):

    # def round_down_half_ien(ien):

    #     ien = int(ien / 2)


    #     if str(ien)[-1] in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:
    #         tempPD_start = ien - int(str(ien)[-1])
    #         return tempPD_start

    #     else:
    #         tempPD_start = ien
    #         return tempPD_start

    # tempPD_start = round_down_half_ien(ien)


    # for prime in PD:
    #     if prime < tempPD_start:
    #         continue

    #     else:
    #         startprime = PD.index(prime)
    #         break

    
    #tempPD = PD[startprime:]
    tempPD = PD[:]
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


def find_slips(np1, np2):

    if np1 in [33, 95, 185, 391, 1027]:
        print("NP1\nNP1\nNP1\nNP1\nNP1\n")
        return np1

    elif np2 in [33, 95, 185, 391, 1027]:
        print("NP2\nNP2\nNP2\nNP2\nNP2\n")
        return np2
    
    return False



PD = []
IEN_notskipped = []
IEN_skipped = []

EN = 2

ien = 2

ns = False
pairs = False
pair = 0
dfpd_output = False


while ien < 10000:

    def np(x):
        global ien, _2501_ien
        
        print(f"np(x)\n{"="*10}\n Adding new prime/candidate   {x}   in PD...")
        
        # TRACKING: When is 2501 added?
        if x == 2501:
            if _2501_ien is None:
                _2501_ien = ien
                with open('2501_found.txt', 'w') as log:
                    log.write(f"2501 was added at ien = {ien}\n")
                    log.write(f"PD length at that point: {len(PD)}\n")
                    log.write(f"First 50 items in PD: {PD[:50]}\n")
                print(f"\n{'*'*70}")
                print(f"*** 2501 ADDED AT ien = {ien} ***")
                print(f"{'*'*70}\n")
        
        PD.append(x)
        print(f"\nPD = {PD}\n{"+"*10}\n")


    def start():

        print(f"start()\n{"="*10}\nNext ien = {ien}\n\n and PD = {PD}\n\n and IEN_notskipped = {IEN_notskipped}\n\n and IEN_skipped = {IEN_skipped}\n{"+"*10}\n")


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
                    #pass  # REMOVED INPUT FOR TRACKING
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

            pairs = True
            ien_listing(ien)

            pass  # REMOVED INPUT FOR TRACKING

            ien += 2
            pair = _en
            continue


        ## Initial Even Number (IEN) / 2 == Two prime halves
        #6, 10, 14, 22, 26, 34, 38, 46
        elif loops <= ien / 2 and _en != 2 and divisible_from_PD(_en, PD, dfpd_output) == False and ien - _en == _en:

            dfpd_output = True
            print(f"Prime pairs are:\n  ( {_en} , {_en} ) = \n")
            if _en not in PD:
                np(int(_en))
            print(PD)

            pairs = True
            ien_listing(ien)

            pass  # REMOVED INPUT FOR TRACKING
            
            ien += 2
            dfpd_output = False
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

            
                pass  # REMOVED INPUT FOR TRACKING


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

                    print(f"\n#@# 1\n{np1} is not a prime number.\n")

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


                #@# 2
                #32(ns46,44), 52(second prime skip 47 + invalid prime candidate 49 in list)
                if divisible_from_PD(np1, PD, dfpd_output) != False and np1 != divisible_from_PD(np1, PD, dfpd_output):

                    d_np1 = divisible_from_PD(np1, PD, dfpd_output)

                    print(f"\n#@# 2\n{np1} is divisible by {d_np1} in PD.\n")
                    print(f"Therefore {np1} is not a prime number.\n")

                    print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

                    #print(f"old np1 = {ien - np2}  ,   we {divisible_from_PD(np2)} * {divisible_from_PD(np2)}\n")
                    print(f"original np1 = (ien - _np) {np1}\nwe np1 ({np1}) / divisor ({d_np1})\n")
                    np1 = int(np1 / int(d_np1))
                    print(f"new np1 = {np1}\n")


                    # new check before MC'ing (adding to PD, cheating?)
                    print(f"np1_1- Checking if np1 ({np1}) is divisible by any prime in PD ...\n")
                    dfpd_output = True
                    np1_1 = divisible_from_PD(np1, PD, dfpd_output)
                    dfpd_output = False

                    if np1_1 == False:
                        print(f"np1 ({np1}) is not divisible by any prime in PD.\n")
                        if np1 not in PD:
                            np(int(np1))

                    print(f"np2_1- Checking if np1 ({np2}) is divisible by any prime in PD ...\n")
                    dfpd_output = True
                    np2_1 = divisible_from_PD(np2, PD, dfpd_output)
                    dfpd_output = False

                    if np2_1 == False:
                        print(f"np2 ({np2}) is not divisible by any prime in PD.\n")
                        if np2 not in PD:
                            np(int(np2))

                    print(f"Checking if new np1 ({np1}) minus ien ({ien}) is divisible by any prime in PD. (which gives new_np2_b)\n")
                    new_np2_b = ien - np1
                    dfpd_output = True
                    new_np2_b_check = divisible_from_PD(new_np2_b, PD, dfpd_output)
                    dfpd_output = False

                    if new_np2_b_check == False:
                        print(f"new_np2_b ({new_np2_b}) is not divisible by any prime in PD.\n")
                        print(f"\n\nNP1 = {np1}\nNP2 = {new_np2_b}\n\n")
                        if new_np2_b not in PD:
                            np(int(new_np2_b))

                        np1 = np1
                        np2 = new_np2_b

                        if ien != 2:
                            ien_listing(ien, np1, np2)

                        ns = False
                        pairs = False
                        dfpd_output = False
                        pass  # REMOVED INPUT FOR TRACKING
                        ien += 2
                        continue                       


                    else:
                        print(f"new_np2_b ({new_np2_b}) is divisible by {new_np2_b_check} in PD.\n")
                        print(f"Therefore new_np2_b ({new_np2_b}) is not a prime number.\n")
                        print(f"Recalculating np1 and np2 with MC ...\n")


                    # maybe np2 is used too later
                    mc_bool, mc_np1_np2 = MC(PD, np1, ien)


                    if mc_bool == True:

                        print(f"MC returned True with np1_np2 = {mc_np1_np2}\nNP1 = {mc_np1_np2[0]}\nNP2 = {mc_np1_np2[1]}\n")
                        np1 = mc_np1_np2[0]
                        np2 = mc_np1_np2[1]


                    # bigger FF
                    elif mc_bool == False and divisible_from_PD(np2, PD, dfpd_output) == False:

                        dfpd_output = True
                        divisible_from_PD(np2, PD, dfpd_output)
                        dfpd_output = False


                        print(f"MC returned False with np1 = {np1} and np2 = {np2}\n")
                        print(f"divisible_from_PD returned FALSE for np2 = {np2}\n")
                        print(f"Recalculating np1 with F_F_fix\n")

                        np1_check = F_F_fix("-", np1)
                        np1_new = np1_check

                        print(f"Recalculating np2 (np2_new) as ien - np1 (np1_new) ...\n")

                        print(f"NP1 (np1_new)\n{np1_new}\n")
                        np2_new = ien - np1_new
                        print(f"NP2 (np2_new)\nien ({ien}) - np1 (np1_new) ({np1_new}) = {ien - np1_new}\n")
                        
                        print(f"Checking NP2 (np2_new) if it is divisible from PD ...\n")
                        dfpd_output = True
                        np2_check = divisible_from_PD(np2_new, PD, dfpd_output)
                        dfpd_output = False
                        if np2_check != False:
                            print(f"NP2 (np2_new) {np2_new} is divisible by {np2_check} in PD.\n")
                            print(f"Recalculating np1 (np1_new) with F_F_fix\nAnd switching operator from - to +\n")
                            np1_check_2 = F_F_fix("-", np1, np1_new, skip=True)
                            np1_new_2 = np1_check_2

                            print(f"Recalculating np2 (np2_new_2) as ien - np1 (np1_new_2) ...\n")

                            print(f"NP1 (np1_new_2)\n{np1_new_2}\n")
                            np2_new_2 = ien - np1_new_2
                            print(f"NP2 (np2_new_2)\nien ({ien}) - np1 (np1_new_2) ({np1_new_2}) = {ien - np1_new_2}\n")
                            
                            print(f"Checking NP2 (np2_new_2) if it is divisible from PD ...\n")
                            dfpd_output = True
                            np2_check_2 = divisible_from_PD(np2_new_2, PD, dfpd_output)
                            dfpd_output = False
                            if np2_check_2 != False:
                                print(f"NP2 (np2_new_2) {np2_new_2} is divisible by {np2_check_2} in PD.\n")
                                print(f"failed after switching operators.\n\nnp1 = {np1}\nnp1_new = {np1_new}\nnp1_new_2 = {np1_new_2}\nnp2 = {np2}\nnp2_new = {np2_new}\nnp2_new_2 = {np2_new_2}")
                                MC()

                            else:
                                print(f"NP2 (np2_new_2) {np2_new_2} is not divisible by any number in PD.\n")
                                np1 = np1_new_2
                                np2 = np2_new_2

                                if np1 not in PD:
                                    np(int(np1))

                                if np2 not in PD:
                                    np(int(np2))
                        
                        else:
                            print(f"NP2 (np2_new) {np2_new} is not divisible by any number in PD.\n")
                            np1 = np1_new
                            np2 = np2_new

                            if np1 not in PD:
                                np(int(np1))

                            if np2 not in PD:
                                np(int(np2))


                    # bigger FT
                    elif mc_bool == False and divisible_from_PD(np2, PD, dfpd_output) != False:

                        dfpd_output = True
                        divisible_from_PD(np2, PD, dfpd_output)
                        dfpd_output = False


                        print(f"BIGGER\n#@# 2\nMC returned False with np1 = {np1} and np2 = {np2}\n")
                        print(f"divisible_from_PD returned TRUE for np2 = {np2}\n")
                        #MC()


                        #guessing with divisor subtraction
                        print(f"Trying to guess np1 and np2 by subtracting the divisor of np2 from np2 ...\n")
                        divisor_valid = divisible_from_PD(int(d_np1), PD, dfpd_output)
                        print(f"Divisor valid check for d_np1 (divisible_from_PD(int(d_np1), PD, dfpd_output) = {d_np1}: {divisor_valid}\n")
                        if not divisor_valid:
                            np2 = ien - int(d_np1)
                            np1 = ien - np2
                            print(f"BIGGER\n#@# 2\nNew np1 = {np1}, New np2 = {np2}\n")

                        else:
                            print(f"BIGGER\n#@# 2\nDivisor subtraction did not yield a valid guess for np1 and np2.\n")
                            MC(PD)



                #@# 3
                elif divisible_from_PD(np2, PD, dfpd_output) != False and np2 != divisible_from_PD(np2, PD, dfpd_output):

                    d_np2 = divisible_from_PD(np2, PD, dfpd_output)

                    print(f"\n#@# 3\n{np2} is divisible by {d_np2} in PD.\n")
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




                #20, 44, 50(is checking here for check_tempPD correct?), 
                else:

                    if np1 not in PD:
                        np(int(np1))

                    if np2 not in PD:
                        np(int(np2))                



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

                    print(f"\n#@# 1\n{np1} is not a prime number.\n")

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


                #@# 1.1
                #if np1 in PD and np2 in PD:
                elif np1 == 1 or np2 == 1:

                    print("#@# 1.1")
                    if np1 == 1:
                        print(f"np1 is 1, which is not a prime number.\n")
                        MC()


                    if np2 == 1:
                        print(f"np2 is 1, which is not a prime number.\n")


                        # maybe np1 is used too later??
                        mc_bool, mc_np1_np2 = MC(PD, np1, ien)


                        if mc_bool == True:
                            print(f"SMALLER OR EQUAL\n#@# 1.1\nMC returned True with np1_np2 = {mc_np1_np2}\nNP1 = {mc_np1_np2[0]}\nNP2 = {mc_np1_np2[1]}\n")

                        else:
                            print(f"SMALLER OR EQUAL\n#@# 1.1\nMC returned False\n")
                            MC()



                #@# 2
                #36, 40
                elif divisible_from_PD(np1, PD, dfpd_output) != False and np1 != divisible_from_PD(np1, PD, dfpd_output):

                    d_np1 = divisible_from_PD(np1, PD, dfpd_output)

                    print(f"\n#@# 2\n{np1} is divisible by {d_np1} in PD.\n")
                    print(f"Therefore {np1} is not a prime number.\n")

                    print("trying to mirror mechanism of how we reuse 'PAIRS', but for the results ...")

                    #print(f"old np1 = {ien - np2}  ,   we {divisible_from_PD(np2)} * {divisible_from_PD(np2)}\n")
                    print(f"original np1 = (ien - _np) {np1}\nwe np1 ({np1}) / divisor ({d_np1})\n")
                    np1 = int(np1 / int(d_np1))
                    print(f"new np1 = {np1}\n")


                    # new check before MC'ing (adding to PD, cheating?)
                    print(f"np1_1- Checking if np1 ({np1}) is divisible by any prime in PD ...\n")
                    dfpd_output = True
                    np1_1 = divisible_from_PD(np1, PD, dfpd_output)
                    dfpd_output = False

                    if np1_1 == False:
                        print(f"np1 ({np1}) is not divisible by any prime in PD.\n")
                        if np1 not in PD:
                            np(int(np1))

                    print(f"np2_1- Checking if np1 ({np2}) is divisible by any prime in PD ...\n")
                    dfpd_output = True
                    np2_1 = divisible_from_PD(np2, PD, dfpd_output)
                    dfpd_output = False

                    if np2_1 == False:
                        print(f"np2 ({np2}) is not divisible by any prime in PD.\n")
                        if np2 not in PD:
                            np(int(np2))

                    print(f"Checking if new np1 ({np1}) minus ien ({ien}) is divisible by any prime in PD. (which gives new_np2_b)\n")
                    new_np2_b = ien - np1
                    dfpd_output = True
                    new_np2_b_check = divisible_from_PD(new_np2_b, PD, dfpd_output)
                    dfpd_output = False

                    if new_np2_b_check == False:
                        print(f"new_np2_b ({new_np2_b}) is not divisible by any prime in PD.\n")
                        print(f"\n\nNP1 = {np1}\nNP2 = {new_np2_b}\n\n")
                        if new_np2_b not in PD:
                            np(int(new_np2_b))

                        np1 = np1
                        np2 = new_np2_b

                        if ien != 2:
                            ien_listing(ien, np1, np2)

                        ns = False
                        pairs = False
                        dfpd_output = False
                        pass  # REMOVED INPUT FOR TRACKING
                        ien += 2
                        continue                       


                    else:
                        print(f"new_np2_b ({new_np2_b}) is divisible by {new_np2_b_check} in PD.\n")
                        print(f"Therefore new_np2_b ({new_np2_b}) is not a prime number.\n")
                        print(f"Recalculating np1 and np2 with MC ...\n")



                    # maybe np2 is used too later
                    mc_bool, mc_np1_np2 = MC(PD, np1, ien)


                    if mc_bool == True:

                        print(f"MC returned True with np1_np2 = {mc_np1_np2}\nNP1 = {mc_np1_np2[0]}\nNP2 = {mc_np1_np2[1]}\n")
                        np1 = mc_np1_np2[0]
                        np2 = mc_np1_np2[1]


                    # smaller FF
                    elif mc_bool == False and divisible_from_PD(np2, PD, dfpd_output) == False:

                        dfpd_output = True
                        divisible_from_PD(np2, PD, dfpd_output)
                        dfpd_output = False


                        print(f"MC returned False with np1 = {np1} and np2 = {np2}\n")
                        print(f"divisible_from_PD returned FALSE for np2 = {np2}\n")
                        print(f"Recalculating np1 with F_F_fix\n")

                        np1_check = F_F_fix("-", np1)
                        np1_new = np1_check

                        print(f"Recalculating np2 (np2_new) as ien - np1 (np1_new) ...\n")

                        print(f"NP1 (np1_new)\n{np1_new}\n")
                        np2_new = ien - np1_new
                        print(f"NP2 (np2_new)\nien ({ien}) - np1 (np1_new) ({np1_new}) = {ien - np1_new}\n")
                        
                        print(f"Checking NP2 (np2_new) if it is divisible from PD ...\n")
                        dfpd_output = True
                        np2_check = divisible_from_PD(np2_new, PD, dfpd_output)
                        dfpd_output = False
                        if np2_check != False:
                            print(f"NP2 (np2_new) {np2_new} is divisible by {np2_check} in PD.\n")
                            print(f"Recalculating np1 (np1_new) with F_F_fix\nAnd switching operator from - to +\n")
                            np1_check_2 = F_F_fix("-", np1, np1_new, skip=True)
                            np1_new_2 = np1_check_2

                            print(f"Recalculating np2 (np2_new_2) as ien - np1 (np1_new_2) ...\n")

                            print(f"NP1 (np1_new_2)\n{np1_new_2}\n")
                            np2_new_2 = ien - np1_new_2
                            print(f"NP2 (np2_new_2)\nien ({ien}) - np1 (np1_new_2) ({np1_new_2}) = {ien - np1_new_2}\n")
                            
                            print(f"Checking NP2 (np2_new_2) if it is divisible from PD ...\n")
                            dfpd_output = True
                            np2_check_2 = divisible_from_PD(np2_new_2, PD, dfpd_output)
                            dfpd_output = False
                            if np2_check_2 != False:
                                print(f"NP2 (np2_new_2) {np2_new_2} is divisible by {np2_check_2} in PD.\n")
                                print(f"failed after switching operators.\n\nnp1 = {np1}\nnp1_new = {np1_new}\nnp1_new_2 = {np1_new_2}\nnp2 = {np2}\nnp2_new = {np2_new}\nnp2_new_2 = {np2_new_2}")
                                MC()

                            else:
                                print(f"NP2 (np2_new_2) {np2_new_2} is not divisible by any number in PD.\n")
                                np1 = np1_new_2
                                np2 = np2_new_2

                                if np1 not in PD:
                                    np(int(np1))

                                if np2 not in PD:
                                    np(int(np2))
                        
                        else:
                            print(f"NP2 (np2_new) {np2_new} is not divisible by any number in PD.\n")
                            np1 = np1_new
                            np2 = np2_new

                            if np1 not in PD:
                                np(int(np1))

                            if np2 not in PD:
                                np(int(np2))


                    # smaller FT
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

                        else:
                            print(f"SMALLER OR EQUAL\n#@# 2\nDivisor subtraction did not yield a valid guess for np1 and np2.\n")
                            MC(PD)



                #@# 3
                #28
                elif divisible_from_PD(np2, PD, dfpd_output) != False and np2 != divisible_from_PD(np2, PD, dfpd_output):

                    print(np1)
                    print(np1)
                    print(np1)
                    print(np1)
                    print(np1)
                    #if np1 != 19.0:MC()

                    d_np2 = divisible_from_PD(np2, PD, dfpd_output)

                    print(f"\n#@# 3\n{np2} is divisible by {d_np2} in PD.\n")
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


                #ai 54, 60, 66, 72, 78, 84, 90, 96, 102, 108, 114, 120
                #8(ns6), 12, 16(ns14,12), 18, 24, 30, 48(first prime skip 41), 
                else:

                    if np1 not in PD:
                        np(int(np1))

                    if np2 not in PD:
                        np(int(np2))                



            # why is this?
            elif pairs == True and ns == False:
                # to break it and see if it enters here
                divisible_from_PD(10)
                print(f"NP1\nexpression:\nien - pair = {ien} - {pair} = {ien - pair}\n")
                MC()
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



    if ien != 2:
        ien_listing(ien, np1, np2)


    ns = False
    pairs = False
    dfpd_output = False
    pass  # REMOVED INPUT FOR TRACKING
    ien += 2
    continue




#slips: 33, 95, 185, 391, 1027



## 95 back at ien 8932