"""
Create instrumented version to track when 2501 is added
"""

# Read the original file
with open('051226_pd_evolution_2_lbfs_ienf_fffix_firstnegative_polignacconjecture_idea_SUCCESSFUL10000.py', 'r') as f:
    code = f.read()

# Remove all input() calls to allow auto-execution
code = code.replace('input()', 'pass  # REMOVED INPUT FOR TRACKING')

# Find and replace the np function definition
# Looking for the exact function as defined in the original

old_np_func = """def np(x):

        print(f"np(x)\\n{"="*10}\\n Adding new prime/candidate   {x}   in PD...")
        PD.append(x)
        print(f"\\nPD = {PD}\\n{"+"*10}\\n")"""

new_np_func = """def np(x):
        global ien, _2501_ien
        
        print(f"np(x)\\n{"="*10}\\n Adding new prime/candidate   {x}   in PD...")
        
        # TRACKING: When is 2501 added?
        if x == 2501:
            if _2501_ien is None:
                _2501_ien = ien
                with open('2501_found.txt', 'w') as log:
                    log.write(f"2501 was added at ien = {ien}\\n")
                    log.write(f"PD length at that point: {len(PD)}\\n")
                    log.write(f"First 50 items in PD: {PD[:50]}\\n")
                print(f"\\n{'*'*70}")
                print(f"*** 2501 ADDED AT ien = {ien} ***")
                print(f"{'*'*70}\\n")
        
        PD.append(x)
        print(f"\\nPD = {PD}\\n{"+"*10}\\n")"""

# Replace the function
code = code.replace(old_np_func, new_np_func)

# Add tracking variable at the top of the script
tracking_init = """
# ===== TRACKING VARIABLES =====
_2501_ien = None  # Will store when 2501 is added
# ==============================
"""

# Insert after the imports/comments
lines = code.split('\n')
# Find where to insert (after initial comments)
insert_pos = 0
for i, line in enumerate(lines):
    if line.startswith('def ') or line.startswith('PD = '):
        insert_pos = i
        break

if insert_pos > 0:
    lines.insert(insert_pos, tracking_init)
    code = '\n'.join(lines)

# Write the instrumented version
with open('tracker_2501_auto.py', 'w') as f:
    f.write(code)

print("Created tracker_2501_auto.py")
print("Run it with: python tracker_2501_auto.py")
print("It will create 2501_found.txt when 2501 is added")
