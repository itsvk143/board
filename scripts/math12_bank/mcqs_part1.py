"""Class 12 Maths (041) MCQs Part 1: Relations & Functions, ITF, Matrices, Determinants (~260 items)."""

import math
from fractions import Fraction
from .math_helpers import M_REL, M_ITF, M_MAT, M_DET, mcq


def _uniq_opts(correct_str, candidates):
    opts = [correct_str]
    for c in candidates:
        s = str(c)
        if s not in opts:
            opts.append(s)
        if len(opts) == 4:
            break
    while len(opts) < 4:
        opts.append(f"{correct_str} (alt {len(opts)})")
    return opts, 0


def build_math_mcqs_part1():
    items = []

    # --- 1. RELATIONS AND FUNCTIONS (~60 MCQs) ---
    rel_conceptual = [
        ("Let A = {1, 2, 3}. How many equivalence relations can be defined on set A?", M_REL,
         ["5", "3", "6", "9"], 0, "Bell number B_3 = 5 equivalence relations on a 3-element set."),
        ("How many reflexive relations can be defined on a set A having n = 3 elements?", M_REL,
         ["2^6 = 64", "2^9 = 512", "2^3 = 8", "3^2 = 9"], 0, "Number of reflexive relations = 2^(n(n-1)) = 2^(3×2) = 64."),
        ("How many symmetric relations can be defined on a set A having n = 3 elements?", M_REL,
         ["2^6 = 64", "2^3 = 8", "2^9 = 512", "2^4 = 16"], 0, "Number of symmetric relations = 2^(n(n+1)/2) = 2^6 = 64."),
        ("The relation R on {1, 2, 3} given by R = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 3)} is:", M_REL,
         ["Reflexive only", "Reflexive and symmetric", "Reflexive and transitive", "An equivalence relation"], 0,
         "Contains (a,a) so reflexive; lacks (2,1) so not symmetric; lacks (1,3) so not transitive."),
        ("The relation R on {1, 2, 3} given by R = {(1, 2), (2, 1)} is:", M_REL,
         ["Symmetric only", "Reflexive and symmetric", "Transitive only", "Equivalence"], 0,
         "Lacks (1,1) so neither reflexive nor transitive ((1,2),(2,1) ∈ R but (1,1) ∉ R)."),
        ("Let R be the relation on Z defined by aRb iff a - b is an even integer. Then R is:", M_REL,
         ["An equivalence relation", "Reflexive and symmetric, not transitive", "Symmetric and transitive, not reflexive", "Only reflexive"], 0,
         "a-a=0 (even); a-b even => b-a even; a-b and b-c even => a-c even."),
        ("The number of one-one (injective) functions from a set A with 3 elements to a set B with 4 elements is:", M_REL,
         ["24", "12", "64", "81"], 0, "P(4, 3) = 4 × 3 × 2 = 24."),
        ("The number of onto (surjective) functions from a set A with 4 elements to a set B with 2 elements is:", M_REL,
         ["14", "16", "8", "12"], 0, "2^4 - 2 = 16 - 2 = 14."),
        ("The number of bijective functions from set A = {1, 2, 3, 4} onto itself is:", M_REL,
         ["24", "16", "256", "4"], 0, "4! = 24 bijections."),
        ("If set A has 4 elements and set B has 3 elements, how many one-one functions exist from A to B?", M_REL,
         ["0", "24", "64", "81"], 0, "Since n(A) > n(B), no injective function can exist from A to B."),
        ("Let f: R → R be defined by f(x) = x^2. Then f is:", M_REL,
         ["Neither one-one nor onto", "One-one but not onto", "Onto but not one-one", "Bijective"], 0,
         "f(-1) = f(1) = 1 (not one-one); negative reals have no pre-image (not onto)."),
        ("Let f: N → N be defined by f(x) = 2x. Then f is:", M_REL,
         ["One-one but not onto", "Onto but not one-one", "Bijective", "Neither one-one nor onto"], 0,
         "Distinct x give distinct 2x (one-one), but odd natural numbers have no pre-image (not onto)."),
        ("Let f: R → R be defined by f(x) = 3x - 5. Then f is:", M_REL,
         ["Bijective (both one-one and onto)", "One-one only", "Onto only", "Neither one-one nor onto"], 0,
         "Linear function with non-zero slope on R is always bijective."),
        ("Let f: R → R be the modulus function f(x) = |x|. Then f is:", M_REL,
         ["Neither one-one nor onto", "One-one and onto", "One-one only", "Onto only"], 0,
         "f(-2) = f(2) = 2 and range is [0, ∞) ≠ R."),
        ("Let f: R → R be the greatest integer function f(x) = [x]. Then f is:", M_REL,
         ["Neither one-one nor onto", "One-one only", "Onto only", "Bijective"], 0,
         "f(1.2) = f(1.8) = 1 and non-integers are not in range."),
        ("The relation R on the set of all lines in a plane defined by l1 R l2 iff l1 ⊥ l2 is:", M_REL,
         ["Symmetric, but neither reflexive nor transitive", "Reflexive and symmetric", "Equivalence relation", "Transitive only"], 0,
         "No line is perpendicular to itself; l1⊥l2 => l2⊥l1; l1⊥l2 and l2⊥l3 => l1 || l3."),
        ("The relation R on R defined by R = {(a, b) : a <= b} is:", M_REL,
         ["Reflexive and transitive, but not symmetric", "Reflexive and symmetric", "Equivalence relation", "Symmetric and transitive"], 0,
         "a <= a (reflexive); a<=b, b<=c => a<=c (transitive); 1<=2 but 2≰1 (not symmetric)."),
        ("The relation R on R defined by R = {(a, b) : a <= b^2} is:", M_REL,
         ["Neither reflexive, nor symmetric, nor transitive", "Reflexive only", "Symmetric only", "Transitive only"], 0,
         "1/2 > (1/2)^2 (not reflexive); 1<=2^2 but 2>1^2 (not symmetric); (3,2) and (2, 1.5) ∈ R but 3 > 1.5^2 (not transitive)."),
        ("Let f: [0, ∞) → [0, ∞) be defined by f(x) = x^2. Then f is:", M_REL,
         ["Bijective", "One-one but not onto", "Onto but not one-one", "Neither one-one nor onto"], 0,
         "Restricted to non-negative reals, every y >= 0 has a unique pre-image sqrt(y) >= 0."),
        ("The maximum number of equivalence relations on a set A = {a, b} is:", M_REL,
         ["2", "4", "1", "3"], 0, "Bell number B_2 = 2: identity relation and universal relation A×A."),
        ("Let R = {(a, b) : a = b - 2, b > 6} on N. Which pair belongs to R?", M_REL,
         ["(6, 8)", "(2, 4)", "(3, 8)", "(8, 7)"], 0, "b = 8 > 6 and a = 8 - 2 = 6."),
        ("The signum function f: R → R, f(x) = 1 (x>0), 0 (x=0), -1 (x<0) is:", M_REL,
         ["Many-one and into", "One-one and into", "Many-one and onto", "One-one and onto"], 0,
         "All x>0 map to 1 (many-one) and range is {-1, 0, 1} ≠ R (into)."),
    ]
    for q, ch, opts, idx, sol in rel_conceptual:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized Relations & Functions (38 items)
    for n in [2, 3, 4, 5, 6]:
        # Number of relations on A with n elements
        ans = f"2^{n*n}"
        opts, idx = _uniq_opts(ans, [f"2^{n}", f"2^{n*(n-1)}", f"{n}^2"])
        items.append(mcq(f"The total number of relations that can be defined on a finite set A having {n} elements is:", M_REL, opts, idx, f"Number of subsets of A×A = 2^({n}×{n}) = 2^{n*n}."))
        # Number of reflexive relations for n >= 4
        if n >= 4:
            ans_r = f"2^{n*(n-1)}"
            opts_r, idx_r = _uniq_opts(ans_r, [f"2^{n*n}", f"2^{n*(n+1)//2}", f"2^{n}"])
            items.append(mcq(f"How many reflexive relations exist on a set A containing {n} elements?", M_REL, opts_r, idx_r, f"All {n} diagonal pairs fixed; remaining {n*(n-1)} pairs freely chosen -> 2^{n*(n-1)}."))

    for a in range(1, 10):
        for b in [2, 3, 4]:
            if len(items) >= 60:
                break
            # Number of functions from A (size a) to B (size b)
            val = b ** a
            opts, idx = _uniq_opts(str(val), [str(a ** b), str(a * b), str(val + b)])
            items.append(mcq(f"Let set A have {a} elements and set B have {b} elements. How many total functions exist from A to B?", M_REL, opts, idx, f"Each of {a} elements in A has {b} choices in B -> {b}^{a} = {val}."))

    # --- 2. INVERSE TRIGONOMETRIC FUNCTIONS (~55 MCQs) ---
    itf_exact = [
        ("The principal value branch of sin^-1(x) is:", M_ITF,
         ["[-π/2, π/2]", "(0, π)", "[0, π]", "(-π/2, π/2)"], 0, "Standard principal range of arcsin(x)."),
        ("The principal value branch of cos^-1(x) is:", M_ITF,
         ["[0, π]", "[-π/2, π/2]", "(0, π)", "[-π, π]"], 0, "Standard principal range of arccos(x)."),
        ("The principal value branch of tan^-1(x) is:", M_ITF,
         ["(-π/2, π/2)", "[-π/2, π/2]", "[0, π]", "(0, π)"], 0, "Open interval (-π/2, π/2) for arctan(x)."),
        ("The principal value branch of cot^-1(x) is:", M_ITF,
         ["(0, π)", "[0, π]", "(-π/2, π/2)", "[-π/2, π/2] - {0}"], 0, "Open interval (0, π) for arccot(x)."),
        ("The principal value branch of sec^-1(x) is:", M_ITF,
         ["[0, π] - {π/2}", "[-π/2, π/2] - {0}", "[0, π]", "(-π/2, π/2)"], 0, "Excludes π/2 where cos = 0."),
        ("The principal value branch of cosec^-1(x) is:", M_ITF,
         ["[-π/2, π/2] - {0}", "[0, π] - {π/2}", "(-π/2, π/2)", "[0, π]"], 0, "Excludes 0 where sin = 0."),
        ("The domain of the function f(x) = sin^-1(2x - 3) is:", M_ITF,
         ["[1, 2]", "[-1, 1]", "[0, 1]", "[1, 3]"], 0, "-1 <= 2x - 3 <= 1 => 2 <= 2x <= 4 => 1 <= x <= 2."),
        ("The domain of the function f(x) = cos^-1(2x - 1) is:", M_ITF,
         ["[0, 1]", "[-1, 1]", "[0, 2]", "[-1/2, 1/2]"], 0, "-1 <= 2x - 1 <= 1 => 0 <= 2x <= 2 => 0 <= x <= 1."),
        ("What is the principal value of sin^-1(-1/2)?", M_ITF,
         ["-π/6", "π/6", "5π/6", "-π/3"], 0, "sin(-π/6) = -1/2 and -π/6 ∈ [-π/2, π/2]."),
        ("What is the principal value of cos^-1(-1/2)?", M_ITF,
         ["2π/3", "-π/3", "π/3", "5π/6"], 0, "cos(2π/3) = -1/2 and 2π/3 ∈ [0, π]."),
        ("What is the principal value of cos^-1(-1/√2)?", M_ITF,
         ["3π/4", "-π/4", "π/4", "5π/4"], 0, "cos(3π/4) = -1/√2 ∈ [0, π]."),
        ("What is the principal value of tan^-1(-√3)?", M_ITF,
         ["-π/3", "2π/3", "π/3", "-π/6"], 0, "tan(-π/3) = -√3 ∈ (-π/2, π/2)."),
        ("What is the principal value of cot^-1(-√3)?", M_ITF,
         ["5π/6", "-π/6", "π/6", "2π/3"], 0, "cot(5π/6) = -√3 ∈ (0, π)."),
        ("What is the principal value of cosec^-1(-√2)?", M_ITF,
         ["-π/4", "3π/4", "π/4", "-3π/4"], 0, "cosec(-π/4) = -√2 ∈ [-π/2, π/2] - {0}."),
        ("What is the principal value of sec^-1(-2)?", M_ITF,
         ["2π/3", "-π/3", "π/3", "4π/3"], 0, "sec(2π/3) = -2 ∈ [0, π] - {π/2}."),
        ("What is the value of sin^-1(sin(2π/3))?", M_ITF,
         ["π/3", "2π/3", "-π/3", "5π/6"], 0, "sin(2π/3) = sin(π - π/3) = sin(π/3), and π/3 ∈ [-π/2, π/2]."),
        ("What is the value of sin^-1(sin(3π/5))?", M_ITF,
         ["2π/5", "3π/5", "-2π/5", "π/5"], 0, "sin(3π/5) = sin(π - 2π/5) = sin(2π/5), and 2π/5 ∈ [-π/2, π/2]."),
        ("What is the value of cos^-1(cos(7π/6))?", M_ITF,
         ["5π/6", "7π/6", "π/6", "-π/6"], 0, "cos(7π/6) = cos(2π - 5π/6) = cos(5π/6) ∈ [0, π]."),
        ("What is the value of cos^-1(cos(13π/6))?", M_ITF,
         ["π/6", "13π/6", "5π/6", "7π/6"], 0, "13π/6 = 2π + π/6 => cos(π/6), and π/6 ∈ [0, π]."),
        ("What is the value of tan^-1(tan(3π/4))?", M_ITF,
         ["-π/4", "3π/4", "π/4", "5π/4"], 0, "tan(3π/4) = tan(π - π/4) = tan(-π/4), and -π/4 ∈ (-π/2, π/2)."),
        ("What is the value of tan^-1(tan(7π/6))?", M_ITF,
         ["π/6", "7π/6", "-π/6", "5π/6"], 0, "tan(7π/6) = tan(π + π/6) = tan(π/6) ∈ (-π/2, π/2)."),
        ("If sin^-1(x) = y, then:", M_ITF,
         ["-π/2 <= y <= π/2", "0 <= y <= π", "-π/2 < y < π/2", "0 < y < π"], 0, "Closed interval [-π/2, π/2]."),
        ("What is the value of tan^-1(√3) - sec^-1(-2)?", M_ITF,
         ["-π/3", "π/3", "π", "2π/3"], 0, "π/3 - 2π/3 = -π/3."),
        ("What is the value of tan^-1(1) + cos^-1(-1/2) + sin^-1(-1/2)?", M_ITF,
         ["3π/4", "π/2", "5π/4", "π/4"], 0, "π/4 + 2π/3 - π/6 = π/4 + π/2 = 3π/4."),
        ("What is the value of cos^-1(1/2) + 2 sin^-1(1/2)?", M_ITF,
         ["2π/3", "π/3", "π/2", "π"], 0, "π/3 + 2(π/6) = 2π/3."),
        ("If sin^-1(x) + sin^-1(y) = π/2, then cos^-1(x) + cos^-1(y) equals:", M_ITF,
         ["π/2", "π", "0", "3π/2"], 0, "(π/2 - sin^-1 x) + (π/2 - sin^-1 y) = π - π/2 = π/2."),
        ("If cos^-1(x) + cos^-1(y) + cos^-1(z) = 3π, then xy + yz + zx equals:", M_ITF,
         ["3", "-3", "0", "1"], 0, "Each arccos = π => x = y = z = -1 => xy + yz + zx = 1 + 1 + 1 = 3."),
        ("If sin^-1(x) + sin^-1(y) + sin^-1(z) = 3π/2, then x + y + z equals:", M_ITF,
         ["3", "0", "-3", "1"], 0, "Each arcsin = π/2 => x = y = z = 1 => x + y + z = 3."),
        ("What is the simplest form of tan^-1(cos x / (1 - sin x)) for x ∈ (-π/2, π/2)?", M_ITF,
         ["π/4 + x/2", "π/4 - x/2", "π/2 - x", "x/2"], 0, "cos x/(1 - sin x) = tan(π/4 + x/2)."),
        ("What is the value of sin(π/3 - sin^-1(-1/2))?", M_ITF,
         ["1", "1/2", "√3/2", "0"], 0, "sin(π/3 - (-π/6)) = sin(π/2) = 1."),
        ("What is the value of cot(tan^-1(a) + cot^-1(a))?", M_ITF,
         ["0", "1", "a", "1/a"], 0, "tan^-1(a) + cot^-1(a) = π/2 => cot(π/2) = 0."),
        ("If sin(sin^-1(1/5) + cos^-1(x)) = 1, then x is equal to:", M_ITF,
         ["1/5", "4/5", "√24/5", "0"], 0, "sin^-1(1/5) + cos^-1(x) = π/2 => x = 1/5."),
    ]
    for q, ch, opts, idx, sol in itf_exact:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized ITF identities: sin(cos^-1(p/q)) or tan(sin^-1(p/q)) using Pythagorean triples!
    triples = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (9, 40, 41), (12, 35, 37)]
    for a, b, c in triples:
        # sin(cos^-1(a/c)) = b/c
        opts1, idx1 = _uniq_opts(f"{b}/{c}", [f"{a}/{c}", f"{a}/{b}", f"{b}/{a}"])
        items.append(mcq(f"What is the exact value of sin(cos^-1({a}/{c}))?", M_ITF, opts1, idx1, f"Let cos θ = {a}/{c}; then sin θ = √(1 - {a}^2/{c}^2) = {b}/{c}."))
        # cos(sin^-1(a/c)) = b/c
        opts2, idx2 = _uniq_opts(f"{b}/{c}", [f"{a}/{c}", f"{c}/{b}", f"{a}/{b}"])
        items.append(mcq(f"What is the exact value of cos(sin^-1({a}/{c}))?", M_ITF, opts2, idx2, f"Let sin θ = {a}/{c}; then cos θ = √(1 - {a}^2/{c}^2) = {b}/{c}."))
        # tan(sin^-1(a/c)) = a/b
        opts3, idx3 = _uniq_opts(f"{a}/{b}", [f"{b}/{a}", f"{a}/{c}", f"{b}/{c}"])
        items.append(mcq(f"What is the exact value of tan(sin^-1({a}/{c}))?", M_ITF, opts3, idx3, f"Opposite = {a}, Hypotenuse = {c} => Adjacent = {b}, so tan θ = {a}/{b}."))
        # sec(tan^-1(a/b)) = c/b
        opts4, idx4 = _uniq_opts(f"{c}/{b}", [f"{c}/{a}", f"{b}/{c}", f"{a}/{c}"])
        items.append(mcq(f"What is the exact value of sec(tan^-1({a}/{b}))?", M_ITF, opts4, idx4, f"sec θ = √(1 + ({a}/{b})^2) = {c}/{b}."))

    # --- 3. MATRICES (~75 MCQs) ---
    mat_conceptual = [
        ("If a matrix has 18 elements, what are the possible orders it can have?", M_MAT,
         ["6 orders: 1×18, 18×1, 2×9, 9×2, 3×6, 6×3", "4 orders: 1×18, 18×1, 3×6, 6×3", "2 orders: 3×6, 6×3", "8 orders"], 0, "Factor pairs of 18."),
        ("The number of all possible matrices of order 3 × 3 with each entry 0 or 1 is:", M_MAT,
         ["512", "18", "81", "27"], 0, "2^9 = 512."),
        ("The number of all possible matrices of order 2 × 2 with each entry 1, 2, or 3 is:", M_MAT,
         ["81", "12", "64", "16"], 0, "3^4 = 81."),
        ("If A is a square matrix such that A^2 = A, then (I + A)^3 - 7A is equal to:", M_MAT,
         ["I", "A", "I - A", "3A"], 0, "(I + A)^3 - 7A = I + 3A + 3A^2 + A^3 - 7A = I + 3A + 3A + A - 7A = I."),
        ("If A is a skew-symmetric matrix of odd order, then |A| (determinant of A) is always equal to:", M_MAT,
         ["0", "1", "-1", "Trace(A)"], 0, "|A| = |A'| = |-A| = (-1)^n |A| = -|A| for odd n => |A| = 0."),
        ("If A is both symmetric and skew-symmetric matrix, then A is:", M_MAT,
         ["A zero (null) matrix", "An identity matrix", "A diagonal matrix with non-zero entries", "A scalar matrix"], 0, "A' = A and A' = -A => A = -A => 2A = O => A = O."),
        ("For any square matrix A with real number entries, A + A' is always:", M_MAT,
         ["A symmetric matrix", "A skew-symmetric matrix", "A diagonal matrix", "An identity matrix"], 0, "(A + A')' = A' + A = A + A'."),
        ("For any square matrix A with real number entries, A - A' is always:", M_MAT,
         ["A skew-symmetric matrix", "A symmetric matrix", "A zero matrix", "A scalar matrix"], 0, "(A - A')' = A' - A = -(A - A')."),
        ("If A and B are symmetric matrices of the same order, then AB - BA is:", M_MAT,
         ["A skew-symmetric matrix", "A symmetric matrix", "A zero matrix", "An identity matrix"], 0, "(AB - BA)' = B'A' - A'B' = BA - AB = -(AB - BA)."),
        ("If A and B are square matrices of the same order, then (AB)' is equal to:", M_MAT,
         ["B'A'", "A'B'", "AB", "(A + B)'"], 0, "Reversal law of matrix transpose."),
        ("If matrix A has order m × n and matrix B has order n × p, then AB has order:", M_MAT,
         ["m × p", "n × n", "p × m", "m × n"], 0, "Outer dimensions of compatible product."),
        ("Every diagonal element of a skew-symmetric matrix is:", M_MAT,
         ["0", "1", "-1", "Any real number"], 0, "a_ii = -a_ii => 2a_ii = 0 => a_ii = 0."),
        ("If A = [a_ij] is a 2 × 2 matrix where a_ij = (i + j)^2 / 2, then a_21 equals:", M_MAT,
         ["9/2", "2", "8", "4"], 0, "(2 + 1)^2 / 2 = 9/2."),
        ("If A = [0 1; 1 0], then A^2 equals:", M_MAT,
         ["I (the 2×2 identity matrix)", "A", "-I", "O"], 0, "[0 1; 1 0][0 1; 1 0] = [1 0; 0 1] = I."),
        ("If A = [cos α  -sin α; sin α  cos α] and A + A' = I, then the principal value of α is:", M_MAT,
         ["π/3", "π/6", "π", "3π/2"], 0, "2 cos α = 1 => cos α = 1/2 => α = π/3."),
    ]
    for q, ch, opts, idx, sol in mat_conceptual:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized 2x2 Matrix arithmetic & trace/determinant/inverse problems
    for k in range(1, 16):
        # Matrix equation: [k+1, 2; 3, 4] + [1, -2; 5, k] -> find trace or element
        tr = (k + 2) + (4 + k)
        opts, idx = _uniq_opts(str(tr), [str(tr + 2), str(tr - 2), str(2 * k)])
        items.append(mcq(f"If A = [[{k+1}, 2], [3, 4]] and B = [[1, -2], [5, {k}]], what is the trace of (A + B)?", M_MAT, opts, idx, f"Diagonal entries of A+B are ({k+1}+1)={k+2} and (4+{k})={k+4}; trace = {tr}."))

        # Scalar multiplication & matrix equality: 2[[x, 3], [4, y]] = [[2k, 6], [8, 2k+4]] -> x + y
        x_val = k
        y_val = k + 2
        ans = x_val + y_val
        opts2, idx2 = _uniq_opts(str(ans), [str(ans + 1), str(ans - 2), str(2 * k)])
        items.append(mcq(f"If 2[[x, 3], [4, y]] = [[{2*k}, 6], [8, {2*k+4}]], then the value of (x + y) is:", M_MAT, opts2, idx2, f"2x = {2*k} => x = {x_val}; 2y = {2*k+4} => y = {y_val}; x + y = {ans}."))

        # Matrix A = [[1, k], [0, 1]] -> A^2 = [[1, 2k], [0, 1]], what is (1,2) entry of A^3? -> 3k
        ans3 = 3 * k
        opts3, idx3 = _uniq_opts(str(ans3), [str(k ** 3), str(2 * k), str(4 * k)])
        items.append(mcq(f"If A = [[1, {k}], [0, 1]], then the (1, 2) entry of A^3 is:", M_MAT, opts3, idx3, f"By induction A^n = [[1, {k}n], [0, 1]], so for n = 3 the (1, 2) entry is 3×{k} = {ans3}."))

        # Symmetric matrix condition: [[2, x+1], [3k-1, 5]] is symmetric -> find x
        x_sym = 3 * k - 2
        opts4, idx4 = _uniq_opts(str(x_sym), [str(3 * k - 1), str(3 * k), str(x_sym + 2)])
        items.append(mcq(f"If the matrix [[2, x + 1], [{3*k - 1}, 5]] is symmetric, then the value of x is:", M_MAT, opts4, idx4, f"Symmetry requires a_12 = a_21 => x + 1 = {3*k - 1} => x = {x_sym}."))

    # --- 4. DETERMINANTS (~70 MCQs) ---
    det_conceptual = [
        ("If A is a square matrix of order 3 and |A| = 5, then the value of |3A| is:", M_DET,
         ["135", "15", "45", "27"], 0, "|kA| = k^n |A| = 3^3 × 5 = 27 × 5 = 135."),
        ("If A is a square matrix of order 3 and |A| = 4, then |adj A| is equal to:", M_DET,
         ["16", "4", "64", "12"], 0, "|adj A| = |A|^(n-1) = 4^(3-1) = 16."),
        ("If A is an invertible matrix of order 3 and |A| = 7, then |A^-1| equals:", M_DET,
         ["1/7", "7", "1/49", "-7"], 0, "|A^-1| = 1/|A| = 1/7."),
        ("If A is a square matrix of order 3 such that A(adj A) = 10 I, then |adj A| is equal to:", M_DET,
         ["100", "10", "1000", "30"], 0, "A(adj A) = |A|I => |A| = 10 => |adj A| = 10^(3-1) = 100."),
        ("If |adj A| = 25 for a 3 × 3 matrix A, then |A| can be:", M_DET,
         ["±5", "25", "5 only", "±25"], 0, "|A|^2 = 25 => |A| = ±5."),
        ("A square matrix A is called singular if:", M_DET,
         ["|A| = 0", "|A| ≠ 0", "A' = A", "|A| = 1"], 0, "Singular matrices have zero determinant and are non-invertible."),
        ("For what value of x is the matrix [[6 - x, 4], [3 - x, 1]] singular?", M_DET,
         ["2", "1", "3", "4"], 0, "(6 - x)(1) - 4(3 - x) = 0 => 6 - x - 12 + 4x = 0 => 3x = 6 => x = 2."),
        ("If points (2, -3), (k, -1), and (0, 4) are collinear, then the value of k is:", M_DET,
         ["10/7", "7/10", "10", "4/7"], 0, "Area det = 0 => 2(-1-4) - (-3)(k-0) + 1(4k-0) = 0 => -10 + 7k = 0 => k = 10/7."),
        ("If A is an invertible matrix of order 2 and det(A) = 5, then det(A^-1) + det(2A) equals:", M_DET,
         ["101/5", "51/5", "1/5 + 10", "21/5"], 0, "1/5 + 2^2 × 5 = 1/5 + 20 = 101/5."),
        ("If A is a 3 × 3 matrix and |A| = -2, then |A A'| equals:", M_DET,
         ["4", "-4", "2", "-2"], 0, "|A A'| = |A||A'| = |A|^2 = (-2)^2 = 4."),
    ]
    for q, ch, opts, idx, sol in det_conceptual:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized Determinants (60 items)
    for k in range(1, 16):
        # 2x2 determinant: |k+2, k; k+1, k+3|
        d_val = (k + 2) * (k + 3) - k * (k + 1)  # = 4k + 6
        opts1, idx1 = _uniq_opts(str(d_val), [str(d_val + 2), str(d_val - 4), str(2 * k + 6)])
        items.append(mcq(f"Evaluate the 2 × 2 determinant |[{k+2}, {k}], [{k+1}, {k+3}]|:", M_DET, opts1, idx1, f"({k+2})({k+3}) - ({k})({k+1}) = {d_val}."))

        # |kA| for order 3 when |A| = m
        m = k + 1
        val2 = 8 * m
        opts2, idx2 = _uniq_opts(str(val2), [str(2 * m), str(4 * m), str(16 * m)])
        items.append(mcq(f"If A is a square matrix of order 3 with |A| = {m}, then |2A| equals:", M_DET, opts2, idx2, f"|2A| = 2^3 |A| = 8 × {m} = {val2}."))

        # |adj A| for order 3 when |A| = m
        adj_v = m * m
        opts3, idx3 = _uniq_opts(str(adj_v), [str(m), str(m ** 3), str(3 * m)])
        items.append(mcq(f"If A is a 3 × 3 matrix with |A| = {m}, then |adj A| is:", M_DET, opts3, idx3, f"|adj A| = |A|^(3-1) = {m}^2 = {adj_v}."))

        # Solve for x: |[x, k], [2, k+2]| = |[3, 1], [k, 2]|
        # x(k+2) - 2k = 6 - k => x(k+2) = k + 6 => use clean integer x!
        # Let's make x = k+1: det([[k+1, 2], [3, k]]) = (k+1)k - 6 = k^2 + k - 6
        target = k * (k + 1) - 6
        opts4, idx4 = _uniq_opts(str(k + 1), [str(k), str(k + 2), str(k - 1)])
        items.append(mcq(f"If x > 0 and |[x, 2], [3, x - 1]| = {target}, then the value of x is:", M_DET, opts4, idx4, f"x(x - 1) - 6 = {target} => x = {k+1} (since ({k+1})({k}) - 6 = {target})."))

    return items
