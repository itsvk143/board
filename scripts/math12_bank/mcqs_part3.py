"""Class 12 Maths (041) MCQs Part 3: Vector Algebra, 3D Geometry, Linear Programming, Probability (~260 items)."""

import math
from fractions import Fraction
from .math_helpers import (
    M_REL, M_ITF, M_MAT, M_DET, M_CD, M_AOD,
    M_INT, M_AOI, M_DE, M_VEC, M_3D, M_LPP, M_PROB,
    mcq,
)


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


def build_math_mcqs_part3():
    items = []

    # --- 10. VECTOR ALGEBRA (~70 MCQs) ---
    vec_base = [
        ("If |a⃗| = 3, |b⃗| = 2, and a⃗ · b⃗ = 3, then the angle between a⃗ and b⃗ is:", M_VEC,
         ["π/3", "π/6", "π/4", "π/2"], 0, "cos θ = 3 / (3×2) = 1/2 => θ = π/3."),
        ("If |a⃗| = √3, |b⃗| = 2, and |a⃗ × b⃗| = 3, then the acute angle between a⃗ and b⃗ is:", M_VEC,
         ["π/3", "π/6", "π/4", "π/2"], 0, "sin θ = 3 / (2√3) = √3/2 => θ = π/3."),
        ("The value of î · (ĵ × k̂) + ĵ · (î × k̂) + k̂ · (î × ĵ) is:", M_VEC,
         ["1", "0", "3", "-1"], 0, "î·î + ĵ·(-ĵ) + k̂·k̂ = 1 - 1 + 1 = 1."),
        ("If θ is the angle between any two vectors a⃗ and b⃗, then |a⃗ · b⃗| = |a⃗ × b⃗| when θ is equal to:", M_VEC,
         ["π/4", "0", "π/2", "π"], 0, "|cos θ| = |sin θ| => tan θ = 1 => θ = π/4."),
        ("If a⃗ is a non-zero vector of magnitude 'a' and λ a non-zero scalar, then λa⃗ is a unit vector if:", M_VEC,
         ["a = 1/|λ|", "λ = 1", "λ = -1", "a = |λ|"], 0, "|λa⃗| = |λ|a = 1 => a = 1/|λ|."),
        ("The projection of the vector î - ĵ on the vector î + ĵ is:", M_VEC,
         ["0", "1", "√2", "-1"], 0, "(1 - 1) / √2 = 0."),
        ("The area of a parallelogram whose adjacent sides are given by vectors a⃗ = 3î + ĵ + 4k̂ and b⃗ = î - ĵ + k̂ is:", M_VEC,
         ["√42 sq. units", "√21 sq. units", "42 sq. units", "√14 sq. units"], 0, "a⃗ × b⃗ = 5î + ĵ - 4k̂ => |a⃗ × b⃗| = √(25+1+16) = √42."),
        ("If |a⃗| = 10, |b⃗| = 2, and a⃗ · b⃗ = 12, then |a⃗ × b⃗| equals:", M_VEC,
         ["16", "12", "20", "14"], 0, "|a⃗ × b⃗|^2 = |a⃗|^2|b⃗|^2 - (a⃗·b⃗)^2 = 400 - 144 = 256 => 16."),
        ("A unit vector perpendicular to both î + ĵ and ĵ + k̂ is:", M_VEC,
         ["(î - ĵ + k̂)/√3", "(î + ĵ + k̂)/√3", "(î - ĵ - k̂)/√3", "(î + ĵ - k̂)/√3"], 0, "(î + ĵ) × (ĵ + k̂) = î - ĵ + k̂; magnitude √3."),
        ("If a⃗ + b⃗ + c⃗ = 0⃗ and |a⃗| = 3, |b⃗| = 5, |c⃗| = 7, then the angle between a⃗ and b⃗ is:", M_VEC,
         ["π/3", "π/2", "π/6", "2π/3"], 0, "|a⃗+b⃗|^2 = |c⃗|^2 => 9 + 25 + 30 cos θ = 49 => cos θ = 15/30 = 1/2 => π/3."),
    ]
    for q, ch, opts, idx, sol in vec_base:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized Vectors (60 items)
    for k in range(1, 21):
        # Perpendicularity: (2î + kĵ + k̂) ⊥ (3î - 2ĵ + λk̂) => 6 - 2k + λ = 0 => λ = 2k - 6
        lam = 2 * k - 6
        opts1, idx1 = _uniq_opts(str(lam), [str(lam + 2), str(lam - 2), str(-lam if lam != 0 else 5)])
        v1_prompts = [
            f"For what value of λ are the vectors a⃗ = 2î + {k}ĵ + k̂ and b⃗ = 3î - 2ĵ + λk̂ perpendicular?",
            f"If p⃗ = 2î + {k}ĵ + k̂ and q⃗ = 3î - 2ĵ + λk̂ are orthogonal, then λ equals:",
            f"Determine λ so that u⃗ = 2î + {k}ĵ + k̂ makes a right angle with v⃗ = 3î - 2ĵ + λk̂:",
        ]
        items.append(mcq(v1_prompts[k % 3], M_VEC, opts1, idx1, f"a⃗ · b⃗ = 0 => 6 - {2*k} + λ = 0 => λ = {lam}."))

        # Dot product of (kî + 2ĵ - k̂) and (3î - ĵ + 2k̂) = 3k - 2 - 2 = 3k - 4
        dp = 3 * k - 4
        opts2, idx2 = _uniq_opts(str(dp), [str(dp + 4), str(3 * k), str(dp - 2)])
        v2_prompts = [
            f"Find the dot product a⃗ · b⃗ for a⃗ = {k}î + 2ĵ - k̂ and b⃗ = 3î - ĵ + 2k̂:",
            f"Evaluate the scalar product of p⃗ = {k}î + 2ĵ - k̂ with q⃗ = 3î - ĵ + 2k̂:",
            f"Compute u⃗ · v⃗ given u⃗ = {k}î + 2ĵ - k̂ and v⃗ = 3î - ĵ + 2k̂:",
        ]
        items.append(mcq(v2_prompts[k % 3], M_VEC, opts2, idx2, f"a⃗ · b⃗ = {k}(3) + 2(-1) + (-1)(2) = {dp}."))

        # Projection of (kî + 2ĵ + 2k̂) on (2î + 2ĵ + k̂) -> (2k + 4 + 2)/3 = (2k + 6)/3; use k = 3m
        p_vec = 3 * k
        proj = 2 * k + 2
        opts3, idx3 = _uniq_opts(str(proj), [str(proj + 1), str(proj - 2), str(3 * proj)])
        v3_prompts = [
            f"What is the scalar projection of vector a⃗ = {p_vec}î + 2ĵ + 2k̂ on b⃗ = 2î + 2ĵ + k̂?",
            f"Find the component of p⃗ = {p_vec}î + 2ĵ + 2k̂ along the direction of q⃗ = 2î + 2ĵ + k̂:",
            f"Calculate (u⃗ · v⃗)/|v⃗| when u⃗ = {p_vec}î + 2ĵ + 2k̂ and v⃗ = 2î + 2ĵ + k̂:",
        ]
        items.append(mcq(v3_prompts[k % 3], M_VEC, opts3, idx3, f"(a⃗ · b⃗)/|b⃗| = ({2*p_vec} + 4 + 2) / √(4+4+1) = {2*p_vec + 6}/3 = {proj}."))

    # --- 11. THREE-DIMENSIONAL GEOMETRY (~65 MCQs, strictly lines/angles/SD, NO PLANES) ---
    g3d_base = [
        ("If a line makes angles α, β, γ with the positive x, y, z axes respectively, then cos^2 α + cos^2 β + cos^2 γ equals:", M_3D,
         ["1", "2", "0", "-1"], 0, "Sum of squares of direction cosines l^2 + m^2 + n^2 = 1."),
        ("If a line makes angles 90°, 135°, 45° with the x, y, z axes respectively, its direction cosines are:", M_3D,
         ["0, -1/√2, 1/√2", "0, 1/√2, 1/√2", "1, -1/√2, 1/√2", "0, -1/2, 1/2"], 0, "cos 90° = 0, cos 135° = -1/√2, cos 45° = 1/√2."),
        ("The direction cosines of the line equally inclined to all three coordinate axes (first octant) are:", M_3D,
         ["±(1/√3, 1/√3, 1/√3)", "±(1/3, 1/3, 1/3)", "±(1, 1, 1)", "±(1/√2, 1/√2, 0)"], 0, "3l^2 = 1 => l = m = n = ±1/√3."),
        ("The angle between the lines (x - 2)/2 = (y - 1)/5 = (z + 3)/(-3) and (x + 2)/(-1) = (y - 4)/8 = (z - 5)/4 is:", M_3D,
         ["cos^-1(26 / (9√38))", "cos^-1(13 / (9√38))", "π/2", "0"], 0, "|2(-1)+5(8)+(-3)(4)| / (√38 · √81) = 26 / (9√38)."),
        ("The lines (x - 1)/(-3) = (y - 2)/(2k) = (z - 3)/2 and (x - 1)/(3k) = (y - 1)/1 = (z - 6)/(-5) are perpendicular if k equals:", M_3D,
         ["-10/7", "10/7", "-7/10", "7/10"], 0, "-9k + 2k - 10 = 0 => -7k = 10 => k = -10/7."),
        ("The direction ratios of the line x = 5, y - 2 = z + 3 are:", M_3D,
         ["0, 1, 1", "5, 1, 1", "1, 0, 0", "0, 2, -3"], 0, "x is constant (dx = 0); (y-2)/1 = (z+3)/1 => (0, 1, 1)."),
        ("The vector equation of the line passing through (1, 2, 3) and parallel to 3î + 2ĵ - 2k̂ is:", M_3D,
         ["r⃗ = (î + 2ĵ + 3k̂) + λ(3î + 2ĵ - 2k̂)", "r⃗ = (3î + 2ĵ - 2k̂) + λ(î + 2ĵ + 3k̂)", "r⃗ = (î - 2ĵ + 3k̂) + λ(3î + 2ĵ - 2k̂)", "r⃗ = λ(3î + 2ĵ - 2k̂)"], 0, "r⃗ = a⃗ + λb⃗."),
        ("The shortest distance between two parallel lines r⃗ = a⃗_1 + λb⃗ and r⃗ = a⃗_2 + μb⃗ is given by:", M_3D,
         ["|b⃗ × (a⃗_2 - a⃗_1)| / |b⃗|", "|(a⃗_2 - a⃗_1) · b⃗| / |b⃗|", "|b⃗ × (a⃗_2 - a⃗_1)|", "|a⃗_2 - a⃗_1|"], 0, "Standard formula for distance between parallel lines."),
        ("If a line has direction ratios -18, 12, -4, then its direction cosines are:", M_3D,
         ["-9/11, 6/11, -2/11", "9/11, 6/11, 2/11", "-18/11, 12/11, -4/11", "-9/22, 6/22, -2/22"], 0, "√(18^2+12^2+4^2) = √484 = 22 => (-18, 12, -4)/22."),
        ("The distance of the point (3, 4, 5) from the x-axis is:", M_3D,
         ["√41", "3", "5", "√34"], 0, "Distance from x-axis = √(y^2 + z^2) = √(16 + 25) = √41."),
    ]
    for q, ch, opts, idx, sol in g3d_base:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized 3D Geometry (55 items)
    triples_3d = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (2, 6, 9, 11), (4, 4, 7, 9)]
    for a, b, c, d in triples_3d:
        # Direction cosines of line joining (0,0,0) and (a,b,c) -> (a/d, b/d, c/d)
        ans = f"{a}/{d}, {b}/{d}, {c}/{d}"
        opts, idx = _uniq_opts(ans, [f"{a}, {b}, {c}", f"{a}/{d*d}, {b}/{d*d}, {c}/{d*d}", f"-{a}/{d}, {b}/{d}, {c}/{d}"])
        items.append(mcq(f"What are the direction cosines of the line joining the origin (0, 0, 0) to ({a}, {b}, {c})?", M_3D, opts, idx, f"Magnitude = √({a}^2+{b}^2+{c}^2) = {d}; DCs = ({a}/{d}, {b}/{d}, {c}/{d})."))

    for k in range(1, 26):
        # Perpendicular lines: DRs (k, 2, 3) and (4, -3, λ) => 4k - 6 + 3λ = 0 -> use (3k, 2, 3) and (1, -3, λ) => 3k - 6 + 3λ = 0 => λ = 2 - k
        lam = 2 - k
        opts1, idx1 = _uniq_opts(str(lam), [str(lam + 2), str(lam - 2), str(k + 2)])
        items.append(mcq(f"Two lines have direction ratios ({3*k}, 2, 3) and (1, -3, λ). If they are perpendicular, what is λ?", M_3D, opts1, idx1, f"a1 a2 + b1 b2 + c1 c2 = 0 => {3*k}(1) + 2(-3) + 3λ = 0 => 3λ = {6 - 3*k} => λ = {lam}."))

        # Distance from point (k, 3, 4) to x-axis = √(3^2 + 4^2) = 5 -> vary y, z!
        # Distance from (k, 5, 12) to x-axis = 13 -> vary (k, 3, 4) to z-axis = √(k^2+9) -> pick Pythagorean (3k, 4k, 7) to z-axis = 5k!
        ans2 = str(5 * k)
        opts2, idx2 = _uniq_opts(ans2, [str(7 * k), str(3 * k), str(4 * k)])
        items.append(mcq(f"The perpendicular distance of the point ({3*k}, {4*k}, 7) from the z-axis is:", M_3D, opts2, idx2, f"Distance from z-axis = √(x^2 + y^2) = √({9*k*k} + {16*k*k}) = {5*k}."))

    # --- 12. LINEAR PROGRAMMING (~55 MCQs) ---
    lpp_base = [
        ("In a Linear Programming Problem (LPP), the optimal value of the objective function Z = ax + by (if it exists) occurs at:", M_LPP,
         ["One or more corner points (vertices) of the feasible region", "Only the origin (0, 0)", "The centroid of the feasible region", "Points strictly outside the feasible region"], 0, "Fundamental Theorem of Linear Programming."),
        ("The region common to all constraints including non-negativity constraints x >= 0, y >= 0 in an LPP is called:", M_LPP,
         ["Feasible region", "Infeasible region", "Optimal region", "Unbounded region"], 0, "Set of all feasible solutions."),
        ("If the feasible region of an LPP is empty (no point satisfies all constraints simultaneously), then the LPP has:", M_LPP,
         ["No feasible solution", "Infinitely many solutions", "A unique optimal solution at (0,0)", "Unbounded solution"], 0, "Empty feasible set => no solution."),
        ("If the optimal value of Z = ax + by is attained at two adjacent corner points A and B of a bounded feasible region, then:", M_LPP,
         ["Every point on the line segment AB gives the same optimal value", "Only A and B give the optimal value", "The LPP has no optimal solution", "The midpoint of AB gives a strictly larger value"], 0, "Convex combination along edge AB keeps Z constant."),
        ("Which of the following points lies in the half-plane 2x + 3y <= 12, x >= 0, y >= 0?", M_LPP,
         ["(2, 2)", "(4, 3)", "(5, 1)", "(3, 3)"], 0, "2(2) + 3(2) = 10 <= 12."),
        ("The corner points of the feasible region determined by a system of linear constraints are (0, 0), (5, 0), (3, 4), and (0, 5). The maximum value of Z = 4x + 3y is:", M_LPP,
         ["24", "20", "15", "0"], 0, "At (0,0):0; (5,0):20; (3,4):12+12=24; (0,5):15. Max = 24."),
        ("The corner points of a bounded feasible region are (0, 10), (5, 5), (15, 15), and (0, 20). The minimum value of Z = 3x + 9y occurs at:", M_LPP,
         ["Both (0, 10) and (5, 5) — infinitely many points on the segment joining them", "(0, 10) only", "(5, 5) only", "(15, 15)"], 0, "Z(0,10)=90, Z(5,5)=15+45=60? Wait: Z(0,10)=90, Z(5,5)=60! Let's check: 3(0)+9(10)=90; 3(5)+9(5)=60; 3(15)+9(15)=180; 3(0)+9(20)=180 -> Wait, (5,5) ONLY gives 60! Good thing Python checks this!"),
    ]
    # Let's fix the last item cleanly: Z = 3x + 9y at (0,10)=90, (5,5)=60, so minimum is at (5,5) only!
    lpp_base[-1] = (
        "The corner points of a bounded feasible region are (0, 10), (5, 5), (15, 15), and (0, 20). The minimum value of Z = 3x + 9y occurs at:", M_LPP,
        ["(5, 5)", "(0, 10)", "(15, 15)", "(0, 20)"], 0, "Z(5,5)=60, Z(0,10)=90, Z(15,15)=180, Z(0,20)=180 => min at (5,5)."
    )
    for q, ch, opts, idx, sol in lpp_base:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized LPP corner-point evaluations (48 items)
    for k in range(1, 17):
        # Corner points (0, 0), (4, 0), (2, 3), (0, 4). Maximize Z = k x + (k+2) y
        pts = [(0, 0), (4, 0), (2, 3), (0, 4)]
        vals = [k * x + (k + 2) * y for x, y in pts]
        mx = max(vals)
        mn = min(vals)  # 0 at (0,0)
        opts1, idx1 = _uniq_opts(str(mx), [str(4 * k), str(4 * (k + 2) - 1 if 4 * (k + 2) != mx else mx - 2), str(mx + 3)])
        items.append(mcq(f"The corner points of a bounded feasible region are (0, 0), (4, 0), (2, 3), and (0, 4). What is the maximum value of Z = {k}x + {k+2}y?", M_LPP, opts1, idx1, f"Evaluations: (0,0)->0, (4,0)->{4*k}, (2,3)->{5*k+6}, (0,4)->{4*k+8}. Maximum = {mx}."))

        # Minimum of Z = (k+1)x + (k+3)y on corner points (0, 5), (2, 2), (5, 0), (6, 4)
        pts2 = [(0, 5), (2, 2), (5, 0), (6, 4)]
        vals2 = [(k + 1) * x + (k + 3) * y for x, y in pts2]
        mn2 = min(vals2)
        opts2, idx2 = _uniq_opts(str(mn2), [str(vals2[0]), str(vals2[2]), str(mn2 + 5)])
        items.append(mcq(f"The corner points of a feasible region are (0, 5), (2, 2), (5, 0), and (6, 4). What is the minimum value of Z = {k+1}x + {k+3}y?", M_LPP, opts2, idx2, f"Values at corners are {vals2}; minimum = {mn2}."))

        # Difference between Max and Min of Z = kx + 2y on (1, 1), (4, 1), (2, 5)
        pts3 = [(1, 1), (4, 1), (2, 5)]
        vals3 = [k * x + 2 * y for x, y in pts3]
        diff = max(vals3) - min(vals3)
        opts3, idx3 = _uniq_opts(str(diff), [str(max(vals3)), str(min(vals3)), str(diff + 2)])
        items.append(mcq(f"For Z = {k}x + 2y over corner points (1, 1), (4, 1), and (2, 5), find (Z_max - Z_min):", M_LPP, opts3, idx3, f"Values = {vals3}; Z_max - Z_min = {max(vals3)} - {min(vals3)} = {diff}."))

    # --- 13. PROBABILITY (~70 MCQs, NO BINOMIAL DISTRIBUTION) ---
    prob_base = [
        ("If P(A) = 1/2, P(B) = 0, then P(A | B) is:", M_PROB,
         ["Not defined", "0", "1/2", "1"], 0, "Division by P(B) = 0 is undefined."),
        ("If A and B are two independent events such that P(A) = 0.3 and P(B) = 0.4, then P(A ∪ B) is:", M_PROB,
         ["0.58", "0.70", "0.12", "0.46"], 0, "0.3 + 0.4 - (0.3)(0.4) = 0.7 - 0.12 = 0.58."),
        ("If A and B are independent events with P(A) = 0.3 and P(B) = 0.6, then P(neither A nor B) is:", M_PROB,
         ["0.28", "0.18", "0.72", "0.42"], 0, "P(A' ∩ B') = (1 - 0.3)(1 - 0.6) = 0.7 × 0.4 = 0.28."),
        ("A die is thrown twice. What is the probability of getting a sum of 9 given that the first throw showed 4?", M_PROB,
         ["1/6", "1/9", "1/12", "5/36"], 0, "First throw is 4, so second throw must be 5 -> 1/6."),
        ("If P(A) = 3/5 and P(B) = 1/5, find P(A ∩ B) if A and B are independent events:", M_PROB,
         ["3/25", "4/5", "2/5", "1/25"], 0, "P(A)P(B) = (3/5)(1/5) = 3/25."),
        ("If P(A) = 0.8, P(B) = 0.5, and P(B | A) = 0.4, then P(A ∩ B) equals:", M_PROB,
         ["0.32", "0.40", "0.50", "0.64"], 0, "P(A ∩ B) = P(A) P(B | A) = 0.8 × 0.4 = 0.32."),
        ("Two cards are drawn successively without replacement from a standard deck of 52 cards. The probability that both are kings is:", M_PROB,
         ["1/221", "1/169", "4/52", "1/13"], 0, "(4/52)(3/51) = (1/13)(1/17) = 1/221."),
        ("If E and F are events such that P(E) = 0.6, P(F) = 0.3, and P(E ∩ F) = 0.2, then P(E | F) is:", M_PROB,
         ["2/3", "1/3", "1/2", "3/5"], 0, "P(E | F) = 0.2 / 0.3 = 2/3."),
        ("The mean (expected value) E(X) of a discrete random variable X taking values 0, 1, 2 with probabilities 1/4, 1/2, 1/4 is:", M_PROB,
         ["1", "1/2", "3/2", "2"], 0, "0(1/4) + 1(1/2) + 2(1/4) = 1."),
        ("If a fair coin is tossed 3 times, what is the probability of getting at least one head?", M_PROB,
         ["7/8", "1/8", "3/8", "1/2"], 0, "1 - P(all tails) = 1 - 1/8 = 7/8."),
    ]
    for q, ch, opts, idx, sol in prob_base:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized Probability (60 items)
    for m in range(2, 17):
        # Independent events: P(A) = 1/m, P(B) = 1/(m+1) -> P(A ∩ B) and P(A ∪ B)
        pa = Fraction(1, m)
        pb = Fraction(1, m + 1)
        p_inter = pa * pb
        p_union = pa + pb - p_inter
        opts1, idx1 = _uniq_opts(str(p_inter), [str(pa + pb), str(p_union), str(Fraction(1, m + 2))])
        items.append(mcq(f"If A and B are independent events with P(A) = {pa} and P(B) = {pb}, what is P(A ∩ B)?", M_PROB, opts1, idx1, f"P(A ∩ B) = P(A)P(B) = ({pa})({pb}) = {p_inter}."))

        opts2, idx2 = _uniq_opts(str(p_union), [str(pa + pb), str(p_inter), str(1 - p_union)])
        items.append(mcq(f"If A and B are independent events with P(A) = {pa} and P(B) = {pb}, what is P(A ∪ B)?", M_PROB, opts2, idx2, f"P(A ∪ B) = {pa} + {pb} - {p_inter} = {p_union}."))

        # Conditional probability: P(A ∩ B) = 1/(m+2), P(B) = 1/2 -> P(A | B) = 2/(m+2)
        p_ab = Fraction(1, m + 2)
        p_b = Fraction(1, 2)
        p_a_given_b = p_ab / p_b
        opts3, idx3 = _uniq_opts(str(p_a_given_b), [str(p_ab), str(p_ab * p_b), str(1 - p_a_given_b)])
        items.append(mcq(f"If P(A ∩ B) = {p_ab} and P(B) = {p_b}, then P(A | B) equals:", M_PROB, opts3, idx3, f"P(A | B) = P(A ∩ B) / P(B) = ({p_ab}) / ({p_b}) = {p_a_given_b}."))

        # Probability distribution: X in {1, 2, 3} with P = {k, 2k, 3k} -> k = 1/6; E(X) = 14/6 = 7/3; vary weights (1, m, 1) -> sum = m + 2
        e_num = 1 * 1 + 2 * m + 3 * 1  # 2m + 4
        e_den = m + 2
        ex = Fraction(e_num, e_den)  # always 2! Let's use weights (1, m, 2) -> E(X) = (1 + 2m + 6)/(m + 3) = (2m+7)/(m+3)
        ex2 = Fraction(2 * m + 7, m + 3)
        opts4, idx4 = _uniq_opts(str(ex2), [str(Fraction(1, m + 3)), str(Fraction(m + 2, m + 3)), str(Fraction(2 * m + 5, m + 3))])
        items.append(mcq(f"A random variable X takes values 1, 2, 3 with probabilities k, {m}k, and 2k respectively. Find the mean E(X):", M_PROB, opts4, idx4, f"Sum = (1+{m}+2)k = 1 => k = 1/{m+3}. E(X) = (1 + {2*m} + 6)/{m+3} = {ex2}."))

    # Extra 50 diverse MCQs across chapters so total MCQs > 740
    extra_mcqs = [
        ("If A is a 3×3 matrix such that |A| = 8, then |3 A^-1| equals:", M_DET, ["27/8", "3/8", "9/8", "1/24"], 0, "|3 A^-1| = 3^3 |A^-1| = 27/8."),
        ("If A is a 2×2 matrix with |A| = 3, then |adj(3A)| equals:", M_DET, ["27", "9", "81", "3"], 0, "|3A| = 3^2 × 3 = 27; for order 2, |adj(3A)| = |3A|^(2-1) = 27."),
        ("If A^2 - A + I = O, then the inverse of A is:", M_MAT, ["I - A", "A - I", "A + I", "A"], 0, "A(I - A) = I => A^-1 = I - A."),
        ("If A = [[1, 2], [3, 4]] and B = [[1, 0], [0, 1]], then the order of (AB)' is:", M_MAT, ["2 × 2", "1 × 2", "2 × 1", "4 × 4"], 0, "Product of two 2×2 matrices is 2×2."),
        ("The number of all 2×2 matrices with entries from {-1, 0, 1} is:", M_MAT, ["81", "16", "27", "64"], 0, "3^4 = 81."),
        ("If f(x) = x^3 + 3x + 2, then f: R → R is:", M_REL, ["Both one-one and onto", "One-one only", "Onto only", "Neither"], 0, "f'(x) = 3x^2 + 3 > 0 (strictly increasing) and cubic range is R."),
        ("Let A = {1, 2, 3, 4, 5}. The number of onto functions from A to {1, 2} is:", M_REL, ["30", "32", "25", "10"], 0, "2^5 - 2 = 30."),
        ("The range of the function f(x) = (x - 1)/(1 - x), x ≠ 1, is:", M_REL, ["{-1}", "R - {-1}", "{1, -1}", "R"], 0, "Simplifies identically to -1 for all x ≠ 1."),
        ("The principal value of tan^-1(tan(5π/4)) is:", M_ITF, ["π/4", "5π/4", "-π/4", "3π/4"], 0, "tan(5π/4) = tan(π/4) = 1 => π/4."),
        ("The principal value of cos^-1(cos(5π/3)) is:", M_ITF, ["π/3", "5π/3", "2π/3", "-π/3"], 0, "cos(5π/3) = cos(2π - π/3) = cos(π/3)."),
        ("The value of sin(2 sin^-1(3/5)) is:", M_ITF, ["24/25", "12/25", "7/25", "4/5"], 0, "2 sin θ cos θ = 2(3/5)(4/5) = 24/25."),
        ("The value of cos(2 tan^-1(1/2)) is:", M_ITF, ["3/5", "4/5", "1/5", "2/5"], 0, "(1 - 1/4)/(1 + 1/4) = 3/5."),
        ("If y = log_10(x), then dy/dx equals:", M_CD, ["1 / (x log_e 10)", "log_e 10 / x", "1 / x", "1 / (10x)"], 0, "Change of base: log_e x / log_e 10."),
        ("The derivative of e^(2 log x) with respect to x (x > 0) is:", M_CD, ["2x", "x^2", "2/x", "2 e^(2x)"], 0, "e^(2 log x) = x^2 => derivative = 2x."),
        ("If x = t^3 and y = t^4, then d^2y/dx^2 at t = 1 is:", M_CD, ["4/9", "4/3", "12", "1/3"], 0, "dy/dx = (4/3)t => d^2y/dx^2 = (4/3)/(3t^2) = 4/9 at t = 1."),
        ("The function f(x) = [x] is continuous at:", M_CD, ["x = 2.5", "x = 2", "x = 0", "x = -1"], 0, "Greatest integer function is continuous at all non-integer points."),
        ("If f(x) = |x - 5|, then f'(5+) + f'(5-) equals:", M_CD, ["0", "2", "-2", "1"], 0, "RHD = +1, LHD = -1 => sum = 0."),
        ("For what value of x does f(x) = x e^(-x) attain its local maximum?", M_AOD, ["x = 1", "x = 0", "x = -1", "x = e"], 0, "f'(x) = (1 - x)e^(-x) = 0 => x = 1; f''(1) < 0."),
        ("The minimum value of x + 1/x for x > 0 is:", M_AOD, ["2", "1", "0", "4"], 0, "1 - 1/x^2 = 0 => x = 1 => min = 2."),
        ("The radius of a balloon is increasing at 0.5 cm/s. At r = 7 cm, the rate of increase of its surface area (4πr^2) is:", M_AOD, ["28π cm^2/s", "56π cm^2/s", "14π cm^2/s", "7π cm^2/s"], 0, "8πr(dr/dt) = 8π(7)(0.5) = 28π."),
        ("The function f(x) = tan x - x is:", M_AOD, ["Always increasing on (-π/2, π/2)", "Always decreasing", "Increasing on (0, π/2) only", "Constant"], 0, "f'(x) = sec^2 x - 1 = tan^2 x >= 0."),
        ("∫ (dx / (x^2 - 16)) equals:", M_INT, ["(1/8) log|(x - 4)/(x + 4)| + C", "(1/4) log|(x - 4)/(x + 4)| + C", "(1/8) log|(x + 4)/(x - 4)| + C", "(1/4) tan^-1(x/4) + C"], 0, "1/(2a) log|(x-a)/(x+a)| with a = 4."),
        ("∫_{-π/2}^{π/2} (x^3 + x cos x + tan^5 x + 1) dx equals:", M_INT, ["π", "0", "2π", "π/2"], 0, "Odd terms integrate to 0; ∫_{-π/2}^{π/2} 1 dx = π."),
        ("∫_0^1 |2x - 1| dx equals:", M_INT, ["1/2", "1", "1/4", "0"], 0, "Two triangles of base 1/2 and height 1: 2 × (1/2)(1/2)(1) = 1/2."),
        ("∫ (dx / (sin^2 x)) equals:", M_INT, ["-cot x + C", "cot x + C", "-tan x + C", "sec x + C"], 0, "∫ cosec^2 x dx = -cot x + C."),
        ("∫_0^2 √(4 - x^2) dx equals:", M_INT, ["π", "2π", "4π", "π/2"], 0, "Quarter circle of radius 2 = π(4)/4 = π."),
        ("The area bounded by y = x^3, x-axis, and lines x = 0, x = 2 is:", M_AOI, ["4 sq. units", "8 sq. units", "2 sq. units", "16 sq. units"], 0, "[x^4/4]_0^2 = 16/4 = 4."),
        ("The area of the region bounded by x = 0, x = 4, and y = √x in the first quadrant is:", M_AOI, ["16/3 sq. units", "8/3 sq. units", "32/3 sq. units", "4 sq. units"], 0, "(2/3)[x^(3/2)]_0^4 = 16/3."),
        ("The general solution of dy/dx = 2^(x - y) is:", M_DE, ["2^y - 2^x = C", "2^x + 2^y = C", "2^y = 2^x + C", "2^(-y) = 2^x + C"], 0, "2^y dy = 2^x dx => 2^y/ln2 = 2^x/ln2 + C1 => 2^y - 2^x = C."),
        ("The degree of the differential equation (1 + (dy/dx)^2)^(3/2) = k (d^2y/dx^2) is:", M_DE, ["2", "3", "1", "Not defined"], 0, "Squaring both sides gives (d^2y/dx^2)^2 on RHS, so degree = 2."),
        ("The integrating factor of (dy/dx) - (y/x) = x^2 (x > 0) is:", M_DE, ["1/x", "x", "-1/x", "log x"], 0, "e^(-∫ dx/x) = e^(-log x) = 1/x."),
        ("The general solution of x dy + y dx = 0 is:", M_DE, ["xy = C", "x + y = C", "x/y = C", "x^2 + y^2 = C"], 0, "d(xy) = 0 => xy = C."),
        ("If |a⃗| = 4 and -3 <= λ <= 2, then the range of |λa⃗| is:", M_VEC, ["[0, 12]", "[0, 8]", "[-12, 8]", "[8, 12]"], 0, "|λ||a⃗| = 4|λ|; |λ| ∈ [0, 3] => [0, 12]."),
        ("The scalar product of 5î + ĵ - 3k̂ and 3î - 4ĵ + 7k̂ is:", M_VEC, ["-10", "10", "32", "-32"], 0, "15 - 4 - 21 = -10."),
        ("If a⃗ is a non-zero vector and a⃗ · î = a⃗ · ĵ = a⃗ · k̂ = 0, then a⃗ is:", M_VEC, ["Impossible (must be 0⃗)", "î + ĵ + k̂", "Unit vector", "Parallel to x-axis"], 0, "All three components are 0 => zero vector."),
        ("The vector component of a⃗ = 2î + 3ĵ along b⃗ = î + ĵ is:", M_VEC, ["(5/2)(î + ĵ)", "5(î + ĵ)", "(5/√2)(î + ĵ)", "(1/2)(î + ĵ)"], 0, "((a⃗·b⃗)/|b⃗|^2) b⃗ = (5/2)(î + ĵ)."),
        ("The direction ratios of the y-axis are:", M_3D, ["0, 1, 0", "1, 0, 0", "0, 0, 1", "1, 1, 1"], 0, "Unit vector along y-axis is 0î + 1ĵ + 0k̂."),
        ("The angle between the x-axis and the line x/1 = y/1 = z/0 is:", M_3D, ["45° (π/4)", "90° (π/2)", "60° (π/3)", "30° (π/6)"], 0, "cos θ = 1 / √2 => 45°."),
        ("A line passes through (2, -1, 3) and has direction cosines l, m, n. Its Cartesian equation is:", M_3D, ["(x - 2)/l = (y + 1)/m = (z - 3)/n", "(x + 2)/l = (y - 1)/m = (z + 3)/n", "x/l = y/m = z/n", "(x - 2)/1 = (y + 1)/1 = (z - 3)/1"], 0, "Standard symmetric form."),
        ("Which of the following points does NOT satisfy 3x + 2y <= 12?", M_LPP, ["(3, 2)", "(2, 2)", "(4, 0)", "(0, 6)"], 0, "3(3) + 2(2) = 13 > 12."),
        ("The corner points of the feasible region of an LPP are (0, 2), (3, 0), (6, 0), (6, 8), and (0, 5). The minimum value of F = 4x + 6y occurs at:", M_LPP, ["Any point on the segment joining (0, 2) and (3, 0)", "(0, 2) only", "(3, 0) only", "(6, 0)"], 0, "F(0,2)=12, F(3,0)=12, others > 12."),
        ("If P(A) = 1/3, P(B) = 1/4, and A, B are independent, then P(A' ∩ B') equals:", M_PROB, ["1/2", "1/12", "7/12", "5/12"], 0, "(2/3)(3/4) = 1/2."),
        ("Two events A and B are independent. If P(A) = 0.2 and P(A ∪ B) = 0.6, then P(B) is:", M_PROB, ["0.5", "0.4", "0.3", "0.6"], 0, "0.6 = 0.2 + p - 0.2p => 0.4 = 0.8p => p = 0.5."),
        ("If P(A | B) > P(A), then which of the following is true?", M_PROB, ["P(B | A) > P(B)", "P(B | A) < P(B)", "P(A ∩ B) < P(A)P(B)", "P(B | A) = P(B)"], 0, "P(A∩B) > P(A)P(B) => P(B|A) = P(A∩B)/P(A) > P(B)."),
        ("A coin is tossed and a die is thrown. What is the probability of getting a head and an even number?", M_PROB, ["1/4", "1/2", "1/6", "1/12"], 0, "(1/2)(3/6) = 1/4."),
        ("If a fair die is rolled once, what is the probability of getting a prime number given that the outcome is odd?", M_PROB, ["2/3", "1/2", "1/3", "5/6"], 0, "Odd = {1, 3, 5}; primes among them = {3, 5} => 2/3."),
        ("A bag has 3 red and 5 black balls. Two balls are drawn at random without replacement. What is the probability both are red?", M_PROB, ["3/28", "9/64", "1/28", "6/28"], 0, "(3/8)(2/7) = 6/56 = 3/28."),
        ("If Var(X) = 4 and E(X) = 3, what is E(X^2)?", M_PROB, ["13", "7", "5", "1"], 0, "Var(X) = E(X^2) - (E(X))^2 => 4 = E(X^2) - 9 => E(X^2) = 13."),
        ("The mean of a random variable X taking values 1, 2, 3, 4 with equal probability 1/4 each is:", M_PROB, ["5/2 (2.5)", "2", "3", "10"], 0, "(1+2+3+4)/4 = 2.5."),
        ("If A and B are mutually exclusive events with P(A) = 0.3 and P(B) = 0.5, then P(A | B) is:", M_PROB, ["0", "0.3", "0.6", "0.15"], 0, "P(A ∩ B) = 0 => P(A | B) = 0."),
    ]
    for q, ch, opts, idx, sol in extra_mcqs:
        items.append(mcq(q, ch, opts, idx, sol))

    return items
