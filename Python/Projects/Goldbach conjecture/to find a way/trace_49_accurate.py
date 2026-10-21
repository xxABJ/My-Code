"""
Trace 49 through pd_evolution with two different limits, no input() calls.
"""

def run_trace(limit_val):
    print(f"\n{'='*80}\nRUNNING WITH LIMIT={limit_val}\n{'='*80}\n")
    
    PD = []
    EN = 2
    ien = 2
    ns = False
    pairs = False
    pair = 0
    
    events_49 = []
    
    def np(x):
        nonlocal events_49
        PD.append(x)
        if x == 49:
            events_49.append(f"ien={ien}: 49 ADDED, PD now contains {len(PD)} items")
        if x == 7:
            events_49.append(f"ien={ien}: **7 ADDED**, PD now contains {len(PD)} items")
    
    def en(x):
        d_ien = x
        loops = 0
        while True:
            loops += 1
            new_d_ien = d_ien / EN
            if str(new_d_ien).split('.')[-1][0] == '0':
                if new_d_ien > 2:
                    d_ien = new_d_ien
                    continue
                else:
                    return new_d_ien, loops
            else:
                return d_ien, loops
    
    def bPD(_bPD, EN):
        return _bPD * EN
    
    def shape_checker(x):
        main_shape = x
        ms_amount = 0
        for _ in range(1, main_shape, 1):
            if _ % 5 == 0 or _ % 10 == 0:
                ms_amount += 1
        
        main_shape_sp = int(main_shape / 2)
        ms_sp_amount = 0
        for _ in range(1, main_shape_sp, 1):
            if _ % 5 == 0 or _ % 10 == 0:
                ms_sp_amount += 1
        
        if ms_sp_amount == 0:
            ms_sp_amount = 1
        
        return ms_amount != ms_sp_amount
    
    def divisible_from_PD(x):
        for prime in PD:
            if x % prime == 0 and x != prime:
                return prime
        return False
    
    def divisible_by_7(x):
        d = x / 7
        return str(d).split('.')[-1][0] == '0'
    
    while ien < limit_val:
        PD = sorted(PD)
        primes = PD
        
        if primes == []:
            np(2)
        else:
            _en, loops = en(ien)
            
            if loops <= ien / 2 and ien == 4:
                if _en not in PD:
                    np(int(_en))
                ien += 2
                pairs = True
                pair = _en
                continue
            
            elif loops <= ien / 2 and _en != 2 and divisible_from_PD(_en) == False and ien - _en == _en:
                if _en not in PD:
                    np(int(_en))
                ien += 2
                pairs = True
                pair = _en
                continue
            
            else:
                if _en not in PD:
                    np(int(_en))
                
                dfpd = divisible_from_PD(_en)
                
                if dfpd != False and _en != dfpd:
                    if _en in PD:
                        PD.remove(_en)
                        if _en == 49:
                            events_49.append(f"ien={ien}: 49 REMOVED (divisible by {dfpd})")
                    _en = dfpd * int(_en/dfpd)
                
                _bPD = PD[-1]
                
                if pairs == True:
                    f = pair * EN
                else:
                    f = bPD(_bPD, EN)
                
                if (f - _en) % 2 == 0:
                    ien2 = f
                    if int(ien2 / 2) % 2 != 0 and shape_checker(int(ien2)) == True:
                        ien2 = ien2 - _en
                    _en, loops = en(ien2)
                    ns = True
                
                if f - _en > ien:
                    _np = _bPD
                    np1 = ien - _np
                elif f - _en <= ien:
                    np1 = f - _en
                elif pairs == True and ns == False:
                    np1 = ien - pair
                else:
                    np1 = f - _en
                
                np2 = ien - np1
                
                if (np1 == 1 and divisible_by_7(np2 + 1)) or (np2 == 1 and divisible_by_7(np1 + 1)):
                    increment = int((f - _en + 1) / 7)
                    np1 = ien - (_bPD + increment)
                    
                    if np1 not in PD:
                        np(int(np1))
                    
                    np2 = ien - np1
                    if np2 not in PD:
                        np(int(np2))
                
                elif divisible_from_PD(np1) != False and np1 != divisible_from_PD(np1):
                    d_np1 = divisible_from_PD(np1)
                    np1 = int(np1 / int(d_np1))
                    
                    if np1 not in PD:
                        np(int(np1))
                    
                    np2 = ien - np1
                    if np2 not in PD:
                        np(int(np2))
                
                elif divisible_from_PD(np2) != False and np2 != divisible_from_PD(np2):
                    d_np2 = divisible_from_PD(np2)
                    np1 = f - np2
                    
                    if np1 not in PD:
                        np(int(np1))
                    
                    np2 = ien - np1
                    if np2 not in PD:
                        np(int(np2))
                
                else:
                    if np1 not in PD:
                        np(int(np1))
                    
                    if np2 not in PD:
                        np(int(np2))
        
        ns = False
        pairs = False
        ien += 2
    
    print(f"\nFinal PD count: {len(PD)}")
    print(f"49 in final PD: {49 in PD}")
    if events_49:
        print(f"Events for 49:")
        for event in events_49:
            print(f"  {event}")
    else:
        print("No events logged for 49 (never added/removed)")
    
    return PD, 49 in PD, events_49

pd_80, has_49_at_80, events_80 = run_trace(80)
pd_200, has_49_at_200, events_200 = run_trace(200)

print(f"\n\n{'='*80}")
print("FINAL COMPARISON")
print(f"{'='*80}")
print(f"\nAt limit 80:  49 in PD = {has_49_at_80}")
print(f"At limit 200: 49 in PD = {has_49_at_200}")
print(f"\n49 behavior is CONSISTENT: {has_49_at_80 == has_49_at_200}")
