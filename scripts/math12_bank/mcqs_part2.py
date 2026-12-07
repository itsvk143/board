"""Class 12 Maths (041) MCQs Part 2: Continuity/Diff, AOD, Integrals, AOI, Differential Equations (~265 items)."""

import math
from fractions import Fraction
from .math_helpers import M_CD, M_AOD, M_INT, M_AOI, M_DE, mcq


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


def build_math_mcqs_part2():
    items = []

    # --- 5. CONTINUITY AND DIFFERENTIABILITY (~55 MCQs) ---
    cd_base = [
        ("The function f(x) = |x - 2| is:", M_CD,
         ["Continuous at x = 2, but not differentiable at x = 2", "Neither continuous nor differentiable at x = 2", "Both continuous and differentiable at x = 2", "Differentiable at x = 2, but not continuous"], 0, "LHD = -1, RHD = +1 at x = 2; continuous everywhere."),
        ("The derivative of sin(x^2 + 5) with respect to x is:", M_CD,
         ["2x cos(x^2 + 5)", "cos(x^2 + 5)", "2x sin(x^2 + 5)", "-2x cos(x^2 + 5)"], 0, "Chain rule: cos(x^2+5) · d/dx(x^2+5)."),
        ("If y = e^(cos x), then dy/dx is equal to:", M_CD,
         ["-sin x · e^(cos x)", "sin x · e^(cos x)", "e^(-sin x)", "cos x · e^(cos x)"], 0, "d/dx(e^u) = e^u · du/dx."),
        ("The derivative of log(log x) with respect to x (for x > 1) is:", M_CD,
         ["1 / (x log x)", "1 / log x", "1 / x", "log x / x"], 0, "(1/log x) · (1/x)."),
        ("If x = a t^2 and y = 2 a t, then dy/dx is equal to:", M_CD,
         ["1/t", "t", "2/t", "-1/t"], 0, "(dy/dt)/(dx/dt) = 2a / (2at) = 1/t."),
        ("If x = a cos θ and y = a sin θ, then dy/dx equals:", M_CD,
         ["-cot θ", "tan θ", "-tan θ", "cot θ"], 0, "(a cos θ) / (-a sin θ) = -cot θ."),
        ("If y = x^x (x > 0), then dy/dx is equal to:", M_CD,
         ["x^x (1 + log x)", "x · x^(x-1)", "x^x log x", "x^x (1 - log x)"], 0, "log y = x log x => (1/y)y' = log x + 1."),
        ("If y = sin^-1(x) + sin^-1(√(1 - x^2)) for 0 < x < 1, then dy/dx is:", M_CD,
         ["0", "1/√(1-x^2)", "2/√(1-x^2)", "-1"], 0, "sin^-1(√(1-x^2)) = cos^-1(x), so y = π/2 => dy/dx = 0."),
        ("The number of points in (0, 3) where f(x) = [x] (greatest integer function) is NOT differentiable is:", M_CD,
         ["2", "3", "1", "0"], 0, "Discontinuous and non-differentiable at integer points x = 1 and x = 2."),
        ("If y = log_e(x^2), then d^2y/dx^2 is:", M_CD,
         ["-2/x^2", "2/x^2", "2/x", "-1/x^2"], 0, "dy/dx = 2/x => d^2y/dx^2 = -2/x^2."),
        ("If y = 5 cos x - 3 sin x, then d^2y/dx^2 + y equals:", M_CD,
         ["0", "2y", "-2y", "8"], 0, "d^2y/dx^2 = -5 cos x + 3 sin x = -y."),
        ("If y = e^(3x) + e^(-3x), then d^2y/dx^2 equals:", M_CD,
         ["9y", "3y", "-9y", "y"], 0, "Differentiating twice multiplies each term by (±3)^2 = 9."),
        ("The derivative of sec(tan(√x)) with respect to x is:", M_CD,
         ["sec(tan √x) tan(tan √x) sec^2(√x) / (2√x)", "sec(tan √x) tan(tan √x)", "sec^2(√x) / (2√x)", "sec(tan √x) sec^2(√x)"], 0, "Three-layer chain rule."),
        ("If x y = e^(x - y), then dy/dx is equal to:", M_CD,
         ["y(x - 1) / (x(y + 1))", "x(y - 1) / (y(x + 1))", "(y - x) / (x + y)", "y / x"], 0, "log x + log y = x - y => 1/x + y'/y = 1 - y' => y'(1 + 1/y) = 1 - 1/x."),
        ("What is the derivative of tan^-1((cos x - sin x)/(cos x + sin x)) with respect to x?", M_CD,
         ["-1", "1", "0", "-2"], 0, "Expression simplifies to tan^-1(tan(π/4 - x)) = π/4 - x."),
    ]
    for q, ch, opts, idx, sol in cd_base:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized Continuity & Differentiability (40 items)
    for k in range(1, 21):
        # Continuity at x = c: f(x) = kx + 1 (x <= c), cos(x - c) + m (x > c) -> let's use simple polynomials:
        # f(x) = kx + 1 (x <= 3), 3x - 5 (x > 3) -> 3k + 1 = 4 => k=1; let's vary c:
        c = k + 1
        rhs_val = 2 * c + 5
        # k_ans * c + 1 = 2c + 5 -> pick f(x) = a*x + 1 for x <= c and c*x + (1 - c) for x > c? Cleaner:
        # f(x) = { a x^2 if x <= 2; 3k + 1 if x > 2 } -> 4a = 3k + 1? Use integer a = k:
        # f(x) = { a x + 3 if x <= 2; k x^2 - 1 if x > 2 } -> 2a + 3 = 4k - 1 -> a = 2k - 2
        a_ans = 2 * k - 2
        opts1, idx1 = _uniq_opts(str(a_ans), [str(a_ans + 1), str(a_ans - 1), str(2 * k)])
        items.append(mcq(f"For what value of 'a' is f(x) = {{ ax + 3, x <= 2; {k}x^2 - 1, x > 2 }} continuous at x = 2?", M_CD, opts1, idx1, f"LHL = RHL at x = 2 => 2a + 3 = 4({k}) - 1 => 2a = {4*k - 4} => a = {a_ans}."))

        # Second derivative of x^(k+2) at x = 1 -> (k+2)(k+1)
        d2 = (k + 2) * (k + 1)
        opts2, idx2 = _uniq_opts(str(d2), [str(k + 2), str((k + 2) * k), str(d2 + 2)])
        items.append(mcq(f"If y = x^{k+2}, what is the value of d^2y/dx^2 at x = 1?", M_CD, opts2, idx2, f"dy/dx = {k+2}x^{k+1}, d^2y/dx^2 = {k+2}({k+1})x^{k} = {d2} at x = 1."))

    # --- 6. APPLICATIONS OF DERIVATIVES (~50 MCQs) ---
    aod_base = [
        ("The rate of change of the area of a circle with respect to its radius r at r = 6 cm is:", M_AOD,
         ["12π cm^2/cm", "10π cm^2/cm", "36π cm^2/cm", "6π cm^2/cm"], 0, "dA/dr = 2πr = 12π at r = 6."),
        ("The total revenue in Rupees received from the sale of x units of a product is given by R(x) = 3x^2 + 36x + 5. The marginal revenue when x = 15 is:", M_AOD,
         ["126", "96", "90", "116"], 0, "MR = R'(x) = 6x + 36 = 6(15) + 36 = 126."),
        ("The interval in which the function f(x) = x^2 e^(-x) is strictly increasing is:", M_AOD,
         ["(0, 2)", "(-∞, ∞)", "(-2, 0)", "(2, ∞)"], 0, "f'(x) = x(2 - x)e^(-x) > 0 for 0 < x < 2."),
        ("The function f(x) = x^3 - 3x^2 + 3x - 100 is:", M_AOD,
         ["Increasing on R", "Decreasing on R", "Increasing on (1, ∞) only", "Decreasing on (-∞, 1) only"], 0, "f'(x) = 3(x - 1)^2 >= 0 for all x ∈ R."),
        ("The maximum value of f(x) = sin x + cos x on R is:", M_AOD,
         ["√2", "1", "2", "1/√2"], 0, "√(1^2 + 1^2) = √2."),
        ("The minimum value of f(x) = x^2 - 4x + 7 for x ∈ R is:", M_AOD,
         ["3", "7", "2", "-3"], 0, "f(x) = (x - 2)^2 + 3 >= 3."),
        ("For which value of x does f(x) = (log x)/x (x > 0) attain its local maximum?", M_AOD,
         ["e", "1", "1/e", "e^2"], 0, "f'(x) = (1 - log x)/x^2 = 0 => x = e."),
        ("The absolute maximum value of f(x) = x^3 on [-2, 2] is:", M_AOD,
         ["8", "0", "-8", "4"], 0, "Monotonically increasing; max at x = 2 is 2^3 = 8."),
        ("The point of local minimum of f(x) = |x + 2| - 1 is:", M_AOD,
         ["x = -2", "x = 2", "x = -1", "x = 0"], 0, "|x + 2| >= 0 attains minimum 0 at x = -2."),
        ("If the radius of a sphere is increasing at 2 cm/s, the rate of increase of its volume when r = 3 cm is:", M_AOD,
         ["72π cm^3/s", "36π cm^3/s", "24π cm^3/s", "108π cm^3/s"], 0, "dV/dt = 4πr^2(dr/dt) = 4π(9)(2) = 72π."),
    ]
    for q, ch, opts, idx, sol in aod_base:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized AOD (40 items)
    for k in range(1, 21):
        # Marginal cost: C(x) = 0.005 x^3 - 0.02 x^2 + 30x + 5000 -> use integer C(x) = 2x^2 + (5k)x + 100 at x = 10 -> MR = 40 + 5k
        mc = 40 + 5 * k
        opts1, idx1 = _uniq_opts(str(mc), [str(mc + 10), str(mc - 5), str(20 + 5 * k)])
        items.append(mcq(f"The total cost C(x) in Rupees associated with producing x units is C(x) = 2x^2 + {5*k}x + 100. What is the marginal cost when x = 10 units?", M_AOD, opts1, idx1, f"MC = C'(x) = 4x + {5*k} = 4(10) + {5*k} = {mc}."))

        # Minimum value of f(x) = x^2 - 2kx + (k^2 + 3k) = (x - k)^2 + 3k -> 3k
        min_v = 3 * k
        opts2, idx2 = _uniq_opts(str(min_v), [str(k), str(k * k), str(min_v + k)])
        items.append(mcq(f"What is the minimum value of f(x) = x^2 - {2*k}x + {k*k + 3*k} for x ∈ R?", M_AOD, opts2, idx2, f"f(x) = (x - {k})^2 + {min_v} >= {min_v}."))

    # --- 7. INTEGRALS (~65 MCQs) ---
    int_base = [
        ("∫ (1 / (sin^2 x cos^2 x)) dx is equal to:", M_INT,
         ["tan x - cot x + C", "tan x + cot x + C", "tan x cot x + C", "tan^2 x - cot^2 x + C"], 0, "Write 1 = sin^2 x + cos^2 x => ∫(sec^2 x + cosec^2 x)dx = tan x - cot x + C."),
        ("∫ (e^x (sin x + cos x)) dx is equal to:", M_INT,
         ["e^x sin x + C", "e^x cos x + C", "-e^x sin x + C", "e^x (sin x - cos x) + C"], 0, "∫ e^x(f(x) + f'(x))dx = e^x f(x) + C with f(x) = sin x."),
        ("∫ (e^x (1/x - 1/x^2)) dx is equal to:", M_INT,
         ["e^x / x + C", "-e^x / x + C", "e^x / x^2 + C", "x e^x + C"], 0, "f(x) = 1/x, f'(x) = -1/x^2 => e^x/x + C."),
        ("∫ (cos 2x / (sin x + cos x)^2) dx equals:", M_INT,
         ["log|sin x + cos x| + C", "-log|sin x + cos x| + C", "1/(sin x + cos x) + C", "tan x + C"], 0, "cos 2x = (cos x - sin x)(cos x + sin x)."),
        ("∫ (1 / (x + x log x)) dx equals:", M_INT,
         ["log|1 + log x| + C", "log|x| + C", "(1 + log x)^2 / 2 + C", "1 / (1 + log x) + C"], 0, "Put 1 + log x = t => dt = dx/x."),
        ("∫_{-π/2}^{π/2} sin^7 x dx is equal to:", M_INT,
         ["0", "1", "2/7", "-1"], 0, "sin^7 x is an odd function on symmetric interval [-π/2, π/2]."),
        ("∫_{-1}^{1} x^3 cos^2 x dx is equal to:", M_INT,
         ["0", "2", "1/2", "-1/2"], 0, "Odd integrand on [-1, 1] integrates to 0."),
        ("∫_{0}^{π/2} (√sin x / (√sin x + √cos x)) dx equals:", M_INT,
         ["π/4", "π/2", "π", "0"], 0, "King's property: 2I = ∫_0^{π/2} 1 dx = π/2 => I = π/4."),
        ("∫_{0}^{π/2} log(tan x) dx is equal to:", M_INT,
         ["0", "π/2", "π/4", "1"], 0, "King's property: I = ∫ log(cot x) = -I => 2I = 0 => I = 0."),
        ("∫ (1 / √(9 - 25x^2)) dx is equal to:", M_INT,
         ["(1/5) sin^-1(5x/3) + C", "sin^-1(5x/3) + C", "(1/3) sin^-1(5x/3) + C", "(1/5) cos^-1(5x/3) + C"], 0, "Put 5x = t => (1/5) ∫ dt/√(3^2 - t^2)."),
        ("∫ (dx / (e^x + e^-x)) is equal to:", M_INT,
         ["tan^-1(e^x) + C", "tan^-1(e^-x) + C", "log(e^x + e^-x) + C", "e^x + C"], 0, "Multiply top and bottom by e^x; put e^x = t."),
        ("∫ (sec^2 x / (1 + tan^2 x)) dx equals:", M_INT,
         ["x + C", "tan x + C", "sec x + C", "log|tan x| + C"], 0, "1 + tan^2 x = sec^2 x => integrand = 1."),
        ("∫_{0}^{1} (dx / (1 + x^2)) equals:", M_INT,
         ["π/4", "π/2", "π/3", "1"], 0, "[tan^-1 x]_0^1 = π/4."),
        ("∫_{1}^{√3} (dx / (1 + x^2)) equals:", M_INT,
         ["π/12", "π/6", "π/4", "π/3"], 0, "tan^-1(√3) - tan^-1(1) = π/3 - π/4 = π/12."),
        ("∫ (10x^9 + 10^x log_e 10) / (x^10 + 10^x) dx equals:", M_INT,
         ["log|x^10 + 10^x| + C", "10^x - x^10 + C", "10^x + x^10 + C", "(10x^9 + 10^x)^-1 + C"], 0, "Numerator is exact derivative of denominator."),
    ]
    for q, ch, opts, idx, sol in int_base:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized Integrals (50 items)
    for k in range(1, 26):
        # ∫_0^a (3x^2 + 2kx) dx = a^3 + k a^2 (use a = 2 -> 8 + 4k)
        val1 = 8 + 4 * k
        opts1, idx1 = _uniq_opts(str(val1), [str(val1 + 4), str(val1 - 2), str(4 * k)])
        items.append(mcq(f"Evaluate the definite integral ∫_0^2 (3x^2 + {2*k}x) dx:", M_INT, opts1, idx1, f"[x^3 + {k}x^2]_0^2 = 8 + {4*k} = {val1}."))

        # ∫_0^{π/2} sin^{2k+1}(x) / (sin^{2k+1}(x) + cos^{2k+1}(x)) dx = π/4 -> vary upper limit:
        # ∫_0^a (x + k) dx = a^2/2 + ka -> use a = 2*m or a = 4 -> 8 + 4k
        # Or ∫_1^2 (k / x^2) dx = k/2 -> let's use even k or integer: ∫_1^2 (2k / x^2) dx = k
        opts2, idx2 = _uniq_opts(str(k), [str(2 * k), str(k + 1), str(4 * k)])
        items.append(mcq(f"What is the value of ∫_1^2 ({2*k} / x^2) dx?", M_INT, opts2, idx2, f"[-{2*k}/x]_1^2 = -{k} - (-{2*k}) = {k}."))

    # --- 8. APPLICATIONS OF INTEGRALS (~40 MCQs) ---
    aoi_base = [
        ("The area bounded by the curve y = x^2, the x-axis, and the lines x = 0 and x = 3 is:", M_AOI,
         ["9 sq. units", "27 sq. units", "3 sq. units", "9/2 sq. units"], 0, "∫_0^3 x^2 dx = [x^3/3]_0^3 = 9."),
        ("The area of the circle x^2 + y^2 = 16 in the first quadrant is:", M_AOI,
         ["4π sq. units", "16π sq. units", "8π sq. units", "2π sq. units"], 0, "(1/4)πr^2 = (1/4)π(16) = 4π."),
        ("The area bounded by the ellipse x^2/9 + y^2/4 = 1 is:", M_AOI,
         ["6π sq. units", "36π sq. units", "12π sq. units", "3π sq. units"], 0, "πab = π(3)(2) = 6π."),
        ("The area enclosed by the curve y = sin x, the x-axis, from x = 0 to x = π is:", M_AOI,
         ["2 sq. units", "1 sq. unit", "4 sq. units", "0 sq. units"], 0, "∫_0^π sin x dx = [-cos x]_0^π = 1 - (-1) = 2."),
        ("The area bounded by y = cos x, the x-axis, from x = 0 to x = 2π is:", M_AOI,
         ["4 sq. units", "0 sq. units", "2 sq. units", "1 sq. unit"], 0, "4 × ∫_0^{π/2} cos x dx = 4(1) = 4."),
        ("The area of the region bounded by the line y = 2x, the x-axis, and x = 3 is:", M_AOI,
         ["9 sq. units", "6 sq. units", "18 sq. units", "3 sq. units"], 0, "∫_0^3 2x dx = [x^2]_0^3 = 9."),
        ("The area bounded by the parabola y^2 = 4x and its latus rectum x = 1 is:", M_AOI,
         ["8/3 sq. units", "4/3 sq. units", "16/3 sq. units", "2/3 sq. units"], 0, "2 ∫_0^1 2√x dx = 4(2/3)[x^(3/2)]_0^1 = 8/3."),
        ("The area of the region bounded by x = y^2, the y-axis, y = 1 and y = 2 is:", M_AOI,
         ["7/3 sq. units", "8/3 sq. units", "1/3 sq. units", "4/3 sq. units"], 0, "∫_1^2 y^2 dy = (8 - 1)/3 = 7/3."),
    ]
    for q, ch, opts, idx, sol in aoi_base:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized AOI (32 items)
    for r in range(2, 18):
        # Circle x^2 + y^2 = r^2 total area = r^2 π
        ans1 = f"{r*r}π sq. units"
        opts1, idx1 = _uniq_opts(ans1, [f"{2*r}π sq. units", f"{r}π sq. units", f"{r*r//2}π sq. units"])
        items.append(mcq(f"The total area enclosed by the circle x^2 + y^2 = {r*r} is:", M_AOI, opts1, idx1, f"Radius r = {r}, so area = πr^2 = {r*r}π sq. units."))

        # Line y = 2x from x = 0 to x = r -> r^2
        ans2 = f"{r*r} sq. units"
        opts2, idx2 = _uniq_opts(ans2, [f"{2*r} sq. units", f"{r*r*2} sq. units", f"{r} sq. units"])
        items.append(mcq(f"The area bounded by the line y = 2x, the x-axis, and the ordinates x = 0 and x = {r} is:", M_AOI, opts2, idx2, f"∫_0^{r} 2x dx = [x^2]_0^{r} = {r*r} sq. units."))

    # --- 9. DIFFERENTIAL EQUATIONS (~55 MCQs) ---
    de_base = [
        ("The order and degree of the differential equation (d^2y/dx^2)^3 + (dy/dx)^2 + sin(dy/dx) + 1 = 0 are:", M_DE,
         ["Order 2, degree not defined", "Order 2, degree 3", "Order 3, degree 2", "Order 2, degree 1"], 0, "Highest derivative is d^2y/dx^2 (order 2); not a polynomial in dy/dx due to sin(dy/dx), so degree not defined."),
        ("The order and degree of the differential equation d^2y/dx^2 + 3(dy/dx)^2 = x^2 log(d^2y/dx^2) are:", M_DE,
         ["Order 2, degree not defined", "Order 2, degree 1", "Order 2, degree 2", "Order 1, degree 2"], 0, "log(d^2y/dx^2) makes it non-polynomial in derivatives."),
        ("The order of the differential equation 2x^2 (d^2y/dx^2) - 3(dy/dx) + y = 0 is:", M_DE,
         ["2", "1", "3", "0"], 0, "Highest derivative is second order."),
        ("The integrating factor of the differential equation (dy/dx) + y tan x = sec x is:", M_DE,
         ["sec x", "cos x", "tan x", "e^(tan x)"], 0, "IF = e^(∫ tan x dx) = e^(log|sec x|) = sec x."),
        ("The integrating factor of the differential equation x (dy/dx) - y = 2x^2 (x > 0) is:", M_DE,
         ["1/x", "x", "-1/x", "x^2"], 0, "Standard form: y' - (1/x)y = 2x => IF = e^(-∫ dx/x) = 1/x."),
        ("The integrating factor of (1 + x^2) (dy/dx) + 2xy = 4x^2 is:", M_DE,
         ["1 + x^2", "1/(1 + x^2)", "log(1 + x^2)", "e^(x^2)"], 0, "Standard form: y' + (2x/(1+x^2))y = 4x^2/(1+x^2) => IF = e^(log(1+x^2)) = 1 + x^2."),
        ("The general solution of the differential equation dy/dx = e^(x + y) is:", M_DE,
         ["e^x + e^-y = C", "e^x + e^y = C", "e^-x + e^y = C", "e^(x+y) = C"], 0, "e^-y dy = e^x dx => -e^-y = e^x + C1 => e^x + e^-y = C."),
        ("The number of arbitrary constants in the general solution of a differential equation of fourth order is:", M_DE,
         ["4", "3", "2", "0"], 0, "General solution of n-th order DE has n arbitrary constants."),
        ("The number of arbitrary constants in a particular solution of a differential equation of third order is:", M_DE,
         ["0", "3", "1", "2"], 0, "Particular solution has all arbitrary constants determined (0 remaining)."),
        ("The general solution of dy/dx = y/x (x > 0, y > 0) is:", M_DE,
         ["y = Cx", "xy = C", "y = C e^x", "y^2 = Cx"], 0, "dy/y = dx/x => log y = log x + log C => y = Cx."),
        ("Which of the following is a homogeneous differential equation?", M_DE,
         ["(x^2 + y^2) dx - 2xy dy = 0", "(x + y + 1) dx - dy = 0", "y dx + (x^2 + y) dy = 0", "dy/dx = sin x + y"], 0, "Both numerator and denominator are homogeneous of degree 2."),
        ("The general solution of (dy/dx) + y = 1 (y ≠ 1) is:", M_DE,
         ["log|1 - y| = -x + C", "log|y| = x + C", "y = 1 + Ce^x", "y = x + C"], 0, "dy/(1-y) = dx => -log|1-y| = x + C1."),
        ("The integrating factor of (dy/dx) + (2/x) y = x^2 (x > 0) is:", M_DE,
         ["x^2", "2 log x", "1/x^2", "e^(2x)"], 0, "IF = e^(∫ 2/x dx) = e^(2 log x) = x^2."),
        ("The integrating factor of (dy/dx) - y = cos x is:", M_DE,
         ["e^-x", "e^x", "sin x", "e^(cos x)"], 0, "IF = e^(∫ (-1) dx) = e^-x."),
        ("The degree of the differential equation (d^3y/dx^3)^2 + (d^2y/dx^2)^3 + (dy/dx)^4 + y^5 = 0 is:", M_DE,
         ["2", "3", "4", "5"], 0, "Highest-order derivative is d^3y/dx^3, raised to power 2."),
    ]
    for q, ch, opts, idx, sol in de_base:
        items.append(mcq(q, ch, opts, idx, sol))

    # Parameterized DE (40 items)
    for k in range(1, 21):
        # Sum of order and degree of (d^{k+1}y / dx^{k+1})^2 + (dy/dx)^5 = 0 -> (k+1) + 2 = k + 3
        order = k + 1
        deg = 2
        ans1 = order + deg
        opts1, idx1 = _uniq_opts(str(ans1), [str(order + 5), str(order), str(ans1 + 1)])
        items.append(mcq(f"Find the sum of the order and degree of the differential equation (d^{order}y / dx^{order})^2 + (dy/dx)^5 + y = 0:", M_DE, opts1, idx1, f"Order = {order}, Degree = 2 => sum = {ans1}."))

        # IF of dy/dx + (k/x) y = x^3 -> x^k
        ans2 = f"x^{k}" if k > 1 else "x"
        opts2, idx2 = _uniq_opts(ans2, [f"x^{k+1}", f"e^({k}x)", f"1/x^{k}"])
        items.append(mcq(f"The integrating factor of the linear differential equation dy/dx + ({k}/x)y = x^3 (x > 0) is:", M_DE, opts2, idx2, f"IF = e^(∫ ({k}/x) dx) = e^({k} log x) = {ans2}."))

    return items
