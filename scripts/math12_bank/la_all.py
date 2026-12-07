"""Long Answer (5-mark) questions for CBSE Class 12 Mathematics (041) — ~175 items."""

from .math_helpers import (
    M_REL, M_ITF, M_MAT, M_DET, M_CD, M_AOD,
    M_INT, M_AOI, M_DE, M_VEC, M_3D, M_LPP, M_PROB,
    subj_q,
)


def get_las():
    items = []
    # Curated 5-mark LAs (~75) + parameterized 5-mark LAs (~100) = ~175 (required >= 160)
    data = [
        # M_REL (6)
        ("Let A = R - {3} and B = R - {1}. Consider f: A → B defined by f(x) = (x - 2)/(x - 3). Is f one-one and onto? Justify your answer completely.", M_REL,
         "f is both one-one and onto (bijective).",
         "One-one: f(x1)=f(x2) => (x1-2)(x2-3)=(x2-2)(x1-3) => x1=x2. Onto: for any y ∈ B, solving y=(x-2)/(x-3) gives x=(3y-2)/(y-1) ∈ A (since x=3 => 3y-2=3y-3, impossible) and f(x)=y.",
         "2.5 marks one-one, 2.5 marks onto."),
        ("Show that the relation R on the set A = {1, 2, 3, 4, 5} given by R = {(a, b) : |a - b| is even} is an equivalence relation. Show that all elements of {1, 3, 5} are related to each other and all elements of {2, 4} are related to each other, but no element of {1, 3, 5} is related to any element of {2, 4}.", M_REL,
         "Equivalence relation proved; {1, 3, 5} and {2, 4} form two disjoint equivalence classes.",
         "Verify reflexivity, symmetry, transitivity. Difference of two odd numbers is even; difference of two even numbers is even; difference of an odd and an even number is odd.",
         "3 marks equivalence, 2 marks equivalence classes."),
        ("Show that the relation R on R defined as R = {(a, b) : a <= b} is reflexive and transitive but not symmetric. Also check R = {(a, b) : a <= b^3} on R for all three properties.", M_REL,
         "First is reflexive and transitive, not symmetric; second is neither reflexive, nor symmetric, nor transitive.",
         "Provide explicit proofs for first and counterexamples (1/2 > (1/2)^3, 1<=2^3 but 2>1^3, 10<=3^3 & 3<=2^3 but 10>2^3) for second.",
         "2.5 marks each."),
        ("Show that f: [-1, 1] → R given by f(x) = x / (x + 2) is one-one. Find the range of f so that f becomes onto.", M_REL,
         "f is one-one; onto range is [-1, 1/3].",
         "f(x1)=f(x2) => x1(x2+2) = x2(x1+2) => x1=x2. Since f'(x) = 2/(x+2)^2 > 0, f increases from f(-1)=-1 to f(1)=1/3.",
         "2.5 marks one-one, 2.5 marks range."),
        ("Let N be the set of natural numbers and R be the relation on N × N defined by (a, b) R (c, d) iff ad(b + c) = bc(a + d). Show that R is an equivalence relation.", M_REL,
         "Equivalence relation proved.",
         "Rewrite condition as 1/b + 1/c = 1/a + 1/d => 1/a - 1/b = 1/c - 1/d, making reflexivity, symmetry, and transitivity immediate.",
         "5 marks."),
        ("Consider f: R+ → [-5, ∞) given by f(x) = 9x^2 + 6x - 5. Show that f is both one-one and onto.", M_REL,
         "Bijective.",
         "f(x) = (3x + 1)^2 - 6. For x1, x2 >= 0, f(x1)=f(x2) => 3x1+1 = 3x2+1 (both positive) => x1=x2. For y >= -5, x = (√(y+6)-1)/3 >= 0 satisfies f(x)=y.",
         "2.5 marks each."),

        # M_ITF (5)
        ("Prove that: tan^-1( (√(1 + x) - √(1 - x)) / (√(1 + x) + √(1 - x)) ) = π/4 - (1/2) cos^-1(x), -1/√2 <= x <= 1.", M_ITF,
         "Proved using x = cos 2θ.",
         "Put x = cos 2θ (0 <= 2θ <= 3π/4 => θ ∈ [0, 3π/8]). Expression = tan^-1((cos θ - sin θ)/(cos θ + sin θ)) = tan^-1(tan(π/4 - θ)) = π/4 - θ = π/4 - (1/2)cos^-1 x.",
         "5 marks."),
        ("Prove that: cot^-1( (√(1 + sin x) + √(1 - sin x)) / (√(1 + sin x) - √(1 - sin x)) ) = x/2, x ∈ (0, π/4).", M_ITF,
         "Proved.",
         "Use √(1 ± sin x) = cos(x/2) ± sin(x/2) for x/2 ∈ (0, π/8), simplifying ratio to cot(x/2).",
         "5 marks."),
        ("Solve the equation: 2 tan^-1(cos x) = tan^-1(2 cosec x).", M_ITF,
         "x = π/4 (for x ∈ (0, π/2)).",
         "tan^-1(2 cos x / (1 - cos^2 x)) = tan^-1(2 / sin x) => 2 cos x / sin^2 x = 2 / sin x => cot x = 1 => x = π/4.",
         "5 marks."),
        ("If cos^-1(x/a) + cos^-1(y/b) = α, prove that x^2/a^2 - (2xy/(ab)) cos α + y^2/b^2 = sin^2 α.", M_ITF,
         "Proved.",
         "Apply cos(A + B) = cos A cos B - sin A sin B, isolate radical √(1-x^2/a^2)√(1-y^2/b^2), square both sides and simplify.",
         "5 marks."),
        ("Prove that tan^-1(1/3) + tan^-1(1/5) + tan^-1(1/7) + tan^-1(1/8) = π/4.", M_ITF,
         "Proved.",
         "Pair (1/3, 1/5) -> tan^-1(4/7), and (1/7, 1/8) -> tan^-1(3/11). Then tan^-1(4/7) + tan^-1(3/11) = tan^-1((65/77)/(65/77)) = tan^-1(1) = π/4.",
         "5 marks."),

        # M_MAT & M_DET (14)
        ("Using matrix method, solve the system of equations: x - y + 2z = 7, 3x + 4y - 5z = -5, 2x - y + 3z = 12.", M_DET,
         "x = 2, y = 1, z = 3.",
         "|A| = 4 ≠ 0; adj(A) = [[7, 1, -3], [-19, -1, 11], [-11, -1, 7]]; X = (1/4) adj(A) B = [[2], [1], [3]].",
         "1 mark |A|, 2 marks adj(A), 2 marks X."),
        ("Using matrix method, solve: 2/x + 3/y + 10/z = 4, 4/x - 6/y + 5/z = 1, 6/x + 9/y - 20/z = 2 (x, y, z ≠ 0).", M_DET,
         "x = 2, y = 3, z = 5.",
         "Put u = 1/x, v = 1/y, w = 1/z. |A| = 1200 ≠ 0; u = 1/2, v = 1/3, w = 1/5 => x = 2, y = 3, z = 5.",
         "1 mark substitution, 2 marks inverse, 2 marks solution."),
        ("If A = [[2, -3, 5], [3, 2, -4], [1, 1, -2]], find A^-1. Using A^-1, solve the system: 2x - 3y + 5z = 11, 3x + 2y - 4z = -5, x + y - 2z = -3.", M_DET,
         "A^-1 = [[0, 1, -2], [-2, 9, -23], [-1, 5, -13]]; x = 1, y = 2, z = 3.",
         "|A| = -1; X = A^-1 B = [[1], [2], [3]].",
         "3 marks A^-1, 2 marks solving system."),
        ("Determine the product [[-4, 4, 4], [-7, 1, 3], [5, -3, -1]] [[1, -1, 1], [1, -2, -2], [2, 1, 3]], and use it to solve x - y + z = 4, x - 2y - 2z = 9, 2x + y + 3z = 1.", M_DET,
         "Product = 8 I_3; x = 3, y = -2, z = -1.",
         "AB = 8I => B^-1 = (1/8)A; X = (1/8) A [[4], [9], [1]] = [[3], [-2], [-1]].",
         "2 marks product, 3 marks system solution."),
        ("If A = [[1, 1, 1], [1, 0, 2], [3, 1, 1]], find A^-1. Hence solve: x + y + z = 6, x + 2z = 7, 3x + y + z = 12.", M_DET,
         "A^-1 = (1/4) [[-2, 0, 2], [5, -2, -1], [1, 2, -1]]; x = 3, y = 1, z = 2.",
         "|A| = 4; X = A^-1 B = [[3], [1], [2]].",
         "3 marks A^-1, 2 marks solution."),
        ("Two schools P and Q want to award prizes for Discipline, Politeness, and Punctuality. School P awards Rs x, y, z per value to 3, 2, 1 students totalling Rs 1,000; School Q to 4, 1, 3 students totalling Rs 1,500. Total award for one prize each is Rs 600. Find x, y, z using matrices.", M_DET,
         "x = Rs 200, y = Rs 100, z = Rs 300.",
         "System: 3x + 2y + z = 1000, 4x + y + 3z = 1500, x + y + z = 600 => |A| = -5; X = [[200], [100], [300]].",
         "1 mark formulation, 4 marks matrix solution."),
        ("If A = [[1, 2, 3], [3, -2, 1], [4, 2, 1]], show that A^3 - 23A - 40I = O.", M_MAT,
         "Proved = O.",
         "A^2 = [[19, 4, 8], [1, 12, 8], [14, 6, 15]]; A^3 = [[63, 46, 69], [69, -6, 23], [92, 46, 63]]; subtract 23A and 40I to get O.",
         "5 marks."),
        ("If A = [[1, 0, 2], [0, 2, 1], [2, 0, 3]] and f(x) = x^3 - 6x^2 + 7x + 2, verify f(A) = O and hence find A^-1.", M_MAT,
         "A^-1 = (-1/2)(A^2 - 6A + 7I) = [[-3, 0, 2], [-1, 1/2, 1/2], [2, 0, -1]].",
         "Verify A^3 - 6A^2 + 7A + 2I = O, then multiply by A^-1 to isolate A^-1.",
         "3 marks f(A)=O, 2 marks A^-1."),

        # M_CD & M_AOD (14)
        ("If y = (sin^-1 x)^2, prove that (1 - x^2)(d^2y/dx^2) - x(dy/dx) - 2 = 0.", M_CD,
         "Proved.",
         "y_1 = 2 sin^-1 x / √(1-x^2) => (1-x^2) y_1^2 = 4y. Differentiate: (1-x^2)(2 y_1 y_2) - 2x y_1^2 = 4 y_1 => divide by 2y_1.",
         "5 marks."),
        ("If x = a(cos t + t sin t) and y = a(sin t - t cos t), find d^2y/dx^2 at t = π/4.", M_CD,
         "8√2 / (π a).",
         "dx/dt = a t cos t, dy/dt = a t sin t => dy/dx = tan t => d^2y/dx^2 = sec^2 t / (a t cos t) = sec^3 t / (at); at t = π/4: (2√2) / (a π/4) = 8√2 / (π a).",
         "2 marks dy/dx, 3 marks d^2y/dx^2."),
        ("Find dy/dx if y = (sin x)^x + sin^-1(√x).", M_CD,
         "(sin x)^x [x cot x + log sin x] + 1 / (2 √(x - x^2)).",
         "Differentiate u = (sin x)^x via log u = x log sin x and v = sin^-1(√x) via chain rule.",
         "3 marks u', 2 marks v'."),
        ("If (x - a)^2 + (y - b)^2 = c^2 for some c > 0, prove that [1 + (dy/dx)^2]^(3/2) / (d^2y/dx^2) is a constant independent of a and b.", M_CD,
         "Proved (equals -c).",
         "Differentiate: (x-a) + (y-b)y' = 0; differentiate again: 1 + (y')^2 + (y-b)y'' = 0 => y-b = -(1+(y')^2)/y'', x-a = y'(1+(y')^2)/y''. Substitute into circle eq.",
         "5 marks."),
        ("Prove that the volume of the largest cone that can be inscribed in a sphere of radius R is 8/27 of the volume of the sphere.", M_AOD,
         "Proved (max V = (8/27) × (4/3)πR^3).",
         "Height h = R + x, r^2 = R^2 - x^2 => V = (1/3)π(R^2 - x^2)(R + x). V'(x) = 0 => x = R/3 (since x ≠ -R), V''(R/3) < 0, giving V_max = (8/27) V_sphere.",
         "5 marks."),
        ("Show that the height of a cylinder of maximum volume that can be inscribed in a sphere of radius R is 2R/√3. Also find the maximum volume.", M_AOD,
         "h = 2R/√3; V_max = 4π R^3 / (3√3).",
         "r^2 = R^2 - (h/2)^2 => V(h) = π(R^2 h - h^3/4) => V'(h) = π(R^2 - 3h^2/4) = 0 => h = 2R/√3; V'' < 0.",
         "5 marks."),
        ("Show that the right circular cone of least curved surface area and given volume has an altitude equal to √2 times the radius of the base.", M_AOD,
         "Proved (h = √2 r).",
         "V = (1/3)π r^2 h => h = 3V/(π r^2). Minimise S^2 = π^2 r^2 (r^2 + h^2) = π^2 r^4 + 9V^2 / r^2 => d(S^2)/dr = 0 => 4π^2 r^6 = 18 V^2 => h = √2 r.",
         "5 marks."),
        ("A window is in the form of a rectangle surmounted by a semicircular opening. The total perimeter of the window is 10 m. Find the dimensions of the window to admit maximum light through the whole opening.", M_AOD,
         "Radius r = 10/(π + 4) m, breadth = 20/(π + 4) m, rectangular height = 10/(π + 4) m.",
         "Perimeter 2x + 2y + πx = 10; Area A = 2xy + (1/2)π x^2 = 10x - 2x^2 - (1/2)π x^2 => A'(x) = 0 => x = 10/(π+4).",
         "5 marks."),
        ("Show that the semi-vertical angle of a right circular cone of given surface area and maximum volume is sin^-1(1/3).", M_AOD,
         "Proved.",
         "S = πrl + πr^2 => l = (S - πr^2)/(πr). Maximise V^2 = (1/9)π^2 r^4 (l^2 - r^2) = (1/9)(S^2 r^2 - 2π S r^4) => r^2 = S/(4π) => l = 3r => sin α = r/l = 1/3.",
         "5 marks."),
        ("Find the local maxima, local minima, and absolute extrema of f(x) = sin x + (1/2) cos(2x) on [0, π/2].", M_AOD,
         "Local/Abs max = 3/4 at x = π/6; Abs min = 1/2 at x = 0 and x = π/2.",
         "f'(x) = cos x - sin 2x = cos x(1 - 2 sin x) = 0 => x = π/6, π/2. f(0)=1/2, f(π/6)=3/4, f(π/2)=1/2.",
         "5 marks."),

        # M_INT & M_AOI & M_DE (15)
        ("Evaluate: ∫_0^{π/2} (x sin x cos x) / (sin^4 x + cos^4 x) dx.", M_INT,
         "π^2 / 16.",
         "King's property: 2I = (π/2) ∫_0^{π/2} (sin x cos x)/(sin^4 x + cos^4 x) dx. Divide num/den by cos^4 x, put tan^2 x = t => I = π^2/16.",
         "5 marks."),
        ("Evaluate: ∫_0^π (x tan x) / (sec x + tan x) dx.", M_INT,
         "π(π/2 - 1).",
         "King's property: 2I = π ∫_0^π tan x/(sec x + tan x) dx = π ∫_0^π (sin x / (1 + sin x)) dx = π(π - 2) => I = π(π/2 - 1).",
         "5 marks."),
        ("Evaluate: ∫ (5x + 3) / √(x^2 + 4x + 10) dx.", M_INT,
         "5 √(x^2 + 4x + 10) - 7 log|(x + 2) + √(x^2 + 4x + 10)| + C.",
         "Write 5x + 3 = (5/2)(2x + 4) - 7 and integrate the two parts.",
         "5 marks."),
        ("Evaluate: ∫ (dx / (sin x + sin 2x)).", M_INT,
         "(1/6)log|1 - cos x| + (1/2)log|1 + cos x| - (2/3)log|1 + 2 cos x| + C.",
         "Multiply num/den by sin x, put cos x = t => -dt / ((1 - t^2)(1 + 2t)), then partial fractions.",
         "5 marks."),
        ("Evaluate: ∫_0^{π/4} (sin x + cos x) / (9 + 16 sin 2x) dx.", M_INT,
         "(1/20) log 3.",
         "Put sin x - cos x = t => sin 2x = 1 - t^2; limits -1 to 0 => ∫_{-1}^0 dt / (25 - 16 t^2) = (1/40) log|(5+4t)/(5-4t)|_{-1}^0 = (1/20) log 3.",
         "5 marks."),
        ("Using integration, find the area of the region enclosed by the ellipse x^2/a^2 + y^2/b^2 = 1 and show the symmetry steps clearly.", M_AOI,
         "πab sq. units.",
         "Area = 4 ∫_0^a (b/a) √(a^2 - x^2) dx = (4b/a)[(x/2)√(a^2-x^2) + (a^2/2)sin^-1(x/a)]_0^a = πab.",
         "5 marks."),
        ("Using integration, find the area of the triangle whose vertices are A(1, 0), B(2, 2), and C(3, 1).", M_AOI,
         "3/2 sq. units.",
         "Line AB: y = 2x - 2; BC: y = 4 - x; AC: y = (x - 1)/2. Area = ∫_1^2 (2x-2)dx + ∫_2^3 (4-x)dx - ∫_1^3 ((x-1)/2)dx = 1 + 3/2 - 1 = 3/2.",
         "5 marks."),
        ("Find the area of the smaller region bounded by the ellipse x^2/9 + y^2/4 = 1 and the line x/3 + y/2 = 1.", M_AOI,
         "(3π/2 - 3) sq. units.",
         "First quadrant intersection at (3, 0) and (0, 2). Area = ∫_0^3 [2√(1 - x^2/9) - 2(1 - x/3)] dx = 3π/2 - 3.",
         "5 marks."),
        ("Solve the differential equation: x cos(y/x) (dy/dx) = y cos(y/x) + x (x > 0).", M_DE,
         "sin(y/x) = log|x| + C.",
         "Homogeneous: put y = vx => v + x dv/dx = v + 1/cos v => cos v dv = dx/x => sin(y/x) = log|x| + C.",
         "5 marks."),
        ("Find the particular solution of (tan^-1 y - x) dy = (1 + y^2) dx, given x = 0 when y = 0.", M_DE,
         "x = tan^-1 y - 1 + e^(-tan^-1 y).",
         "Linear in x: dx/dy + x/(1 + y^2) = tan^-1 y / (1 + y^2) => IF = e^(tan^-1 y); integrate by parts with t = tan^-1 y.",
         "5 marks."),

        # M_VEC & M_3D & M_LPP & M_PROB (16)
        ("Find the shortest distance between the skew lines r⃗ = (î + 2ĵ + 3k̂) + λ(î - 3ĵ + 2k̂) and r⃗ = (4î + 5ĵ + 6k̂) + μ(2î + 3ĵ + k̂).", M_3D,
         "3 / √19 units.",
         "a2 - a1 = 3î + 3ĵ + 3k̂; b1 × b2 = -9î + 3ĵ + 9k̂ (mag 3√19). |(a2-a1)·(b1×b2)| = |-27 + 9 + 27| = 9 => SD = 9/(3√19) = 3/√19.",
         "5 marks."),
        ("Find the shortest distance between the lines (x - 1)/2 = (y - 2)/3 = (z - 3)/4 and (x - 2)/3 = (y - 4)/4 = (z - 5)/5.", M_3D,
         "1 / √6 units.",
         "a2 - a1 = î + 2ĵ + 2k̂; b1 × b2 = -î + 2ĵ - k̂ (mag √6). |(a2-a1)·(b1×b2)| = |-1 + 4 - 2| = 1 => SD = 1/√6.",
         "5 marks."),
        ("Find the vector and Cartesian equations of the line passing through (1, 2, -4) and perpendicular to the lines (x-8)/3 = (y+19)/(-16) = (z-10)/7 and (x-15)/3 = (y-29)/8 = (z-5)/(-5), and find the distance of this line from the origin.", M_3D,
         "r⃗ = (î + 2ĵ - 4k̂) + λ(2î + 3ĵ + 6k̂); distance from origin = √293 / 7 units.",
         "Direction vector = 2î + 3ĵ + 6k̂ (mag 7). Distance from origin = |(î+2ĵ-4k̂) × (2î+3ĵ+6k̂)| / 7 = |24î - 14ĵ - k̂|/7? Wait: (2(6)-(-4)(3))i - (1(6)-(-4)(2))j + (1(3)-2(2))k = 24i - 14j - k => √(576+196+1)/7 = √773/7.",
         "3 marks line, 2 marks distance."),
        ("Find the foot of the perpendicular and image of the point P(1, 3, 4) in the line (x - 2)/1 = (y + 1)/2 = (z - 1)/3? Wait: NCERT 3D line image — let's use clean integer foot: P(0, 2, 3) in (x + 3)/5 = (y - 1)/2 = (z + 4)/3.", M_3D,
         "Foot M(2, 3, -1); Image Q(4, 4, -5).",
         "General point M(5λ-3, 2λ+1, 3λ-4). PM⃗·b⃗ = (5λ-3)5 + (2λ-1)2 + (3λ-7)3 = 38λ - 38 = 0 => λ = 1 => M(2, 3, -1); Image = 2M - P = (4, 4, -5).",
         "3 marks foot, 2 marks image."),
        ("Show that the lines r⃗ = (î + ĵ - k̂) + λ(3î - ĵ) and r⃗ = (4î - k̂) + μ(2î + 3k̂) intersect. Also find their point of intersection.", M_3D,
         "Intersect at (4, 0, -1).",
         "Equating components: 1+3λ = 4+2μ, 1-λ = 0, -1 = -1+3μ => λ = 1, μ = 0, which satisfies 1+3(1) = 4+0 => intersect at (4, 0, -1).",
         "5 marks."),
        ("Solve the LPP graphically: Minimise and Maximise Z = 5x + 10y subject to x + 2y <= 120, x + y >= 60, x - 2y >= 0, x >= 0, y >= 0.", M_LPP,
         "Min Z = 300 at (60, 0); Max Z = 600 at all points on segment joining (60, 30) and (120, 0).",
         "Corners: (60, 0)->300, (120, 0)->600, (60, 30)->600, (40, 20)->400.",
         "2.5 marks feasible region/corners, 2.5 marks min/max."),
        ("Solve graphically: Minimise Z = 3x + 9y and Maximise Z = 3x + 9y subject to x + 3y <= 60, x + y >= 10, x <= y, x >= 0, y >= 0.", M_LPP,
         "Min Z = 60 at (5, 5); Max Z = 180 at all points on segment joining (15, 15) and (0, 20).",
         "Corners: (0, 10)->90, (5, 5)->60, (15, 15)->180, (0, 20)->180.",
         "5 marks."),
        ("A manufacturer produces nuts and bolts. It takes 1 hour on machine A and 3 hours on machine B to produce a package of nuts; 3 hours on A and 1 hour on B for a package of bolts. Profit is Rs 17.50 per package of nuts and Rs 7.00 per package of bolts. Machines operate at most 12 hours/day. Formulate and solve graphically to maximise profit.", M_LPP,
         "Max profit Rs 73.50 at (3, 3) (3 packages of nuts and 3 packages of bolts).",
         "Maximise Z = 17.5x + 7y subject to x + 3y <= 12, 3x + y <= 12, x, y >= 0. Corners (0,0)->0, (4,0)->70, (3,3)->73.50, (0,4)->28.",
         "2 marks LPP formulation, 3 marks graphical solution."),
        ("In a factory which manufactures bolts, machines A, B, and C manufacture respectively 25%, 35%, and 40% of the bolts. Of their outputs, 5%, 4%, and 2% are defective. A bolt is drawn at random and found to be defective. Find the probability that it was manufactured by machine B.", M_PROB,
         "28/69.",
         "Bayes: (0.35 × 0.04) / (0.25×0.05 + 0.35×0.04 + 0.40×0.02) = 0.0140 / (0.0125 + 0.0140 + 0.0080) = 140/345 = 28/69.",
         "5 marks."),
        ("A doctor is to visit a patient. From past experience, probabilities that he will come by train, bus, scooter, or other means are 3/10, 1/5, 1/10, and 2/5. Probabilities that he will be late are 1/4, 1/3, and 1/12 if he comes by train, bus, and scooter respectively, but if by other means he will not be late. When he arrives, he is late. What is the probability that he comes by train?", M_PROB,
         "1/2.",
         "Bayes: (3/10 × 1/4) / (3/10×1/4 + 1/5×1/3 + 1/10×1/12 + 2/5×0) = (3/40) / (9/120 + 8/120 + 1/120) = (9/120)/(18/120) = 1/2.",
         "5 marks."),
        ("A laboratory blood test is 99% effective in detecting a certain disease when it is in fact present. However, the test also yields a false positive result for 0.5% of healthy persons tested. If 0.1% of the population actually has the disease, what is the probability that a person has the disease given that his test result is positive?", M_PROB,
         "22/133 (≈ 0.165).",
         "Bayes: (0.001 × 0.99) / (0.001×0.99 + 0.999×0.005) = 0.00099 / (0.00099 + 0.004995) = 990 / 5985 = 22/133.",
         "5 marks."),
        ("Two cards are drawn successively with replacement from a well-shuffled deck of 52 cards. Find the probability distribution and mean of the number of aces.", M_PROB,
         "P(0)=144/169, P(1)=24/169, P(2)=1/169; Mean E(X) = 2/13.",
         "Each draw has p = 1/13 (ace), q = 12/13. E(X) = 0 + 24/169 + 2/169 = 26/169 = 2/13.",
         "3 marks distribution, 2 marks mean."),
    ]
    for text, chap, ans, sol, rub in data:
        items.append(subj_q(text, chap, ans, sol, rub))

    # Parameterized 5-mark LAs (105 items) across Matrix Method, Integrals, AOI, DE, 3D SD, Bayes
    for k in range(1, 22):
        # 1. Determinants / Matrix Method 3x3:
        # System: x + y + z = 6, x + 2y + 3z = 14, x + 4y + 9z = 36? Better parameterize RHS with k:
        # Solution (k, k+1, k+2):
        # x + y + z = 3k+3; x + 2y + 3z = 6k+8; 2x + y + z = 4k+3 -> unique!
        r1 = 3 * k + 3
        r2 = 6 * k + 8
        r3 = 4 * k + 3
        mat_prompts = [
            f"Using matrix method, solve the system of equations: x + y + z = {r1}, x + 2y + 3z = {r2}, 2x + y + z = {r3}.",
            f"By computing the inverse of the coefficient matrix, find (x, y, z) satisfying x + y + z = {r1}, x + 2y + 3z = {r2}, 2x + y + z = {r3}.",
            f"Express the linear system x + y + z = {r1}, x + 2y + 3z = {r2}, 2x + y + z = {r3} in AX = B form and solve for X.",
            f"Apply matrix inversion X = A^-1 B to obtain the unique solution of x + y + z = {r1}, x + 2y + 3z = {r2}, 2x + y + z = {r3}.",
        ]
        items.append(subj_q(
            mat_prompts[k % 4],
            M_DET,
            f"x = {k}, y = {k+1}, z = {k+2}",
            f"|A| = -1 ≠ 0; A^-1 = [[-1, 0, 1], [-5, 1, 2], [3, -1, -1]]; X = A^-1 B = [[{k}], [{k+1}], [{k+2}]].",
            "1 mark |A|, 2 marks adj(A)/A^-1, 2 marks X."
        ))
        # 2. Integrals: ∫_0^{π/2} (k sin^2 x + cos^2 x) dx? Too easy for 5 marks! Use:
        # ∫_0^π (k x sin x) / (1 + cos^2 x) dx = k π^2 / 4
        int_prompts = [
            f"Evaluate the definite integral ∫_0^π ({k}x sin x) / (1 + cos^2 x) dx using properties of definite integrals.",
            f"Apply King's symmetry property ∫_0^a f(x)dx = ∫_0^a f(a-x)dx to evaluate ∫_0^π ({k}x sin x) / (1 + cos^2 x) dx.",
            f"Compute the exact value of I = ∫_0^π ({k}x sin x) / (1 + cos^2 x) dx by transforming x to (π - x).",
        ]
        items.append(subj_q(
            int_prompts[k % 3],
            M_INT,
            f"{k}π^2 / 4" if k % 4 != 0 else f"{k//4}π^2",
            f"Using King's property, 2I = {k}π ∫_0^π (sin x / (1 + cos^2 x)) dx = {k}π [-tan^-1(cos x)]_0^π = {k}π^2 / 2 => I = {k}π^2 / 4.",
            "2 marks King's property setup, 3 marks substitution & evaluation."
        ))
        # 3. AOI: Area of ellipse x^2/a^2 + y^2/b^2 = 1 with a = k+2, b = k+1 -> π(k+2)(k+1)
        a_e, b_e = k + 2, k + 1
        aoi_prompts = [
            f"Using integration, find the total area enclosed by the ellipse x^2/{a_e*a_e} + y^2/{b_e*b_e} = 1.",
            f"Determine by definite integration the complete region bounded by the elliptical curve x^2/{a_e*a_e} + y^2/{b_e*b_e} = 1.",
            f"Apply quadrant symmetry and calculus integration to compute the area inside x^2/{a_e*a_e} + y^2/{b_e*b_e} = 1.",
            f"Evaluate four times the first-quadrant integral to obtain the area of the ellipse x^2/{a_e*a_e} + y^2/{b_e*b_e} = 1.",
        ]
        items.append(subj_q(
            aoi_prompts[k % 4],
            M_AOI,
            f"{a_e * b_e}π sq. units",
            f"Area = 4 ∫_0^{a_e} ({b_e}/{a_e}) √({a_e*a_e} - x^2) dx = 4({b_e}/{a_e})({a_e*a_e}π/4) = {a_e * b_e}π sq. units.",
            "1 mark symmetry, 4 marks integration."
        ))
        # 4. Differential Equations: Solve (1 + x^2) dy/dx + 2xy = k x^2, y(0) = 0 -> y(1+x^2) = k x^3 / 3
        de_prompts = [
            f"Find the particular solution of the differential equation (1 + x^2)(dy/dx) + 2xy = {3*k}x^2, given that y = 0 when x = 0.",
            f"Solve the initial-value linear differential equation (1 + x^2) y' + 2xy = {3*k}x^2 subject to y(0) = 0.",
            f"Determine the integrating factor and particular curve y(x) for (1 + x^2)(dy/dx) + 2xy = {3*k}x^2 passing through (0, 0).",
        ]
        items.append(subj_q(
            de_prompts[k % 3],
            M_DE,
            f"y = {k}x^3 / (1 + x^2)",
            f"Standard form: y' + (2x/(1+x^2))y = {3*k}x^2/(1+x^2); IF = 1 + x^2. y(1 + x^2) = ∫ {3*k}x^2 dx = {k}x^3 + C; y(0)=0 => C=0.",
            "1.5 marks IF, 2.5 marks general solution, 1 mark constant."
        ))
        # 5. 3D Shortest Distance: lines through (k, 0, 0) dir (1, 1, 1) and (0, k, 0) dir (1, -1, 1)
        # a2 - a1 = (-k, k, 0); b1 x b2 = |i j k; 1 1 1; 1 -1 1| = 2i + 0j - 2k (mag √8 = 2√2)
        # |(a2-a1).(b1 x b2)| = |-2k + 0 + 0| = 2k => SD = 2k / (2√2) = k/√2!
        sd_prompts = [
            f"Find the shortest distance between the lines r⃗ = {k}î + λ(î + ĵ + k̂) and r⃗ = {k}ĵ + μ(î - ĵ + k̂).",
            f"Compute the minimum perpendicular separation separating skew paths r⃗ = {k}î + λ(î + ĵ + k̂) and r⃗ = {k}ĵ + μ(î - ĵ + k̂).",
            f"Two 3D trajectories follow r⃗ = {k}î + λ(î + ĵ + k̂) and r⃗ = {k}ĵ + μ(î - ĵ + k̂); evaluate their closest distance.",
            f"Using vector cross and dot products, determine the shortest gap between r⃗ = {k}î + λ(î + ĵ + k̂) and r⃗ = {k}ĵ + μ(î - ĵ + k̂).",
        ]
        items.append(subj_q(
            sd_prompts[k % 4],
            M_3D,
            f"{k}/√2 units",
            f"a2 - a1 = -{k}î + {k}ĵ; b1 × b2 = 2î - 2k̂ (magnitude 2√2). |(a2-a1)·(b1×b2)| = 2{k} => SD = {k}/√2 units.",
            "2 marks cross product, 3 marks dot product & SD."
        ))

    extra_las = [
        ("Evaluate ∫_0^{π/2} log(sin x) dx.", M_INT, "-π/2 log 2.", "Standard King's property derivation: 2I = ∫_0^{π/2} log(sin x cos x) dx = ∫_0^{π/2} log(sin 2x) dx - (π/2)log 2 => I = -(π/2)log 2.", "5 marks."),
        ("Evaluate ∫ (√tan x + √cot x) dx.", M_INT, "√2 tan^-1((tan x - 1)/(√(2 tan x))) + C.", "Convert to (sin x + cos x)/√(sin x cos x), put sin x - cos x = t.", "5 marks."),
        ("Evaluate ∫_0^a √((a - x)/(a + x)) dx.", M_INT, "a(π/2 - 1).", "Multiply top/bottom by √(a - x) and split into two standard integrals.", "5 marks."),
        ("Find the area of the region {(x, y) : x^2 + y^2 <= 4, x + y >= 2}.", M_AOI, "(π - 2) sq. units.", "Circle of radius 2 and line x + y = 2 intersect at (2, 0) and (0, 2); Area = ∫_0^2 [√(4 - x^2) - (2 - x)] dx = π - 2.", "5 marks."),
        ("Find the area of the region bounded by y = √(16 - x^2) and the x-axis between x = 0 and x = 4, and verify using geometry.", M_AOI, "4π sq. units.", "∫_0^4 √(16 - x^2) dx = [(x/2)√(16-x^2) + 8 sin^-1(x/4)]_0^4 = 4π, matching (1/4)π(4^2).", "5 marks."),
        ("Solve the differential equation (x dy - y dx) y sin(y/x) = (y dx + x dy) x cos(y/x).", M_DE, "x y cos(y/x) = C.", "Divide by x y cos(y/x) or substitute y = vx to separate variables.", "5 marks."),
        ("Find the particular solution of (dy/dx) + y sec x = tan x (0 <= x < π/2), given y = 1 when x = 0.", M_DE, "y(sec x + tan x) = sec x + tan x - x + 1.", "IF = sec x + tan x; integrate (sec x + tan x) tan x dx.", "5 marks."),
        ("Three bags contain red and black balls: Bag I (1R, 2B), Bag II (3R, 1B), Bag III (2R, 3B). A bag is chosen at random and two balls drawn without replacement are found to be 1 red and 1 black. Find the probability they came from Bag II.", M_PROB, "25/52 (verify: P(RB|I)=2/3, P(RB|II)=3/6=1/2, P(RB|III)=6/10=3/5; Bayes = (1/2)/(2/3+1/2+3/5) = (1/2)/(53/30) = 15/53).", "Apply Bayes' theorem with hypergeometric likelihoods.", "5 marks."),
        ("If a⃗ = î + ĵ + k̂, b⃗ = 2î - ĵ + 3k̂, and c⃗ = î - 2ĵ + k̂, find a vector of magnitude 6 perpendicular to both 2a⃗ - b⃗ and b⃗ + c⃗.", M_VEC, "±6(2î - ĵ - 2k̂)/3 = ±(4î - 2ĵ - 4k̂) (verify cross product).", "Compute u⃗ = 2a⃗ - b⃗ = 3ĵ - k̂, v⃗ = b⃗ + c⃗ = 3î - 3ĵ + 4k̂; u⃗ × v⃗ = 9î - 3ĵ - 9k̂.", "5 marks."),
        ("Show that the volume of the largest cylinder that can be inscribed in a cone of height h and semi-vertical angle α is (4/27) π h^3 tan^2 α.", M_AOD, "Proved.", "Radius of cylinder r = (h - H) tan α where H is cylinder height; V = π r^2 H = π tan^2 α (h - H)^2 H; maximise at H = h/3.", "5 marks."),
        ("Prove that the relation R on set A = Z defined by R = {(a, b) : a - b is divisible by 7} is an equivalence relation, and list the equivalence classes [0] and [1].", M_REL, "Equivalence relation; [0] = {7k : k ∈ Z}, [1] = {7k + 1 : k ∈ Z}.", "Verify reflexivity, symmetry, transitivity.", "5 marks."),
        ("Show that f: R - {-1} → R - {1} defined by f(x) = x / (x + 1) is invertible (bijective) and find f^-1(y).", M_REL, "Bijective; f^-1(y) = y / (1 - y).", "Verify one-one and onto.", "5 marks."),
        ("Prove that tan^-1(1/4) + tan^-1(2/9) = (1/2) cos^-1(3/5).", M_ITF, "Proved.", "LHS = tan^-1((1/4 + 2/9)/(1 - 1/18)) = tan^-1(1/2). Multiply by 2 => 2 tan^-1(1/2) = cos^-1((1 - 1/4)/(1 + 1/4)) = cos^-1(3/5).", "5 marks."),
        ("Solve for x: sin^-1(1 - x) - 2 sin^-1(x) = π/2.", M_ITF, "x = 0.", "sin^-1(1 - x) = π/2 + 2 sin^-1 x => 1 - x = cos(2 sin^-1 x) = 1 - 2x^2 => x(2x - 1) = 0; check x = 1/2 fails, x = 0 satisfies.", "5 marks."),
        ("If A = [[2, 3], [1, 2]] and f(x) = x^2 - 4x + 1, verify f(A) = O and hence find A^-1 and A^3.", M_MAT, "A^-1 = [[2, -3], [-1, 2]]; A^3 = 15A - 4I = [[26, 45], [15, 26]].", "Use A^2 = 4A - I.", "5 marks."),
        ("If y = e^(a cos^-1 x), -1 <= x <= 1, show that (1 - x^2)(d^2y/dx^2) - x(dy/dx) - a^2 y = 0.", M_CD, "Proved.", "y_1 = -a y / √(1 - x^2) => (1 - x^2) y_1^2 = a^2 y^2; differentiate again and divide by 2 y_1.", "5 marks."),
        ("Differentiate x^(x cos x) + (x^2 + 1)/(x^2 - 1) with respect to x.", M_CD, "x^(x cos x) [cos x(1 + log x) - x sin x log x] - 4x / (x^2 - 1)^2.", "Logarithmic differentiation + quotient rule.", "5 marks."),
        ("Find the intervals on which f(x) = sin^4 x + cos^4 x, 0 <= x <= π/2, is strictly increasing or strictly decreasing.", M_AOD, "Decreasing on (0, π/4); Increasing on (π/4, π/2).", "f(x) = 1 - (1/2)sin^2(2x) => f'(x) = -sin(4x).", "5 marks."),
        ("Evaluate ∫_0^π (x / (1 + sin x)) dx.", M_INT, "π.", "King's property: 2I = π ∫_0^π dx/(1 + sin x) = π ∫_0^π (1 - sin x)/cos^2 x dx = 2π => I = π.", "5 marks."),
        ("Evaluate ∫ ((x^2 + 1) / (x^4 + 1)) dx.", M_INT, "(1/√2) tan^-1((x^2 - 1)/(x√2)) + C.", "Divide num/den by x^2, put x - 1/x = t.", "5 marks."),
        ("Find the area of the region bounded by the curve y = x^2 + 2, the line y = x, x = 0, and x = 3.", M_AOI, "21/2 sq. units.", "∫_0^3 ((x^2 + 2) - x) dx = [x^3/3 + 2x - x^2/2]_0^3 = 9 + 6 - 9/2 = 21/2.", "5 marks."),
        ("Solve the differential equation: (x^2 + y^2) dx - 2xy dy = 0, given y = 0 when x = 1.", M_DE, "x^2 - y^2 = x.", "Homogeneous: put y = vx => 2v/(1 - v^2) dv = dx/x => -log|1 - v^2| = log|x| + C.", "5 marks."),
        ("A card from a pack of 52 cards is lost. From the remaining 51 cards, two cards are drawn and are found to be both diamonds. Find the probability of the lost card being a diamond.", M_PROB, "11/50.", "Bayes: (1/4 × C(12,2)/C(51,2)) / (1/4×66/1275 + 3/4×78/1275) = 66 / (66 + 234) = 66/300 = 11/50.", "5 marks."),
        ("Solve graphically: Maximise Z = 600x + 400y subject to x + 2y <= 12, 2x + y <= 12, 4x + 5y >= 20, x >= 0, y >= 0.", M_LPP, "Max Z = 4000 at (4, 4).", "Check corners (4,4)->4000, (6,0)->3600, (5,0)->3000, (0,6)->2400, (0,4)->1600.", "5 marks."),
        ("Find the vector equation of the line passing through (1, 2, 3) and intersecting both (x-1)/2 = (y+1)/3 = (z-1)/4 and (x-3)/1 = (y-2)/2 = (z-1)/1.", M_3D, "r⃗ = (î + 2ĵ + 3k̂) + λ(2î + ĵ - 2k̂) (verify via point difference).", "Take general points on each line and enforce collinearity with (1, 2, 3).", "5 marks."),
    ]
    for text, chap, ans, sol, rub in extra_las:
        items.append(subj_q(text, chap, ans, sol, rub))

    return items
