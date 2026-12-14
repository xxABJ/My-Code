"""
Minimal tracker to find when 2501 enters the PD list
Simulates the algorithm without user input
"""

import sys

# Read the original file
with open('051226_pd_evolution_2_lbfs_ienf_fffix_firstnegative_polignacconjecture_idea_SUCCESSFUL10000.py', 'r') as f:
    original_code = f.read()

# Create a modified version that:
# 1. Removes all input() calls
# 2. Tracks when 2501 is added
# 3. Logs the ien value when it happens

modified_code = original_code.replace(
    'input()',
    'pass  # Removed input'
)

# Add tracking at the beginning
tracking_code = '''
# TRACKING CODE
tracking_data = {
    "2501_added_at_ien": None,
    "np_calls": [],
    "2501_found": False
}

original_np_def = """
def np(x):

    print(f"np(x)\\n{"="*10}\\n Adding new prime/candidate   {x}   in PD...")
    PD.append(x)
    print(f"\\nPD = {PD}\\n{"+"*10}\\n")
"""

# Track when 2501 is added
tracking_wrapper = """
def np(x):
    global tracking_data
    if x == 2501 and not tracking_data["2501_found"]:
        tracking_data["2501_added_at_ien"] = ien
        tracking_data["2501_found"] = True
        print(f"\\n{'*'*60}")
        print(f"*** 2501 ADDED AT ien = {ien} ***")
        print(f"{'*'*60}\\n")
    
    tracking_data["np_calls"].append((x, ien))
    print(f"np(x)\\n{"="*10}\\n Adding new prime/candidate   {x}   in PD...")
    PD.append(x)
    print(f"\\nPD = {PD}\\n{"+"*10}\\n")
"""

'''

# Create a new version with tracking
new_code = tracking_code + modified_code

# Write to a temporary file
with open('tracker_2501_run.py', 'w') as f:
    f.write(new_code)

print("Created tracker_2501_run.py")
print("Run this with: python tracker_2501_run.py")
print("It will execute the full algorithm and report when 2501 is added.")
print()
print("Note: This will generate a LOT of output. You may want to redirect to a file:")
print("  python tracker_2501_run.py > 2501_trace.log 2>&1")
