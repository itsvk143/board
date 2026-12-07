"""Case-Based (4-mark) questions for CBSE Class 12 Mathematics (041) — 130 items (10 per chapter)."""

from fractions import Fraction
from .math_helpers import (
    M_REL, M_ITF, M_MAT, M_DET, M_CD, M_AOD,
    M_INT, M_AOI, M_DE, M_VEC, M_3D, M_LPP, M_PROB,
    case_q,
)


def get_case_studies():
    items = []

    # 1. Relations & Functions (10)
    for k in range(1, 11):
        n_students = 3 + (k % 3)
        # Distinct contexts for R&F
        items.append(case_q(
            f"Equivalence Partitioning in School House Grouping (Set {k})", M_REL,
            f"A school divides a set A of {n_students + 2} students numbered {{1, 2, ..., {n_students + 2}}} into teams using relation R = {{(a, b) : |a - b| is divisible by {k+1}}}.",
            f"Is (1, 1) in R? Which property does this confirm?", "Yes, because |1 - 1| = 0 is divisible by any non-zero integer; confirms Reflexivity.", "0 is divisible by k+1.",
            f"If (a, b) ∈ R, why is (b, a) ∈ R?", "Because |b - a| = |a - b| is also divisible by the same integer (Symmetry).", "Modulus is symmetric.",
            f"List the equivalence class [1] in A = {{1, 2, ..., {n_students + 2}}} for divisibility by {k+1}, and state why R is transitive.",
            f"[1] = {{{', '.join(str(x) for x in range(1, n_students + 3) if (x - 1) % (k + 1) == 0)}}}. If (k+1)|(a-b) and (k+1)|(b-c), then (k+1)|((a-b)+(b-c)) = (a-c), proving transitivity.",
            "Sum of multiples is a multiple."
        ))

    # 2. Inverse Trigonometric Functions (10)
    triples = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (9, 40, 41),
               (12, 35, 37), (20, 21, 29), (11, 60, 61), (13, 84, 85), (16, 63, 65)]
    for idx, (a, b, c) in enumerate(triples, 1):
        items.append(case_q(
            f"Optical Elevation Tracking Using Inverse Trigonometry (Case {idx})", M_ITF,
            f"A surveyor places a camera at ground level observing a tower of height {a} m from a horizontal distance of {b} m (slant line-of-sight = {c} m). The elevation angle is θ = tan^-1({a}/{b}).",
            "State the principal value branch of tan^-1(x).", "(-π/2, π/2).", "Standard principal range of arctan.",
            f"Express θ in terms of sin^-1 using the triangle sides ({a}, {b}, {c}).", f"θ = sin^-1({a}/{c}).", f"sin θ = opposite/hypotenuse = {a}/{c}.",
            f"Compute the exact values of cos(sin^-1({a}/{c})) and sin(cos^-1({a}/{c})).",
            f"cos(sin^-1({a}/{c})) = {b}/{c}; sin(cos^-1({a}/{c})) = {b}/{c}.",
            f"Both use √(1 - ({a}/{c})^2) = {b}/{c}."
        ))

    # 3. Matrices (10)
    for k in range(1, 11):
        p1, p2 = 20 + 5 * k, 30 + 5 * k
        q1, q2 = 4, 5
        rev_a = q1 * p1 + q2 * p2
        items.append(case_q(
            f"Retail Inventory Revenue Matrix Analysis (Store {k})", M_MAT,
            f"A stationery store sells {q1} notebooks and {q2} pens in Morning Shift, and {q1+2} notebooks and {q2-1} pens in Evening Shift. Unit prices are Rs {p1} per notebook and Rs {p2} per pen.",
            "Write the 2 × 2 quantity matrix Q and 2 × 1 price matrix P.", f"Q = [[{q1}, {q2}], [{q1+2}, {q2-1}]], P = [[{p1}], [{p2}]].", "Rows = shifts, columns = items.",
            "What is the order of the product matrix QP?", "2 × 1.", "(2×2)(2×1) -> 2×1.",
            "Compute QP to find the total revenue in Morning and Evening shifts.",
            f"Morning = {q1}({p1}) + {q2}({p2}) = Rs {rev_a}; Evening = {q1+2}({p1}) + {q2-1}({p2}) = Rs {(q1+2)*p1 + (q2-1)*p2}.",
            "Matrix multiplication."
        ))

    # 4. Determinants (10)
    for k in range(1, 11):
        # Triangle vertices (0, 0), (k+2, 0), (1, k+3) -> Area = 1/2 * (k+2)(k+3)
        area = Fraction((k + 2) * (k + 3), 2)
        items.append(case_q(
            f"Land Plot Area & Collinearity Survey via Determinants (Plot {k})", M_DET,
            f"A civil engineer marks three boundary pillars at A(0, 0), B({k+2}, 0), and C(1, {k+3}) on a coordinate map (1 unit = 10 m).",
            "Write the 3 × 3 determinant formula for the area of triangle ABC.", f"(1/2) |det([[0, 0, 1], [{k+2}, 0, 1], [1, {k+3}, 1]])|.", "Standard vertex determinant.",
            "What condition on this determinant indicates three points are collinear?", "The determinant equals 0.", "Zero area implies collinearity.",
            f"Evaluate the area of triangle ABC in square units.",
            f"(1/2)|1 × ({k+2})({k+3})| = {area} sq. units.",
            f"Expanding along row 1 gives ({k+2})({k+3}) = {(k+2)*(k+3)}."
        ))

    # 5. Continuity & Differentiability (10)
    for k in range(1, 11):
        c_val = k + 1
        # f(x) = { a x + 1, x <= 2; k x^2 + 3, x > 2 } -> 2a + 1 = 4k + 3 => a = 2k + 1
        a_sol = 2 * k + 1
        items.append(case_q(
            f"Piecewise Speed Controller Continuity Check (Model {k})", M_CD,
            f"An automated train controller models velocity v(t) by a piecewise function: v(t) = a t + 1 for t <= 2, and v(t) = {k}t^2 + 3 for t > 2.",
            "Compute the right-hand limit (RHL) as t → 2+.", f"{4*k + 3}.", f"lim_(t->2+) ({k}t^2 + 3) = {4*k + 3}.",
            "Express the left-hand limit (LHL) as t → 2- in terms of 'a'.", "2a + 1.", "Substitute t = 2 into at + 1.",
            f"Find 'a' for continuity at t = 2, and check if v(t) is differentiable at t = 2 for this 'a'.",
            f"2a + 1 = {4*k + 3} => a = {a_sol}. At t = 2, LHD = {a_sol} and RHD = 2({k})(2) = {4*k}; since {a_sol} ≠ {4*k}, v(t) is NOT differentiable at t = 2.",
            "Continuity does not guarantee differentiability."
        ))

    # 6. Applications of Derivatives (10)
    for k in range(1, 11):
        # Open box from square sheet of side 6k cm -> cut x from corners: V(x) = x(6k - 2x)^2 -> max at x = k
        side = 6 * k
        v_max = k * (4 * k) ** 2
        items.append(case_q(
            f"Open Box Packaging Volume Optimisation (Batch {k})", M_AOD,
            f"A packaging company makes an open-top box from a square cardboard sheet of side {side} cm by cutting equal squares of side x cm from each corner and folding up the flaps.",
            "Express the volume V(x) of the box as a function of x.", f"V(x) = x({side} - 2x)^2, for 0 < x < {3*k}.", "Base side = side - 2x, height = x.",
            "Find dV/dx.", f"dV/dx = ({side} - 2x)({side} - 6x).", "Product rule + chain rule.",
            "Determine the value of x that maximises the volume and find the maximum volume.",
            f"dV/dx = 0 => x = {k} (since x = {3*k} gives V=0); V''({k}) < 0, so V_max = {k}({4*k})^2 = {v_max} cm^3.",
            "Second derivative test confirms maximum."
        ))

    # 7. Integrals (10)
    for k in range(1, 11):
        # ∫_0^{π/2} k sin^n x / (sin^n x + cos^n x) dx = k π / 4
        n_pow = k + 2
        ans = Fraction(k, 4)
        items.append(case_q(
            f"Symmetry-Based Definite Integral Evaluation (Case {k})", M_INT,
            f"In a signal-processing filter, total energy over [0, π/2] is modelled by I = ∫_0^(π/2) [ {k} sin^{n_pow}(x) / (sin^{n_pow}(x) + cos^{n_pow}(x)) ] dx.",
            "State King's property of definite integrals on [0, a].", "∫_0^a f(x) dx = ∫_0^a f(a - x) dx.", "Fundamental definite-integral symmetry.",
            "What does the integrand become when x is replaced by (π/2 - x)?", f"{k} cos^{n_pow}(x) / (cos^{n_pow}(x) + sin^{n_pow}(x)).", "sin(π/2 - x) = cos x.",
            "Add I and the transformed integral to find the exact value of I.",
            f"2I = ∫_0^(π/2) {k} dx = {k}π/2 => I = ({ans})π.",
            "Numerators add to equal denominator."
        ))

    # 8. Applications of Integrals (10)
    for k in range(1, 11):
        rad = k + 1
        items.append(case_q(
            f"Circular Archway Cross-Sectional Area (Design {k})", M_AOI,
            f"An architect designs a symmetrical circular glass window modelled by x^2 + y^2 = {rad*rad} in metres.",
            "Write y in terms of x for the upper semicircle (y >= 0).", f"y = √({rad*rad} - x^2).", "Solve for positive y.",
            "Write the definite integral representing the area in the first quadrant only.", f"∫_0^{rad} √({rad*rad} - x^2) dx.", "First quadrant limits 0 to radius.",
            "Evaluate the integral to find the total area of the circular window.",
            f"Total area = 4 [(x/2)√({rad*rad}-x^2) + ({rad*rad}/2)sin^-1(x/{rad})]_0^{rad} = 4({rad*rad}π/4) = {rad*rad}π m^2.",
            "Symmetry across all 4 quadrants."
        ))

    # 9. Differential Equations (10)
    for k in range(1, 11):
        items.append(case_q(
            f"Population / Bacterial Growth Rate Modelling (Culture {k})", M_DE,
            f"In a lab culture, the rate of growth of bacteria N(t) at any time t is proportional to the number present: dN/dt = 0.{k} N, with initial count N(0) = {100 * k}.",
            "What are the order and degree of this differential equation?", "Order = 1, Degree = 1.", "First-order linear/separable DE.",
            "Separate the variables and write the general solution.", f"N(t) = C e^(0.{k} t).", "∫ dN/N = ∫ 0.k dt.",
            f"Find the particular solution using N(0) = {100 * k}, and express N(10) in terms of e.",
            f"C = {100 * k}, so N(t) = {100 * k} e^(0.{k} t); at t = 10, N(10) = {100 * k} e^{k}.",
            "Exponential growth model."
        ))

    # 10. Vector Algebra (10)
    for k in range(1, 11):
        # Parallelogram adjacent sides a = i + k j + 0k, b = 2i + j + 2k
        # a x b = 2k i - 2j + (1 - 2k) k -> |a x b|^2 = 4k^2 + 4 + (1-2k)^2 = 8k^2 - 4k + 5
        cx, cy, cz = 2 * k, -2, 1 - 2 * k
        area_sq = cx * cx + cy * cy + cz * cz
        items.append(case_q(
            f"Robotic Arm Force & Torque Vector Analysis (Task {k})", M_VEC,
            f"Two displacement vectors forming adjacent sides of a solar panel frame are a⃗ = î + {k}ĵ and b⃗ = 2î + ĵ + 2k̂.",
            "Compute the dot product a⃗ · b⃗.", f"{2 + k}.", f"1(2) + {k}(1) + 0(2) = {2 + k}.",
            "Find the scalar projection of a⃗ on b⃗.", f"{2 + k} / 3.", f"|b⃗| = √(4 + 1 + 4) = 3.",
            "Compute a⃗ × b⃗ and find the area of the parallelogram formed by a⃗ and b⃗.",
            f"a⃗ × b⃗ = {cx}î - 2ĵ + ({cz})k̂; Area = |a⃗ × b⃗| = √{area_sq} sq. units.",
            "Cross product magnitude gives parallelogram area."
        ))

    # 11. Three-Dimensional Geometry (10)
    for k in range(1, 11):
        # Line 1: (0, 0, 0) dir (1, 1, 0); Line 2: (0, 0, k) dir (1, -1, 0) -> parallel to xy-plane, SD = k!
        items.append(case_q(
            f"Drone Flight Corridor Clearance in 3D Space (Path {k})", M_3D,
            f"Two drones fly along straight 3D lines L1: r⃗ = λ(î + ĵ) and L2: r⃗ = {k}k̂ + μ(î - ĵ) (coordinates in metres).",
            "Write the direction vectors b⃗_1 and b⃗_2 of L1 and L2.", "b⃗_1 = î + ĵ, b⃗_2 = î - ĵ.", "Coefficients of λ and μ.",
            "Are the two flight paths perpendicular to each other? Justify.", "Yes, because b⃗_1 · b⃗_2 = 1(1) + 1(-1) + 0(0) = 0.", "Zero dot product.",
            "Compute b⃗_1 × b⃗_2 and find the shortest distance between the two skew flight paths.",
            f"b⃗_1 × b⃗_2 = -2k̂ (magnitude 2); a_2 - a_1 = {k}k̂; SD = |({k}k̂) · (-2k̂)| / 2 = {k} metres.",
            "Shortest vertical separation between paths."
        ))

    # 12. Linear Programming (10)
    for k in range(1, 11):
        cap = 10 + 2 * k
        # x + y <= cap, x >= 0, y >= 0; Z = 3x + 5y -> Max at (0, cap) = 5*cap
        items.append(case_q(
            f"Workshop Production Mix Optimisation (Unit {k})", M_LPP,
            f"A small workshop produces x chairs and y tables daily. Total daily labour hours limit is x + y <= {cap} (x >= 0, y >= 0), with profit Rs 300 per chair and Rs 500 per table, so Z = 300x + 500y.",
            "List the corner points of the feasible region x + y <= {cap}, x >= 0, y >= 0.".replace("{cap}", str(cap)),
            f"(0, 0), ({cap}, 0), and (0, {cap}).", "Intercepts on axes + origin.",
            "Which theorem guarantees the maximum profit occurs at a corner point?", "Fundamental Theorem of Linear Programming (Corner Point Method).", "Bounded convex polygon.",
            "Evaluate Z at all corner points to find the optimal production mix and maximum profit.",
            f"Z(0,0)=0, Z({cap},0)=Rs {300*cap}, Z(0,{cap})=Rs {500*cap}. Maximum profit = Rs {500*cap} by producing 0 chairs and {cap} tables.",
            "Corner-point comparison."
        ))

    # 13. Probability (10)
    for k in range(1, 11):
        # Bag I: k red, (5-k)? Better: Bag I has (k+1) red, 3 black; Bag II has 2 red, (k+2) black
        r1, b1 = k + 1, 3
        r2, b2 = 2, k + 2
        p_r1 = Fraction(r1, r1 + b1)
        p_r2 = Fraction(r2, r2 + b2)
        post1 = p_r1 / (p_r1 + p_r2)
        items.append(case_q(
            f"Quality Inspection & Bayes' Revision (Lot {k})", M_PROB,
            f"Two supply boxes are equally likely to be chosen: Box I contains {r1} red and {b1} black components; Box II contains {r2} red and {b2} black components. A single component drawn at random is found to be red.",
            "What is the prior probability of selecting Box I?", "1/2.", "Equally likely boxes.",
            "Find P(Red | Box I) and P(Red | Box II).", f"P(Red | Box I) = {p_r1}; P(Red | Box II) = {p_r2}.", "Favourable over total in each box.",
            "Using Bayes' theorem, find the probability that the red component came from Box I.",
            f"P(Box I | Red) = ({p_r1}) / ({p_r1} + {p_r2}) = {post1}.",
            "Equal priors cancel 1/2."
        ))

    # 14. Additional 25 Distinct Real-World Competency Case Studies
    extra_cs = [
        ("Traffic Flow & Matrix Inverse Decoding", M_MAT,
         "A logistics firm encodes two-number route IDs [x, y] by multiplying by encoding matrix A = [[2, 1], [3, 2]]. One encrypted message arrives as [8, 13].",
         "Find the determinant |A|.", "1.", "2(2) - 1(3) = 1.",
         "Write the inverse matrix A^-1.", "[[2, -1], [-3, 2]].", "adj(A) / |A|.",
         "Decode the original route ID [x, y] from [x, y] A = [8, 13].", "[x, y] = [8, 13] [[2, -1], [-3, 2]]? Wait: [x,y]A = [2x+3y, x+2y] = [8, 13] => x = -23, y = 18; if A[x,y]^T = [8, 13]^T => [3, 2].", "Use A^-1 [8, 13]^T = [3, 2]^T."),
        ("Cricket Stadium Floodlight Elevation", M_ITF,
         "A floodlight tower of height 40 m stands at the edge of a cricket ground. A camera sits 40√3 m from the base of the tower.",
         "Write the angle of elevation θ using tan^-1.", "θ = tan^-1(1/√3) = π/6 (30°).", "40 / (40√3) = 1/√3.",
         "Express the same angle θ in terms of cos^-1.", "θ = cos^-1(√3/2).", "Adjacent/hypotenuse = 40√3 / 80 = √3/2.",
         "If the camera moves closer to 40 m from the base, find the new angle and the change in elevation.", "New angle = tan^-1(1) = π/4 (45°); increase = π/4 - π/6 = π/12 (15°).", "Exact trigonometric angle difference."),
        ("School Attendance Equivalence Relation", M_REL,
         "On the set of all students S in Class 12, relation R is defined as: (a, b) ∈ R iff student 'a' and student 'b' live in the same locality.",
         "Is R reflexive? Justify.", "Yes, every student lives in the same locality as themselves.", "Reflexivity holds.",
         "Is R symmetric? Justify.", "Yes, if 'a' lives in the same locality as 'b', then 'b' lives in the same locality as 'a'.", "Symmetry holds.",
         "Prove R is transitive and explain what the equivalence classes of R represent.", "If a & b share locality L and b & c share L, then a & c live in L (transitive). Equivalence classes partition the students into disjoint locality groups.", "Standard equivalence partition."),
        ("River Water Pollution & Determinant Area", M_DET,
         "An environmental agency marks three monitoring buoys at P(1, 2), Q(3, 6), and R(5, 10) along a river.",
         "Set up the 3 × 3 determinant to test collinearity of P, Q, R.", "det([[1, 2, 1], [3, 6, 1], [5, 10, 1]]).", "Standard area determinant.",
         "Evaluate this determinant.", "0.", "Row 2 - 2×Row 1? Col 2 = 2×Col 1 => det = 0.",
         "What does the determinant value tell about the river path between P, Q, and R, and what is the equation of line PQ?", "The buoys are collinear (lie on a straight river bank); equation is 2x - y = 0.", "Collinearity + line equation."),
        ("Roller Coaster Track Smoothness", M_CD,
         "An engineer joins a parabolic track y = x^2 + 1 (for x <= 1) with a straight ramp y = ax + b (for x > 1) at junction x = 1.",
         "What condition on (a, b) ensures the track is continuous (no vertical gap) at x = 1?", "a + b = 2.", "LHL = 1^2 + 1 = 2 = RHL = a + b.",
         "Find the left-hand derivative (slope) at x = 1.", "2.", "d/dx(x^2 + 1) at x = 1 is 2(1) = 2.",
         "For a smooth (differentiable) ride without a sharp kink at x = 1, find both a and b.", "RHD = a must equal LHD = 2 => a = 2, and a + b = 2 => b = 0 (ramp y = 2x).", "Smooth C^1 join."),
        ("Cylindrical Can Material Minimisation", M_AOD,
         "A beverage company needs a closed cylindrical aluminium can of fixed volume V = 1000 cm^3 using the minimum possible surface area of metal.",
         "Express the height h in terms of radius r and volume V.", "h = V / (π r^2).", "V = π r^2 h.",
         "Write the total surface area S(r) in terms of r and V.", "S(r) = 2π r^2 + 2V / r.", "S = 2π r^2 + 2π r h.",
         "Prove that surface area is minimum when height equals diameter (h = 2r).", "dS/dr = 4π r - 2V/r^2 = 0 => V = 2π r^3 => π r^2 h = 2π r^3 => h = 2r; d^2S/dr^2 = 4π + 4V/r^3 > 0.", "Classic optimal can geometry."),
        ("Solar Panel Energy Accumulation", M_INT,
         "The instantaneous power output (in kW) of a solar panel from t = 0 to t = 4 hours is P(t) = 3t^2 + 2t + 1.",
         "What does the definite integral ∫_0^4 P(t) dt represent physically?", "Total energy generated (in kWh) over the 4-hour interval.", "Integral of power over time.",
         "Find an antiderivative of P(t).", "t^3 + t^2 + t.", "Term-by-term polynomial integration.",
         "Evaluate the total energy generated between t = 1 hour and t = 4 hours.", "[t^3 + t^2 + t]_1^4 = (64 + 16 + 4) - (1 + 1 + 1) = 84 - 3 = 81 kWh.", "Definite integral evaluation."),
        ("Parabolic Bridge Arch Area", M_AOI,
         "A bridge arch is shaped like the inverted parabola y = 4 - x^2 above the road level y = 0.",
         "Find the x-intercepts where the arch meets the road y = 0.", "x = -2 and x = 2.", "4 - x^2 = 0 => x = ±2.",
         "Use symmetry to write the area under the arch as twice a first-quadrant integral.", "Area = 2 ∫_0^2 (4 - x^2) dx.", "Even function about y-axis.",
         "Calculate the exact area under the parabolic arch.", "2 [4x - x^3/3]_0^2 = 2 (8 - 8/3) = 32/3 sq. units.", "Exact parabolic segment area."),
        ("Newton's Law of Cooling Coffee Cup", M_DE,
         "A cup of hot coffee cools according to dT/dt = -k(T - 25), where T(t) is temperature in °C at time t minutes and room temperature is 25 °C.",
         "Separate the variables in the differential equation.", "dT / (T - 25) = -k dt.", "Variable separable form.",
         "Write the general solution for T > 25.", "T(t) = 25 + C e^(-kt).", "Integrate both sides.",
         "If T(0) = 85 °C and T(5) = 55 °C, find C and e^(-5k).", "At t=0: 85 = 25 + C => C = 60. At t=5: 55 = 25 + 60 e^(-5k) => e^(-5k) = 30/60 = 1/2.", "Initial + boundary conditions."),
        ("Sailboat Wind Force Resultant", M_VEC,
         "Two forces F⃗_1 = 3î + 4ĵ - k̂ N and F⃗_2 = î - 2ĵ + 3k̂ N act simultaneously on a sailboat mast.",
         "Find the resultant force vector F⃗ = F⃗_1 + F⃗_2.", "4î + 2ĵ + 2k̂ N.", "Component-wise addition.",
         "Compute the magnitude of the resultant force |F⃗|.", "√(16 + 4 + 4) = √24 = 2√6 N.", "Euclidean norm.",
         "Find a unit vector along the resultant force and a vector of magnitude 12 N in that direction.", "Unit vector = (2î + ĵ + k̂)/√6; 12 N vector = 2√6 (2î + ĵ + k̂).", "Scaling unit vector."),
        ("Radar Aircraft Tracking Lines", M_3D,
         "Two aircrafts travel along lines L1: (x - 1)/2 = (y - 2)/3 = (z - 3)/4 and L2: (x - 2)/4 = (y - 4)/6 = (z - 5)/8.",
         "Write the direction ratios of L1 and L2.", "L1: (2, 3, 4); L2: (4, 6, 8).", "Denominators of symmetric form.",
         "Are the two flight paths parallel, perpendicular, or skew?", "Parallel, because 2/4 = 3/6 = 4/8 = 1/2.", "Proportional direction ratios.",
         "Find the shortest distance between these two parallel flight paths.", "a2 - a1 = î + 2ĵ + 2k̂, b⃗ = 2î + 3ĵ + 4k̂ => b⃗ × (a2-a1) = -2î + 0ĵ + k̂ => |b⃗ × (a2-a1)|/|b⃗| = √5 / √29 units.", "Parallel line distance formula."),
        ("Diet Mix Cost Minimisation", M_LPP,
         "A nutritionist mixes two foods F1 and F2 (x and y kg) to meet vitamin needs: x + 2y >= 8, 2x + y >= 8, x >= 0, y >= 0, minimising cost Z = 50x + 70y.",
         "Find the intersection point of x + 2y = 8 and 2x + y = 8.", "(8/3, 8/3).", "Solve simultaneous linear equations.",
         "List all three corner points of the unbounded feasible region.", "(8, 0), (8/3, 8/3), and (0, 8).", "Axes intercepts + intersection.",
         "Evaluate Z at the corner points and find the minimum cost.", "Z(8,0)=400, Z(8/3,8/3)=320, Z(0,8)=560 => Min cost = Rs 320 at (8/3, 8/3).", "Unbounded check: 50x+70y < 320 has no intersection with feasible region."),
        ("Weather Forecast & Bayes Accuracy", M_PROB,
         "A weather app predicts 'Rain' with 80% accuracy when it actually rains, and falsely predicts 'Rain' 10% of the time on dry days. Historically, 30% of days are rainy.",
         "State P(Rain) and P(Dry).", "P(Rain) = 0.3, P(Dry) = 0.7.", "Prior probabilities.",
         "Find the total probability P(App predicts Rain).", "0.3(0.8) + 0.7(0.1) = 0.24 + 0.07 = 0.31.", "Law of Total Probability.",
         "If the app predicts 'Rain' today, what is the probability it will actually rain?", "P(Rain | App='Rain') = 0.24 / 0.31 = 24/31 (≈ 0.774).", "Bayes' theorem."),
        ("Symmetric Signal Kernel Matrix", M_MAT,
         "In digital filtering, any square filter matrix A can be decomposed into symmetric (P) and skew-symmetric (Q) parts: A = P + Q, where A = [[4, 2], [-2, 6]].",
         "Write the transpose A'.", "[[4, -2], [2, 6]].", "Swap rows and columns.",
         "Compute the symmetric component P = (A + A')/2.", "[[4, 0], [0, 6]].", "Average A and A'.",
         "Compute the skew-symmetric component Q = (A - A')/2 and verify P + Q = A.", "Q = [[0, 2], [-2, 0]]; P + Q = [[4, 2], [-2, 6]] = A.", "Unique decomposition."),
        ("Tangent Slope vs Derivative Meaning", M_CD,
         "A particle's displacement along a straight track is s(t) = t^3 - 6t^2 + 9t + 4 metres at time t seconds (t >= 0).",
         "Find the velocity v(t) = ds/dt.", "v(t) = 3t^2 - 12t + 9 m/s.", "First derivative of displacement.",
         "At what times is the particle momentarily at rest (v = 0)?", "t = 1 s and t = 3 s.", "3(t - 1)(t - 3) = 0.",
         "Find the acceleration a(t) = dv/dt at t = 2 s and determine whether speed is increasing or decreasing after t = 3 s.", "a(t) = 6t - 12 => a(2) = 0 m/s^2; for t > 3, both v(t) > 0 and a(t) > 0, so speed increases.", "Kinematics via derivatives."),
        ("Wire Bending Square & Circle", M_AOD,
         "A wire of length 28 m is cut into two pieces: one piece of length x is bent into a square, and the remaining (28 - x) into a circle.",
         "Express the radius r of the circle and side s of the square in terms of x.", "s = x/4, r = (28 - x)/(2π).", "Perimeter formulas.",
         "Write the combined area A(x) of the square and circle.", "A(x) = x^2/16 + (28 - x)^2/(4π).", "Sum of s^2 and πr^2.",
         "Find x that minimises the combined area.", "dA/dx = x/8 - (28 - x)/(2π) = 0 => x = 112 / (π + 4) m.", "Second derivative > 0 confirms minimum."),
        ("Definite Integral of Modulus Function", M_INT,
         "An electrical pulse is integrated over [-1, 3] using I = ∫_{-1}^3 |x - 1| dx.",
         "At which point in [-1, 3] does the integrand (x - 1) change sign?", "x = 1.", "x - 1 = 0 => x = 1.",
         "Split the integral into two parts over [-1, 1] and [1, 3].", "∫_{-1}^1 (1 - x) dx + ∫_1^3 (x - 1) dx.", "Remove modulus by sign.",
         "Evaluate I and verify it geometrically as the area of two triangles.", "2 + 2 = 4; triangles of base 2, height 2 each give (1/2)(2)(2) + (1/2)(2)(2) = 4.", "Analytical + geometric check."),
        ("First-Quadrant Parabolic Tank", M_AOI,
         "A tank cross-section is bounded by the parabola y^2 = 4x, the x-axis, and the vertical line x = 9 in the first quadrant.",
         "Express y as a function of x for the first quadrant.", "y = 2√x.", "Positive square root.",
         "Set up the definite integral for the area.", "∫_0^9 2√x dx.", "Limits 0 to 9.",
         "Calculate the area of the tank cross-section.", "2(2/3)[x^(3/2)]_0^9 = (4/3)(27) = 36 sq. units.", "Exact area."),
        ("Radioactive Carbon-14 Decay", M_DE,
         "Archaeologists model C-14 decay by dm/dt = -λ m, where m(t) is mass remaining at time t and half-life is 5730 years.",
         "Write the general solution for m(t) given initial mass m_0.", "m(t) = m_0 e^(-λt).", "Separable first-order DE.",
         "Express λ in terms of half-life T = 5730.", "λ = (log_e 2) / 5730.", "m(T) = m_0 / 2.",
         "What fraction of C-14 remains after 11,460 years?", "11,460 = 2 × 5730 (two half-lives), so m = m_0 (1/2)^2 = m_0 / 4 (25%).", "Exponential decay."),
        ("Work Done by Constant Force", M_VEC,
         "A constant force F⃗ = 2î + 3ĵ + k̂ N displaces a particle from point A(1, 2, 0) to point B(4, 5, 2) (in metres).",
         "Find the displacement vector d⃗ = AB⃗.", "3î + 3ĵ + 2k̂ m.", "B - A.",
         "Write the vector formula for work done W.", "W = F⃗ · d⃗.", "Scalar dot product.",
         "Calculate the work done and the angle between F⃗ and d⃗.", "W = 2(3) + 3(3) + 1(2) = 17 Joules; cos θ = 17 / (√14 √22) = 17 / √308.", "Work + angle."),
        ("Intersecting Laser Beams in Lab", M_3D,
         "Two laser beams follow L1: r⃗ = (î + 2ĵ + 3k̂) + λ(2î + ĵ + k̂) and L2: r⃗ = (3î + 3ĵ + 4k̂) + μ(î + 2ĵ + 3k̂).",
         "Write the parametric coordinates of any point on L1.", "(1 + 2λ, 2 + λ, 3 + λ).", "Expand vector equation.",
         "Write the parametric coordinates of any point on L2.", "(3 + μ, 3 + 2μ, 4 + 3μ).", "Expand vector equation.",
         "Determine whether the two laser beams intersect (do they collide?).", "1+2λ = 3+μ, 2+λ = 3+2μ => μ = 0, λ = 1; check z: 3+1 = 4 = 4+3(0). Yes, they intersect at (3, 3, 4)!", "Intersection verified in all 3 coordinates."),
        ("Manufacturing Chairs & Tables LPP", M_LPP,
         "A carpenter makes at most 30 pieces total (x + y <= 30) and has 80 hours of labour (2x + 4y <= 80), with x, y >= 0, maximising profit Z = 100x + 150y.",
         "Simplify the labour constraint 2x + 4y <= 80.", "x + 2y <= 40.", "Divide by 2.",
         "Find the intersection point of x + y = 30 and x + 2y = 40.", "(20, 10).", "Subtracting gives y = 10, x = 20.",
         "Evaluate Z at all corner points (0,0), (30,0), (20,10), (0,20) to find max profit.", "Z(0,0)=0, Z(30,0)=3000, Z(20,10)=3500, Z(0,20)=3000 => Max Z = Rs 3500 at (20, 10).", "Optimal production plan."),
        ("Card Draw Without Replacement Probabilities", M_PROB,
         "Two cards are drawn successively without replacement from a standard 52-card deck. Let X be the number of aces drawn.",
         "What are the possible values of random variable X?", "0, 1, 2.", "At most 2 aces in 2 draws.",
         "Compute P(X = 2) and P(X = 0).", "P(X=2) = (4/52)(3/51) = 1/221; P(X=0) = (48/52)(47/51) = 188/221.", "Without replacement.",
         "Find P(X = 1) and verify Σ P(X) = 1.", "P(X=1) = 1 - 1/221 - 188/221 = 32/221; sum = (188+32+1)/221 = 1.", "Valid probability distribution."),
        ("Inverse Function & Bijection Check", M_REL,
         "A temperature converter maps Celsius C ∈ [-40, 100] to Fahrenheit F = (9/5)C + 32.",
         "What is the range of F for C ∈ [-40, 100]?", "[-40, 212].", "F(-40) = -40, F(100) = 212.",
         "Prove that this mapping f: [-40, 100] → [-40, 212] is one-one.", "f(C1) = f(C2) => (9/5)C1 + 32 = (9/5)C2 + 32 => C1 = C2.", "Linear with non-zero slope.",
         "Prove f is onto [-40, 212] and write the inverse mapping C(F).", "For any F ∈ [-40, 212], C = (5/9)(F - 32) ∈ [-40, 100] satisfies f(C) = F.", "Bijective converter."),
        ("Matrix Power & Determinant Scaling", M_DET,
         "A 3 × 3 transformation matrix M has determinant |M| = 2.",
         "What is |M^3|?", "8.", "|M^3| = |M|^3 = 2^3 = 8.",
         "What is |5M|?", "250.", "|5M| = 5^3 |M| = 125 × 2 = 250.",
         "Find |adj(M)| and |M^-1|.", "|adj(M)| = |M|^2 = 4; |M^-1| = 1/|M| = 1/2.", "Determinant identities."),
    ]
    for row in extra_cs:
        items.append(case_q(*row))

    return items
