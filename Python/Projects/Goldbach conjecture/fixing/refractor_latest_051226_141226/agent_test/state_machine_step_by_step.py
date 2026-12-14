"""
Step-by-step version of the Goldbach state machine.

This file is deliberately written as one visible pathway instead of as a
collection of general-purpose abstractions.
"""


PD = []
IEN_notskipped = []
IEN_skipped = []

IEN_LIMIT = 10_000
ien = 4
candidate = 2

state = "START"


def start_machine():
    global state

    print("\n=== START MACHINE ===")

    PD.append(2)
    print("The exceptional number 2 is certified and added to PD.")
    print(f"PD = {PD}")

    state = "NEXT_CANDIDATE"


def next_candidate():
    global candidate, state

    candidate += 1
    print(f"\n=== NEXT CANDIDATE: {candidate} ===")
    state = "CHECK_CANDIDATE"


def check_candidate():
    global state

    if candidate < 2:
        print(f"{candidate} cannot be a prime.")
        state = "ADVANCE_CANDIDATE"
        return

    if candidate != 2 and candidate % 2 == 0:
        print(f"{candidate} is even, so it is not a new prime.")
        state = "ADVANCE_CANDIDATE"
        return

    print(f"Checking {candidate} using only the evolved PD list.")

    for prime in PD:
        if prime * prime > candidate:
            break

        print(f"Does {prime} divide {candidate}?")

        if candidate % prime == 0:
            print(f"YES: {candidate} % {prime} = 0")
            print(f"{candidate} is rejected.")
            state = "ADVANCE_CANDIDATE"
            return

        print(f"NO: {candidate} % {prime} = {candidate % prime}")

    PD.append(candidate)
    print(f"No known prime divides {candidate}.")
    print(f"{candidate} is certified by the current machine and added to PD.")
    print(f"PD = {PD}")
    state = "ADVANCE_CANDIDATE"


def advance_candidate():
    global state

    if candidate >= ien:
        print(f"\nPD is ready for IEN = {ien}.")
        state = "CHECK_GOLDBACH_PAIR"
    else:
        state = "NEXT_CANDIDATE"


def check_goldbach_pair():
    global state

    print(f"\n=== CHECK GOLDBACH PAIR FOR IEN {ien} ===")

    for np1 in PD:
        if np1 > ien // 2:
            break

        np2 = ien - np1
        print(f"Trying ({np1}, {np2})")

        if np2 in PD:
            print(f"SUCCESS: {np1} + {np2} = {ien}")
            IEN_notskipped.append((ien, np1, np2))
            state = "NEXT_IEN"
            return

    print(f"No pair is available for {ien}.")
    IEN_skipped.append(ien)
    state = "STOP"


def next_ien():
    global ien, state

    ien += 2

    if ien > IEN_LIMIT:
        print("\nThe chosen limit was reached.")
        state = "FINISH"
        return

    print(f"\n=== NEXT IEN: {ien} ===")
    state = "NEXT_CANDIDATE"


def finish():
    print("\n=== FINAL RESULT ===")
    print(f"Primes generated: {len(PD)}")
    print(f"Goldbach pairs found: {len(IEN_notskipped)}")
    print(f"Skipped IEN values: {IEN_skipped}")
    print(f"Final PD = {PD}")


def run():
    while True:
        if state == "START":
            start_machine()

        elif state == "NEXT_CANDIDATE":
            next_candidate()

        elif state == "CHECK_CANDIDATE":
            check_candidate()

        elif state == "ADVANCE_CANDIDATE":
            advance_candidate()

        elif state == "CHECK_GOLDBACH_PAIR":
            check_goldbach_pair()

        elif state == "NEXT_IEN":
            next_ien()

        elif state == "STOP":
            print(f"\nThe machine stopped at unresolved IEN {ien}.")
            break

        elif state == "FINISH":
            finish()
            break

        else:
            raise RuntimeError(f"Unknown state: {state}")


if __name__ == "__main__":
    run()
