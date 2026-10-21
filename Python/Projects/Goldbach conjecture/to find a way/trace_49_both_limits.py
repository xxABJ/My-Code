"""
Trace where 49 enters and leaves PD at two different run limits.
This will show exactly why 49 behaves differently.
"""

def run_with_limit(limit_val, label):
    print(f"\n{'='*80}")
    print(f"TRACING 49 WITH LIMIT = {limit_val}")
    print(f"{'='*80}\n")
    
    PD = []
    EN = 2
    ien = 2
    ns = False
    pairs = False
    pair = 0
    
    event_log = []
    
    def divisible_by_7(x):
        return x % 7 == 0
    
    def divisible_from_PD(x):
        for prime in PD:
            if x % prime == 0 and x != prime:
                return prime
        return False
    
    def shape_checker(x):
        return True  # simplified
    
    def np(x):
        PD.append(x)
        if x == 49:
            event_log.append(f"ien={ien}, EN={EN}: 49 ADDED to PD. Current PD: {sorted(PD)}")
            print(f"*** EVENT: 49 ADDED at ien={ien} ***")
    
    while ien < limit_val:
        PD = sorted(PD)
        
        # Check if 49 is about to be removed or was just added
        had_49_before = 49 in PD
        
        start_PD_state = PD.copy()
        
        _en = ien
        if _en not in PD:
            PD.append(int(_en))
        
        dfpd = divisible_from_PD(_en)
        
        if dfpd != False and _en != dfpd:
            if _en in PD:
                PD.remove(_en)
            _en = dfpd * int(_en/dfpd)
        
        _bPD = PD[-1]
        
        if pairs == True:
            f = pair * EN
        else:
            f = _bPD * EN
        
        if (f - _en) % 2 == 0:
            ien2 = f
            if int(ien2 / 2) % 2 != 0 and shape_checker(int(ien2)) == True:
                ien2 = ien2 - _en
                # simplified en() function
                d_ien = ien2
                while True:
                    new_d_ien = d_ien / EN
                    if str(new_d_ien).split('.')[-1][0] == '0':
                        if new_d_ien > 2:
                            d_ien = new_d_ien
                            continue
                        else:
                            _en = new_d_ien
                            break
                    else:
                        _en = d_ien
                        break
            else:
                d_ien = ien2
                while True:
                    new_d_ien = d_ien / EN
                    if str(new_d_ien).split('.')[-1][0] == '0':
                        if new_d_ien > 2:
                            d_ien = new_d_ien
                            continue
                        else:
                            _en = new_d_ien
                            break
                    else:
                        _en = d_ien
                        break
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
                PD.append(int(np1))
                if np1 == 49:
                    event_log.append(f"ien={ien}, EN={EN}: 49 ADDED (via increment logic). Current PD: {sorted(PD)}")
                    print(f"*** EVENT: 49 ADDED (increment) at ien={ien} ***")
            
            np2 = ien - np1
            if np2 not in PD:
                PD.append(int(np2))
                if np2 == 49:
                    event_log.append(f"ien={ien}, EN={EN}: 49 ADDED (as np2). Current PD: {sorted(PD)}")
                    print(f"*** EVENT: 49 ADDED (np2) at ien={ien} ***")
        
        elif divisible_from_PD(np1) != False and np1 != divisible_from_PD(np1):
            d_np1 = divisible_from_PD(np1)
            np1 = int(np1 / int(d_np1))
            
            if np1 not in PD:
                PD.append(int(np1))
                if np1 == 49:
                    event_log.append(f"ien={ien}, EN={EN}: 49 ADDED (via d_np1 repair). Current PD: {sorted(PD)}")
                    print(f"*** EVENT: 49 ADDED (d_np1) at ien={ien} ***")
            
            np2 = ien - np1
            if np2 not in PD:
                PD.append(int(np2))
                if np2 == 49:
                    event_log.append(f"ien={ien}, EN={EN}: 49 ADDED (as np2 after d_np1). Current PD: {sorted(PD)}")
                    print(f"*** EVENT: 49 ADDED (np2 after d_np1) at ien={ien} ***")
        
        elif divisible_from_PD(np2) != False and np2 != divisible_from_PD(np2):
            d_np2 = divisible_from_PD(np2)
            np1 = f - np2
            
            if np1 not in PD:
                PD.append(int(np1))
                if np1 == 49:
                    event_log.append(f"ien={ien}, EN={EN}: 49 ADDED (via d_np2 repair, f-np2). Current PD: {sorted(PD)}")
                    print(f"*** EVENT: 49 ADDED (d_np2 repair) at ien={ien} ***")
            
            np2 = ien - np1
            if np2 not in PD:
                PD.append(int(np2))
                if np2 == 49:
                    event_log.append(f"ien={ien}, EN={EN}: 49 ADDED (as np2 after d_np2). Current PD: {sorted(PD)}")
                    print(f"*** EVENT: 49 ADDED (np2 after d_np2) at ien={ien} ***")
        
        else:
            if np1 not in PD:
                PD.append(int(np1))
                if np1 == 49:
                    event_log.append(f"ien={ien}, EN={EN}: 49 ADDED (normal np1). Current PD: {sorted(PD)}")
                    print(f"*** EVENT: 49 ADDED (normal np1) at ien={ien} ***")
            
            if np2 not in PD:
                PD.append(int(np2))
                if np2 == 49:
                    event_log.append(f"ien={ien}, EN={EN}: 49 ADDED (normal np2). Current PD: {sorted(PD)}")
                    print(f"*** EVENT: 49 ADDED (normal np2) at ien={ien} ***")
        
        # Check for removal of 49
        has_49_after = 49 in PD
        if had_49_before and not has_49_after:
            event_log.append(f"ien={ien}, EN={EN}: 49 REMOVED from PD. Current PD: {sorted(PD)}")
            print(f"*** EVENT: 49 REMOVED at ien={ien} ***")
            # Check which value was divisible
            for p in start_PD_state:
                if 49 % p == 0 and p != 49:
                    print(f"    Reason: 49 is divisible by {p}")
                    event_log.append(f"           Divisible by {p}")
        
        ns = False
        pairs = False
        ien += 1
    
    print(f"\n\nFinal PD at limit {limit_val}: {sorted(PD)}")
    print(f"49 in final PD: {49 in PD}")
    print(f"\nEvent log for 49:")
    for event in event_log:
        print(f"  {event}")
    
    return PD, event_log

# Run both limits
pd_80, events_80 = run_with_limit(80, "limit_80")
pd_200, events_200 = run_with_limit(200, "limit_200")

print(f"\n\n{'='*80}")
print("COMPARISON SUMMARY")
print(f"{'='*80}")
print(f"\nAt limit 80: 49 in PD = {49 in pd_80}")
print(f"At limit 200: 49 in PD = {49 in pd_200}")

if (49 in pd_80) != (49 in pd_200):
    print(f"\n*** CONTRADICTION FOUND ***")
    print(f"49 is in PD at limit 80 but NOT at limit 200 (or vice versa)")
else:
    print(f"\nBoth runs agree on 49 status")
