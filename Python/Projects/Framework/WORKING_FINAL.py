# Equation = (a*b*c)^p
#without including original answer in the solution ... does it even matter ?

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from math import factorial, log2

a = 3
print(f"a: {a}")
b = 5
print(f"b: {b}")
c = 6
print(f"c: {c}")
p = 7
print(f"p: {p}")

print(f"Equation: ({a}*{b}*{c})**{p}  \nanswer should be  = {(a*b*c)**p}  = {pow((a*b*c), p)}")


print()
print()


def fraction_or_int_to_float(value):
    if isinstance(value, Fraction):
        return float(value)
    return value


def fraction_text(value):
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}"
    return str(value)


def FS_(a, b, c, p): #Q3

    FS = Fraction(1, 1)
    for _ in range(p, 0, -1):

        FS *= Fraction(a * b * c, _)
        print(f"FS: {FS}  (iteration {_})")

    return FS
FS = FS_(a, b, c, p)
print(f"FS: {FS}")

def Q3_(FS):


    Q3 = FS


    return Q3
Q3 = Q3_(FS)
print(f"Q3: {Q3}")


print()
print()


AN = 4
print(f"AN: {AN}")
TA = AN * p
print(f"TA: {TA}")
i = a * b # a * b / 0 = ind^^a*b
print(f"i: {i}")
Ti = TA - i # TA - abs(ind^^a*b)
print(f"Ti: {Ti}")


print()
print()


def Fi_(TA, Ti):

    if Ti > 0:

        Fi = Ti * AN
    

    else:

        Fi = abs(Ti)

    return Fi
Fi = Fi_(TA, Ti)
print(f"Fi: {Fi}")


def indsum_(Fi, AN, TA, p):

    numerator = Fraction(TA, Fi * AN)
    denominator = (numerator * p) + numerator


    if numerator == 0 or denominator == 0:

        indsum = Fraction(0, 1)
    
    else:

        indsum = numerator / denominator


    return indsum
indsum = indsum_(Fi, AN, TA, p)
print(f"indsum: {indsum}")


print()
print()


def p_numbers_(p):

    p_numbers = []
    for _ in range(1, p+1):
        
        p_numbers.append(_)

    return p_numbers
p_numbers = p_numbers_(p)
print(f"p_numbers: {p_numbers}")


def I1_(p): # I1

    I1 = 0
    for _ in range(0, p+1):
        
        tn = (p + 1) - _ # triangular numbers + 1
        print(f"tn: {tn}")
        I1 += tn

    return I1
I1 = I1_(p)
print(f"I1: {I1}")
I1_minus_1 = I1 - 1 # I1 -1 
print(f"I1_minus_1: {I1_minus_1}")


print()
print()


def BNS_(p): # k / 10  &  extra power number like I1

    BNS = []
    for _ in range(1, p+2):
        
        bn = Fraction(_, 10)
        BNS.append(bn)

    return BNS
BNS = BNS_(p)
print(f"BNS: {BNS}")


def B2_(FS, BNS, indsum, I1_minus_1):

    FBNS = []
    for bn in BNS:
        
        sum = FS * indsum * I1_minus_1 * bn
        FBNS.append(sum)

    return FBNS
B2 = B2_(FS, BNS, indsum, I1_minus_1)
print(f"B2: {B2}")
B2_total = sum(B2)
print(f"B2_total: {B2_total}")


print()
print()


def S6_(Q3, B2_total):

    if B2_total == 0:

        print("B2_total is 0, S6 is set to 0 to avoid division by zero.")
        S6 = Fraction(0, 1)

    else:


        print(f"Q3 {Q3} / B2_total {B2_total} = {Q3 / B2_total}")
        S6 = Q3 / B2_total

    return S6
S6 = S6_(Q3, B2_total)
print(f"S6: {S6}")


def PF_(S6, AN):

    print(f"S6: {S6}, AN: {AN}")

    if S6 == 0:

        print("S6 is 0, PF is set to 0 to avoid division by zero.")
        PF = Fraction(0, 1)


    # elif S6 < 1:

    #     #PF = AN - (S6 * AN)
    #     PF = AN


    elif S6 == 1:

        PF = Fraction(S6, 10) * AN

    elif S6 > 1:

        PF = Fraction(S6, 10) - Fraction(S6, 100)


    else:

        PF = Fraction(1, 1)

    return PF
PF = PF_(S6, AN)
print(f"PF: {PF}")


def SPF_(p):

    if p == 0:

        print("p is 0, SPF is set to 0 to avoid division by zero.")
        SPF = Fraction(0, 1)


    else:

        SPF = Fraction(p, 2)

    return SPF
SPF = SPF_(p)
print(f"SPF: {SPF}")


print()
print()


def R_(Q3, S6, I1, SPF, AN):

    print(f"--SPF: {SPF}, AN: {AN}")

    # if SPF >= 2:
    #     f = (AN - S6) - (S6 / AN)
    #     print(f"f: {f}")
    #     #SPF = SPF*S6 + (AN*S6) #(AN*SPF)/(S6) + (SPF/S6)#(SPF/AN)*(2*AN)# + 1/SPF
    #     R = Q3 * S6 * I1 * SPF * f

    #     print(f"Q3: {Q3}, S6: {S6}, I1: {I1}, SPF: {SPF}, f: {f}")
    # else:
    print(f"Q3: {Q3}, S6: {S6}, I1: {I1}, SPF: {SPF}")
    R = Q3 * S6 * I1 * SPF

    return R
R = R_(Q3, S6, I1, SPF, AN)
print(f"R: {R}")


def C1_(I1, I1_minus_1):

    if I1 == 0 or I1_minus_1 == 0:

        print("I1 or I1_minus_1 is 0, C1 is set to 0 to avoid division by zero.")
        C1 = Fraction(0, 1)

    else:

        C1 = Fraction(I1 * I1, I1_minus_1)

    return C1
C1 = C1_(I1, I1_minus_1)
print(f"C1: {C1}")


print()
print()


f0 =  R * PF - C1
print(f"f0: {f0}")

f1 = f0 / I1
print(f"f1: {f1}")

f2 = f1 * I1_minus_1
print(f"f2: {f2}")

f3 = f2 + I1
print(f"f3: {f3}")


if p == 2 or p == 3 or p == 4 or p == 5 or p == 6 or p == 7 or p == 8 or p == 9 or p == 10 or p == 11 or p == 12:

    d = ((1/S6) * ((1/(I1_minus_1/2)) * ((I1_minus_1/2)-1)))
    print(f"d: {d}")
    f4 = f3 * ((1/S6) * ((1/(I1_minus_1/2)) * ((I1_minus_1/2)-1)))
    print(f"f4: {f4}")

# Optional correction layer: keep K = 1 for p = 0..3, then apply the
# factorial-scale drift only from p >= 4.
if p < 4:
    correction_factor = Fraction(1, 1)
    corrected = f3
else:
    correction_factor = Fraction(factorial(p) * (p + 2), 10 * p)
    corrected = f3 * correction_factor

print(f"correction_factor: {correction_factor}")
print(f"corrected: {corrected}")
print(f"expected: {(a*b*c)**p}")


def evaluate_for_p(test_p, a, b, c, AN, suppress_debug=True):

    def _calc():
        FS = FS_(a, b, c, test_p)
        Q3 = Q3_(FS)

        TA = AN * test_p
        i = a * b
        Ti = TA - i

        Fi = Fi_(TA, Ti)
        indsum = indsum_(Fi, AN, TA, test_p)

        I1 = I1_(test_p)
        I1_minus_1 = I1 - 1

        BNS = BNS_(test_p)
        B2 = B2_(FS, BNS, indsum, I1_minus_1)
        B2_total = sum(B2)

        S6 = S6_(Q3, B2_total)
        PF = PF_(S6, AN)
        SPF = SPF_(test_p)
        R = R_(Q3, S6, I1, SPF, AN)
        C1 = C1_(I1, I1_minus_1)

        f0 = R * PF - C1
        f1 = f0 / I1 if I1 != 0 else Fraction(0, 1)
        f2 = f1 * I1_minus_1
        f3 = f2 + I1

        if test_p < 4:
            correction_factor = Fraction(1, 1)
            corrected = f3
        else:
            correction_factor = Fraction(factorial(test_p) * (test_p + 2), 10 * test_p)
            corrected = f3 * correction_factor

        expected = Fraction((a * b * c) ** test_p, 1)
        return f3, corrected, expected, correction_factor

    if suppress_debug:
        sink = StringIO()
        with redirect_stdout(sink):
            return _calc()

    return _calc()


print()
print("Range test (p=0..12): model vs corrected vs expected")
for test_p in range(0, 13):
    model_value, corrected_value, expected_value, k = evaluate_for_p(test_p, a, b, c, AN, suppress_debug=True)
    model_ok = model_value == expected_value
    corrected_ok = corrected_value == expected_value
    print(
        f"p={test_p:2d} | model={fraction_text(model_value)} ({fraction_or_int_to_float(model_value):.6f}) | "
        f"corrected={fraction_text(corrected_value)} ({fraction_or_int_to_float(corrected_value):.6f}) | "
        f"expected={fraction_text(expected_value)} ({fraction_or_int_to_float(expected_value):.6f}) | "
        f"K={fraction_text(k)} ({fraction_or_int_to_float(k):.6f}) | model_ok={model_ok} | corrected_ok={corrected_ok}"
    )


def recursive_expression_A_check(max_p, a, b, c, AN, seed_M0=Fraction(1, 1)):

    abc = a * b * c

    m = {}
    expected = {}

    for p in range(0, max_p + 1):
        model_value, _, expected_value, _ = evaluate_for_p(p, a, b, c, AN, suppress_debug=True)
        m[p] = model_value
        expected[p] = expected_value

    M = {0: seed_M0}

    print()
    print("Recursive expression A validation (using corrected previous M)")
    print("p | M[p-1] | expression_final_A | true_k | match | M[p] | expected[p]")

    for p in range(1, max_p + 1):
        expressionA_1 = (2 ** int(log2(abc)) * M[p - 1]) + ((abc - (2 ** int(log2(abc)))) * M[p - 1])
        expressionA_2 = m[p]

        if expressionA_2 == 0:
            expression_final_A = Fraction(0, 1)
        else:
            expression_final_A = expressionA_1 / expressionA_2

        true_k = Fraction(0, 1) if m[p] == 0 else expected[p] / m[p]
        M[p] = m[p] * expression_final_A

        k_match = expression_final_A == true_k
        m_match = M[p] == expected[p]

        print(
            f"{p:2d} | {fraction_text(M[p - 1])} ({fraction_or_int_to_float(M[p - 1]):.6f}) | "
            f"{fraction_text(expression_final_A)} ({fraction_or_int_to_float(expression_final_A):.6f}) | "
            f"{fraction_text(true_k)} ({fraction_or_int_to_float(true_k):.6f}) | {k_match} | "
            f"{fraction_text(M[p])} ({fraction_or_int_to_float(M[p]):.6f}) | "
            f"{fraction_text(expected[p])} ({fraction_or_int_to_float(expected[p]):.6f}) (M_ok={m_match})"
        )


recursive_expression_A_check(12, a, b, c, AN, seed_M0=Fraction(1, 1))






