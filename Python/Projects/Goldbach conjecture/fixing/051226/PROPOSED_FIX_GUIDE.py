"""
PROPOSED FIX FOR 2501 COMPOSITE LEAKAGE
========================================

This shows where and how to add the bidirectional check
with SAFETY MEASURES to prevent infinite loops.

The fix checks: if (old_np1 - ien) is divisible by 7
Then tries candidates before calling MC()
"""

# ============================================================================
# ADDITION FOR BIGGER SECTION (around line 685-688)
# ============================================================================

BIGGER_ADDITION = """
                    # ===== NEW CONDITION: Check for 7-divisibility pattern =====
                    # This catches composites that slip through normal checks
                    old_np1_minus_ien = abs(old_np1 - ien)  # Where old_np1 is the original np1 before division
                    
                    if old_np1_minus_ien % 7 == 0:
                        print(f"\\n{'='*70}")
                        print(f"7-DIVISIBILITY PATTERN DETECTED!")
                        print(f"old_np1 ({old_np1}) - ien ({ien}) = {old_np1_minus_ien} (divisible by 7)")
                        print(f"Attempting to validate candidates BEFORE MC()...")
                        print(f"{'='*70}\\n")
                        
                        # Try the alternative candidates that were generated
                        candidates_to_check = [(np1_new, np2_new)]  # From the F_F_fix attempt
                        
                        for candidate_np1, candidate_np2 in candidates_to_check:
                            check_np1 = divisible_from_PD(candidate_np1, PD, True)
                            check_np2 = divisible_from_PD(candidate_np2, PD, True)
                            
                            if check_np1 == False and check_np2 == False:
                                print(f"\\nBoth candidates are valid after divisibility check!")
                                print(f"np1 = {candidate_np1}, np2 = {candidate_np2}")
                                np1 = candidate_np1
                                np2 = candidate_np2
                                
                                if np1 not in PD:
                                    np(int(np1))
                                if np2 not in PD:
                                    np(int(np2))
                                
                                if ien != 2:
                                    ien_listing(ien, np1, np2)
                                
                                # CRITICAL: Don't increment ien, restart loop for same ien
                                print(f"\\nRestarting without incrementing ien ({ien})...\\n")
                                ns = False
                                pairs = False
                                dfpd_output = False
                                # NO INPUT
                                # NO ien += 2
                                # NO continue  <-- stays in same ien iteration
                                break
                        
                        # If no valid candidates found, proceed to MC()
                        if np1 != candidate_np1 or np2 != candidate_np2:
                            print(f"No valid candidates found in 7-divisibility check. Proceeding to MC()...\\n")
                    # ===== END NEW CONDITION =====
"""

# ============================================================================
# ADDITION FOR SMALLER SECTION (around line 967-971)
# ============================================================================

SMALLER_ADDITION = """
                    # ===== NEW CONDITION: Check for 7-divisibility pattern (SMALLER) =====
                    # Mirror of BIGGER section but for F_F_fix("+", ...) branch
                    old_np1_minus_ien = abs(old_np1 - ien)  # Where old_np1 is the original np1 before division
                    
                    if old_np1_minus_ien % 7 == 0:
                        print(f"\\n{'='*70}")
                        print(f"7-DIVISIBILITY PATTERN DETECTED (SMALLER BRANCH)!")
                        print(f"old_np1 ({old_np1}) - ien ({ien}) = {old_np1_minus_ien} (divisible by 7)")
                        print(f"Attempting to validate candidates BEFORE MC()...")
                        print(f"{'='*70}\\n")
                        
                        # Try the alternative candidates that were generated
                        candidates_to_check = [(np1_new, np2_new)]  # From the F_F_fix attempt
                        
                        for candidate_np1, candidate_np2 in candidates_to_check:
                            check_np1 = divisible_from_PD(candidate_np1, PD, True)
                            check_np2 = divisible_from_PD(candidate_np2, PD, True)
                            
                            if check_np1 == False and check_np2 == False:
                                print(f"\\nBoth candidates are valid after divisibility check!")
                                print(f"np1 = {candidate_np1}, np2 = {candidate_np2}")
                                np1 = candidate_np1
                                np2 = candidate_np2
                                
                                if np1 not in PD:
                                    np(int(np1))
                                if np2 not in PD:
                                    np(int(np2))
                                
                                if ien != 2:
                                    ien_listing(ien, np1, np2)
                                
                                # CRITICAL: Don't increment ien, restart loop for same ien
                                print(f"\\nRestarting without incrementing ien ({ien})...\\n")
                                ns = False
                                pairs = False
                                dfpd_output = False
                                # NO INPUT
                                # NO ien += 2
                                # NO continue  <-- stays in same ien iteration
                                break
                        
                        # If no valid candidates found, proceed to MC()
                        if np1 != candidate_np1 or np2 != candidate_np2:
                            print(f"No valid candidates found in 7-divisibility check. Proceeding to MC()...\\n")
                    # ===== END NEW CONDITION (SMALLER) =====
"""

# ============================================================================
# SAFETY IMPROVEMENTS TO PREVENT INFINITE LOOPS
# ============================================================================

SAFETY_WRAPPER = """
# Add this at the top of the main loop (around line 200-210):

ien_retry_count = {}  # Track retries per ien

# Then wrap the entire ien loop with:

while ien < 10000:
    if ien not in ien_retry_count:
        ien_retry_count[ien] = 0
    
    # Rest of loop code...
    
    # At the end of loop, check retry count before incrementing:
    if ien_retry_count[ien] > 2:  # Max 3 attempts
        print(f"Max retries reached for ien {ien}. Moving forward...")
        ien += 2
        ien_retry_count[ien] = 0
    elif some_condition_wanted_to_retry:
        ien_retry_count[ien] += 1
        # Don't increment ien, loop continues
    else:
        ien += 2
        ien_retry_count[ien] = 0
"""

print(__doc__)
print("\nBIGGER SECTION FIX:")
print(BIGGER_ADDITION)
print("\n" + "="*70)
print("\nSMALLER SECTION FIX:")
print(SMALLER_ADDITION)
print("\n" + "="*70)
print("\nSAFETY IMPROVEMENTS:")
print(SAFETY_WRAPPER)
