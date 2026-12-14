# EXACT CODE TO ADD - Copy-Paste Ready

## Addition 1: At the top of your while loop (around line 200)
Add this variable initialization:

```python
# Track retry attempts per ien to prevent infinite loops
ien_retry_count = {}
ien_should_retry = False
```

---

## Addition 2: BIGGER section (insert after line 688, before MC() call)

Replace this section:
```python
                    else:
                        print(f"new_np2_b ({new_np2_b}) is divisible by {new_np2_b_check} in PD.\n")
                        print(f"Therefore new_np2_b ({new_np2_b}) is not a prime number.\n")
                        print(f"Recalculating np1 and np2 with MC ...\n")


                    # maybe np2 is used too later
                    mc_bool, mc_np1_np2 = MC(PD, np1, ien)
```

With this:
```python
                    else:
                        print(f"new_np2_b ({new_np2_b}) is divisible by {new_np2_b_check} in PD.\n")
                        print(f"Therefore new_np2_b ({new_np2_b}) is not a prime number.\n")
                        print(f"Recalculating np1 and np2 with MC ...\n")

                        # ===== NEW: Check for 7-divisibility pattern (BIGGER) =====
                        old_np1_value = np1  # Store original before we continue
                        old_np1_minus_ien = abs(old_np1_value - ien)
                        
                        if old_np1_minus_ien % 7 == 0:
                            print(f"\n{'='*70}")
                            print(f"7-DIVISIBILITY PATTERN DETECTED (BIGGER)!")
                            print(f"old_np1 ({old_np1_value}) - ien ({ien}) = {old_np1_minus_ien} (divisible by 7)")
                            print(f"Validating candidates before MC()...")
                            print(f"{'='*70}\n")
                            
                            # Verify np1_new and np2_new
                            check_np1_new = divisible_from_PD(np1_new, PD, True)
                            check_np2_new = divisible_from_PD(np2_new, PD, True)
                            
                            if check_np1_new == False and check_np2_new == False:
                                print(f"\nBoth candidates validated!")
                                print(f"np1 = {np1_new}, np2 = {np2_new}\n")
                                np1 = np1_new
                                np2 = np2_new
                                
                                if np1 not in PD:
                                    np(int(np1))
                                if np2 not in PD:
                                    np(int(np2))
                                
                                if ien != 2:
                                    ien_listing(ien, np1, np2)
                                
                                ns = False
                                pairs = False
                                dfpd_output = False
                                
                                # RETRY SAME ien WITHOUT INCREMENTING
                                ien_retry_count[ien] = ien_retry_count.get(ien, 0) + 1
                                if ien_retry_count[ien] >= 3:
                                    ien += 2
                                    ien_retry_count[ien] = 0
                                # else: loop continues without ien += 2
                                
                                input()
                                continue  # Go back to top of while loop
                            else:
                                print(f"Candidates failed validation. Proceeding to MC()...\n")
                        # ===== END NEW CONDITION (BIGGER) =====

                    # maybe np2 is used too later
                    mc_bool, mc_np1_np2 = MC(PD, np1, ien)
```

---

## Addition 3: SMALLER section (insert after line 971, before MC() call)

Replace this section:
```python
                    else:
                        print(f"new_np2_b ({new_np2_b}) is divisible by {new_np2_b_check} in PD.\n")
                        print(f"Therefore new_np2_b ({new_np2_b}) is not a prime number.\n")
                        print(f"Recalculating np1 and np2 with MC ...\n")



                    # maybe np2 is used too later
                    mc_bool, mc_np1_np2 = MC(PD, np1, ien)
```

With this:
```python
                    else:
                        print(f"new_np2_b ({new_np2_b}) is divisible by {new_np2_b_check} in PD.\n")
                        print(f"Therefore new_np2_b ({new_np2_b}) is not a prime number.\n")
                        print(f"Recalculating np1 and np2 with MC ...\n")

                        # ===== NEW: Check for 7-divisibility pattern (SMALLER) =====
                        old_np1_value = np1  # Store original before we continue
                        old_np1_minus_ien = abs(old_np1_value - ien)
                        
                        if old_np1_minus_ien % 7 == 0:
                            print(f"\n{'='*70}")
                            print(f"7-DIVISIBILITY PATTERN DETECTED (SMALLER)!")
                            print(f"old_np1 ({old_np1_value}) - ien ({ien}) = {old_np1_minus_ien} (divisible by 7)")
                            print(f"Validating candidates before MC()...")
                            print(f"{'='*70}\n")
                            
                            # Verify np1_new and np2_new
                            check_np1_new = divisible_from_PD(np1_new, PD, True)
                            check_np2_new = divisible_from_PD(np2_new, PD, True)
                            
                            if check_np1_new == False and check_np2_new == False:
                                print(f"\nBoth candidates validated!")
                                print(f"np1 = {np1_new}, np2 = {np2_new}\n")
                                np1 = np1_new
                                np2 = np2_new
                                
                                if np1 not in PD:
                                    np(int(np1))
                                if np2 not in PD:
                                    np(int(np2))
                                
                                if ien != 2:
                                    ien_listing(ien, np1, np2)
                                
                                ns = False
                                pairs = False
                                dfpd_output = False
                                
                                # RETRY SAME ien WITHOUT INCREMENTING
                                ien_retry_count[ien] = ien_retry_count.get(ien, 0) + 1
                                if ien_retry_count[ien] >= 3:
                                    ien += 2
                                    ien_retry_count[ien] = 0
                                # else: loop continues without ien += 2
                                
                                input()
                                continue  # Go back to top of while loop
                            else:
                                print(f"Candidates failed validation. Proceeding to MC()...\n")
                        # ===== END NEW CONDITION (SMALLER) =====



                    # maybe np2 is used too later
                    mc_bool, mc_np1_np2 = MC(PD, np1, ien)
```

---

## Key Points

1. **Variable initialization** at top ensures retry counter exists
2. **Both BIGGER and SMALLER sections** get the same logic (they're mirror paths)
3. **Retry counter safety** limits retries to 3 per ien
4. **Validation is thorough** - both np1 and np2 must pass
5. **Continue without incrementing** only if retries not exceeded
6. **Input() statement preserved** to match your existing flow

---

## Testing After Implementation

After adding these changes:
1. Run with the same 10000 iterations
2. Look for output lines with: "7-DIVISIBILITY PATTERN DETECTED"
3. Count how many times the check triggers
4. Verify final PD list doesn't contain the 29 composites
5. Run the validation script from before to confirm all numbers are prime

