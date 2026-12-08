"""Build ISC Class 12 (2027) STEM Question Banks:
- physics.js (861)
- chemistry.js (862)
- biology.js (863)
- mathematics.js (860)
- computerScience.js (868 — Java OOP, Boolean Algebra, Propositional Logic, Data Structures)
"""
from isc12_bank_common import make_mcq, make_subj, write_isc12_bank


def build_stem_subject(filename, export_name, chs, builder_fn):
    mcqs, vsa, sa, la = [], [], [], []
    for p in range(40):
        m_items, v_items, s_items, l_items = builder_fn(p, chs)
        mcqs.extend(m_items)
        vsa.extend(v_items)
        sa.extend(s_items)
        la.extend(l_items)
    write_isc12_bank(filename, export_name, mcqs, vsa, sa, la)


def math_paper(p, chs):
    idx = p + 1
    k = 2 + (p % 5)
    a_det = 3 + p
    r_dot = 2 * (1 + (p % 4)) + 3 * 2 - 1 * 1
    m_items = [
        make_mcq(chs[0], f"[Set {idx}] A relation R on A = {{1,2,3}} is reflexive, symmetric, and transitive. R is:", ["Equivalence relation", "Only symmetric", "Irreflexive", "Anti-symmetric only"], "Equivalence relation", "All three properties define an equivalence relation."),
        make_mcq(chs[0], f"[Set {idx}] Evaluate sin⁻¹(sin(π/{3 + (p % 4)})):", [f"π/{3 + (p % 4)}", "0", "π", "π/2"], f"π/{3 + (p % 4)}", f"π/{3 + (p % 4)} lies in principal branch [-π/2, π/2]."),
        make_mcq(chs[1], f"[Set {idx}] If A is a 3×3 matrix with |A| = {a_det}, what is |adj A|?", [f"{a_det ** 2}", f"{a_det}", f"{a_det ** 3}", f"{3 * a_det}"], f"{a_det ** 2}", f"|adj A| = |A|^(n-1) = {a_det}² = {a_det ** 2}."),
        make_mcq(chs[1], f"[Set {idx}] A square matrix A is skew-symmetric if:", ["Aᵀ = -A", "Aᵀ = A", "A² = I", "det(A) = 1"], "Aᵀ = -A", "Definition of skew-symmetric matrix; diagonal entries are zero."),
        make_mcq(chs[2], f"[Set {idx}] Find d/dx (e^({k}x)):", [f"{k}e^({k}x)", f"e^({k}x)", f"{k}x e^({k}x)", f"e^({k}x)/{k}"], f"{k}e^({k}x)", "Chain rule: derivative of e^(kx) is k e^(kx)."),
        make_mcq(chs[2], f"[Set {idx}] At a point of local maximum of f(x) where f''(x) exists, we have:", ["f'(x) = 0 and f''(x) < 0", "f'(x) = 0 and f''(x) > 0", "f'(x) > 0", "f''(x) = 1"], "f'(x) = 0 and f''(x) < 0", "Second derivative test for local maximum."),
        make_mcq(chs[3], f"[Set {idx}] Evaluate ∫₀¹ {k}x^({k - 1}) dx:", ["1", f"{k}", "0", f"{k - 1}"], "1", f"[x^{k}]₀¹ = 1."),
        make_mcq(chs[3], f"[Set {idx}] What is the order and degree of (d²y/dx²)³ + {k}(dy/dx)⁴ = 0?", ["Order 2, Degree 3", "Order 1, Degree 4", "Order 2, Degree 4", "Order 3, Degree 2"], "Order 2, Degree 3", "Highest derivative is d²y/dx² (order 2) with power 3."),
        make_mcq(chs[4], f"[Set {idx}] For two independent events A and B with P(A) = 0.4 and P(B) = 0.5, find P(A ∩ B):", ["0.20", "0.90", "0.10", "0.45"], "0.20", "Independent events satisfy P(A∩B) = P(A)P(B) = 0.20."),
        make_mcq(chs[4], f"[Set {idx}] Which theorem updates prior probabilities into posterior probabilities given new evidence?", ["Bayes' Theorem", "Rolle's Theorem", "Cayley-Hamilton Theorem", "Lagrange's Mean Value Theorem"], "Bayes' Theorem", "Bayes' Theorem computes P(E_i | A)."),
        make_mcq(chs[5], f"[Set {idx}] (Sec B) Dot product of a = ({1 + (p % 4)}i + 3j - k) and b = (2i + 2j + k) is:", [f"{r_dot}", f"{r_dot + 2}", f"{r_dot - 3}", "0"], f"{r_dot}", f"a·b = {2*(1+(p%4))} + 6 - 1 = {r_dot}."),
        make_mcq(chs[5], f"[Set {idx}] (Sec B) Direction cosines l, m, n of any line satisfy:", ["l² + m² + n² = 1", "l + m + n = 1", "l² + m² + n² = 0", "lmn = 1"], "l² + m² + n² = 1", "Unit vector magnitude squared equals 1."),
        make_mcq(chs[6], f"[Set {idx}] (Sec C) If Total Cost C(x) = {10 + p}x + 500, Marginal Cost (MC) is:", [f"{10 + p}", "500", f"{10 + p}x", "0"], f"{10 + p}", "MC = dC/dx."),
        make_mcq(chs[6], f"[Set {idx}] (Sec C) In Linear Programming, the optimal value of Z = ax + by over a bounded convex feasible region occurs at:", ["A corner point (vertex) of the feasible region", "The origin always", "An interior point only", "Outside the region"], "A corner point (vertex) of the feasible region", "Fundamental Theorem of LPP."),
    ]
    v_items = [
        make_subj(chs[1], f"[Set {idx}] Using matrix multiplication, verify A·I = A for A = [[{k}, 1], [2, 3]].", f"[[{k}, 1], [2, 3]]", "Identity matrix leaves A unchanged.", "4 marks"),
        make_subj(chs[2], f"[Set {idx}] Verify Rolle's Theorem for f(x) = x² - 4x + {k} on [0, 4].", "Continuous on [0,4], differentiable on (0,4), f(0)=f(4); f'(c)=2c-4=0 => c=2 ∈ (0,4).", "All conditions satisfied.", "4 marks"),
        make_subj(chs[3], f"[Set {idx}] Solve dy/dx = {k}x/y by variable separation.", f"y²/2 = {k}x²/2 + C => y² - {k}x² = C'.", "Separate y dy = kx dx and integrate.", "4 marks"),
        make_subj(chs[5], f"[Set {idx}] (Sec B) Find the angle between planes 2x + y - 2z = 5 and 3x - 6y - 2z = {idx}.", "cos θ = |6 - 6 + 4| / (3 × 7) = 4/21 => θ = cos⁻¹(4/21).", "Use n1·n2 / (|n1||n2|).", "4 marks"),
        make_subj(chs[6], f"[Set {idx}] (Sec C) Find the Marginal Revenue when R(x) = {20 + p}x - x² at x = 5.", f"MR = {20 + p} - 2(5) = {10 + p}.", "MR = dR/dx.", "4 marks"),
    ]
    s_items = [
        make_subj(chs[0], f"[Set {idx}] Prove that f: R -> R defined by f(x) = {k}x + 5 is bijective and find f⁻¹(x).", f"One-one & onto; f⁻¹(x) = (x - 5)/{k}.", "Solve y = kx + 5 for x.", "3-4 marks"),
        make_subj(chs[1], f"[Set {idx}] Solve x + y = {5 + p}, 2x - y = {4 + p} using Cramer's Rule / Matrix Inversion.", f"x = {3 + (2*p)//3 if (9+2*p)%3==0 else round((9+2*p)/3,2)}, y = {round(5+p - (9+2*p)/3, 2)}.", "Δ = -3 ≠ 0; unique solution.", "4 marks"),
        make_subj(chs[2], f"[Set {idx}] Find intervals where f(x) = 2x³ - 3x² - 12x + {idx} is strictly increasing.", "f'(x) = 6(x-2)(x+1) > 0 => (-∞, -1) ∪ (2, ∞).", "Sign chart of f'(x).", "4 marks"),
        make_subj(chs[3], f"[Set {idx}] Evaluate ∫ dx / (x² + {k * k}) with step-by-step substitution.", f"(1/{k}) tan⁻¹(x/{k}) + C.", "Standard inverse tangent integral.", "4 marks"),
        make_subj(chs[4], f"[Set {idx}] A bag has 3 red and 4 blue balls. Two balls drawn without replacement: find P(both blue).", "4/7 × 3/6 = 2/7.", "Conditional multiplication rule.", "4 marks"),
        make_subj(chs[5], f"[Set {idx}] (Sec B) Find the shortest distance between two skew lines r = a₁ + λb₁ and r = a₂ + μb₂.", "|(a₂ - a₁) · (b₁ × b₂)| / |b₁ × b₂|.", "Standard vector shortest-distance formula.", "4 marks"),
        make_subj(chs[6], f"[Set {idx}] (Sec C) Interpret regression coefficients b_yx and b_xy and their relation to correlation r.", "r = ±√(b_yx · b_xy), same sign as both regression coefficients, |r| ≤ 1.", "Geometric mean property.", "4 marks"),
    ]
    l_items = [
        make_subj(chs[1], f"[Set {idx}] Using properties of determinants and matrix inverse A⁻¹, solve the 3×3 linear system x+y+z={6+p}, 2x+y-z={1+p}, x-y+z={2+p}.", "Compute |A|, adj(A), A⁻¹ = adj(A)/|A|, and X = A⁻¹B.", "Full 6-mark ISC Section A problem.", "6-8 marks"),
        make_subj(chs[3], f"[Set {idx}] Find the area bounded by parabola y² = 4x and line y = x (Set {idx}).", "Intersection at (0,0) & (4,4); Area = ∫₀⁴ (2√x - x) dx = 8/3 sq units.", "Sketch region and integrate upper minus lower.", "6-8 marks"),
        make_subj(chs[6], f"[Set {idx}] (Sec C) Formulate and solve graphically an LPP maximising Z = {20+p}x + 30y subject to 2x+y ≤ 40, x+2y ≤ 50, x,y ≥ 0.", "Corner points (0,0), (20,0), (10,20), (0,25); evaluate Z at each vertex.", "State optimal point and max Z.", "6-8 marks"),
    ]
    return m_items, v_items, s_items, l_items


def cs_java_paper(p, chs):
    idx = p + 1
    k = 2 + (p % 6)
    m_items = [
        make_mcq(chs[0], f"[Set {idx}] By De Morgan's First Law in Boolean Algebra, (A + B)' equals:", ["A' · B'", "A' + B'", "A · B", "(A' · B)'"], "A' · B'", "Complement of sum equals product of complements."),
        make_mcq(chs[0], f"[Set {idx}] In a 4-variable Karnaugh Map (K-map), a quad reduces a term by eliminating how many variables?", ["2 variables", "1 variable", "3 variables", "4 variables"], "2 variables", "A group of 2^k cells eliminates k variables."),
        make_mcq(chs[1], f"[Set {idx}] Which universal logic gate can implement any Boolean expression using only copies of itself?", ["NAND (or NOR)", "AND only", "OR only", "XOR"], "NAND (or NOR)", "NAND and NOR are functionally complete universal gates."),
        make_mcq(chs[1], f"[Set {idx}] A Full Adder circuit adds how many input bits and produces what outputs?", ["3 input bits (A, B, Cin) -> Sum and Carry", "2 input bits -> Sum only", "4 input bits -> 4 outputs", "1 input bit -> 2 outputs"], "3 input bits (A, B, Cin) -> Sum and Carry", "Half Adder adds 2 bits; Full Adder adds 3 bits."),
        make_mcq(chs[2], f"[Set {idx}] In Propositional Logic, the contrapositive of (P => Q) is:", ["(~Q => ~P)", "(Q => P)", "(~P => ~Q)", "(P ∧ ~Q)"], "(~Q => ~P)", "A conditional statement and its contrapositive are logically equivalent."),
        make_mcq(chs[2], f"[Set {idx}] A compound proposition that is ALWAYS TRUE for every truth-value assignment is called a:", ["Tautology", "Contradiction", "Contingency", "Implication"], "Tautology", "Tautology evaluates to 1 in every row of the truth table."),
        make_mcq(chs[3], f"[Set {idx}] What is the output of recursive Java method `int f(int n){{ return n<=1 ? 1 : n * f(n-1); }}` called with `f({3 + (p % 3)})`?", [f"{[6, 24, 120][p % 3]}", "1", f"{3 + (p % 3)}", "0"], f"{[6, 24, 120][p % 3]}", "Computes factorial n!."),
        make_mcq(chs[3], f"[Set {idx}] What is a mandatory requirement to prevent `StackOverflowError` in Java recursion?", ["A reachable base case", "A static array", "A switch statement", "A constructor"], "A reachable base case", "Base case terminates recursive calls."),
        make_mcq(chs[4], f"[Set {idx}] Which Java keyword allows a subclass to invoke its immediate superclass constructor or overridden method?", ["super", "this", "extends", "final"], "super", "`super(...)` calls parent constructor; `super.method()` calls parent method."),
        make_mcq(chs[4], f"[Set {idx}] In Java, can a class implement multiple interfaces simultaneously?", ["Yes, separated by commas using `implements`", "No, Java forbids multiple interfaces", "Only with `extends`", "Only in abstract classes"], "Yes, separated by commas using `implements`", "Java achieves multiple-type inheritance via interfaces."),
        make_mcq(chs[5], f"[Set {idx}] Which linear data structure follows LIFO (Last-In, First-Out) order?", ["Stack", "Queue", "Circular Queue", "Binary Search Tree"], "Stack", "Elements are pushed and popped from top."),
        make_mcq(chs[5], f"[Set {idx}] Convert infix `(A + B) * C` to Postfix (Reverse Polish) notation:", ["A B + C *", "+ A B * C", "A B C * +", "* + A B C"], "A B + C *", "Evaluate (A+B) -> AB+, then multiply by C -> AB+C*."),
        make_mcq(chs[5], f"[Set {idx}] What is the worst-case time complexity of Binary Search on a sorted Java array of N elements?", ["O(log N)", "O(N)", "O(N²)", "O(1)"], "O(log N)", "Search interval halves at each comparison."),
        make_mcq(chs[5], f"[Set {idx}] In a Binary Tree, which traversal visits Root BEFORE Left and Right subtrees?", ["Preorder", "Inorder", "Postorder", "Level-order only"], "Preorder", "Preorder: Root -> Left -> Right."),
    ]
    v_items = [
        make_subj(chs[0], f"[Set {idx}] Simplify Boolean expression F(A,B) = A·B + A·B' using Boolean laws.", "A·(B + B') = A·1 = A.", "Distributive + Complement laws.", "2 marks"),
        make_subj(chs[2], f"[Set {idx}] Verify whether (P => Q) ⇔ (~P ∨ Q) using a truth table.", "Both columns yield (T, F, T, T) across (TT, TF, FT, FF) => logically equivalent.", "Conditional identity.", "2 marks"),
        make_subj(chs[3], f"[Set {idx}] Predict output of Java recursion `void rec(int n){{ if(n>0){{ rec(n-1); System.out.print(n); }} }}` for `n = {k}`.", "".join(str(i) for i in range(1, k + 1)), "Recursive call happens before print, outputting ascending 1..k.", "2 marks"),
        make_subj(chs[4], f"[Set {idx}] Distinguish between Abstract Class and Interface in Java.", "Abstract class can have constructors, instance fields, and concrete methods; Interface defines contract methods (abstract/default/static) supporting multiple implementation.", "Core Java OOP.", "2 marks"),
        make_subj(chs[5], f"[Set {idx}] State Queue overflow and underflow conditions for array implementation of size `cap`.", "Overflow: `rear == cap - 1`; Underflow: `front == -1 || front > rear`.", "Standard linear queue bounds.", "2 marks"),
    ]
    s_items = [
        make_subj(chs[0], f"[Set {idx}] Reduce F(A,B,C,D) = Σ(0,1,2,3,5,7,8,9,10,11) using a 4-variable K-map.", "Octet (0,1,2,3,8,9,10,11) -> B'; Quad (1,3,5,7) -> A'D => F = B' + A'D.", "Verify prime implicants.", "3 marks"),
        make_subj(chs[1], f"[Set {idx}] Explain how a 4-to-1 Multiplexer works using 2 select lines S1, S0.", "Y = S1'S0'I0 + S1'S0I1 + S1S0'I2 + S1S0I3; routes one of 4 inputs to output.", "Include truth table.", "3 marks"),
        make_subj(chs[3], f"[Set {idx}] Write a recursive Java method `int gcd(int a, int b)` using Euclid's algorithm.", "if (b == 0) return a; return gcd(b, a % b);", "Trace e.g. gcd(48, 18) = 6.", "3 marks"),
        make_subj(chs[4], f"[Set {idx}] Write a Java class `Account` inherited by `Savings` demonstrating `super` and method overriding.", "`class Savings extends Account { double rate; Savings(int id, double bal, double r){ super(id, bal); rate=r; } @Override void display(){ super.display(); ... } }`", "Valid Java syntax.", "3 marks"),
        make_subj(chs[5], f"[Set {idx}] Write Java `push(int val)` and `pop()` methods for an integer `Stack` class.", "`if(top==cap-1) print(\"Overflow\"); else st[++top]=val;` and `if(top==-1) return -999; else return st[top--];`", "Check boundary conditions.", "3 marks"),
        make_subj(chs[5], f"[Set {idx}] Evaluate postfix expression `6 2 3 + - 3 8 2 / + *` showing stack states.", "6-(2+3)=1; 3+(8/2)=7; 1*7 = 7.", "Trace each push/pop.", "3 marks"),
        make_subj(chs[5], f"[Set {idx}] Write a Java method to count leaf nodes in a Binary Tree.", "`int countLeaves(Node r){ if(r==null) return 0; if(r.left==null && r.right==null) return 1; return countLeaves(r.left)+countLeaves(r.right); }`", "Recursive tree traversal.", "3 marks"),
    ]
    l_items = [
        make_subj(chs[3], f"[Set {idx}] Write a complete Java program `Emirp` using recursion to check if a number N and its reverse are both prime (e.g. 13, 31).", "Define `isPrime(int n, int d)` recursively, `reverse(int n)`, and check both `isPrime` in `isEmirp()`.", "Compilable BlueJ/ISC Java class.", "7-10 marks"),
        make_subj(chs[4], f"[Set {idx}] Design superclass `Detail` and subclass `Bill` in Java (`extends`, `super`) to compute telephone call charges by slabs.", "Instance fields name, address, telno, rent; subclass adds n (calls) & amt; `cal()` computes slab + rent; `show()` calls `super.show()`.", "Follows ISC Paper I Sec B/C.", "7-10 marks"),
        make_subj(chs[5], f"[Set {idx}] Implement a Circular Queue (`CirQueue`) in Java with `push(int)` and `pop()` and explain wrap-around modulo arithmetic.", "Use `(rear + 1) % cap == front` for full and `(front + 1) % cap` on dequeue; avoids false overflow.", "Complete Java class.", "7-10 marks"),
    ]
    return m_items, v_items, s_items, l_items


def science_paper(p, chs, specs):
    idx = p + 1
    m_items, v_items, s_items, l_items = [], [], [], []
    for ch_i, stem, opts, ans, sol in specs["mcqs"]:
        m_items.append(make_mcq(chs[ch_i], f"[Paper {idx}] {stem}", opts, ans, sol))
    for ch_i, stem, ans, sol in specs["vsa"]:
        v_items.append(make_subj(chs[ch_i], f"[Paper {idx}] {stem}", ans, sol, "2 marks"))
    for ch_i, stem, ans, sol in specs["sa"]:
        s_items.append(make_subj(chs[ch_i], f"[Paper {idx}] {stem}", ans, sol, "3 marks"))
    for ch_i, stem, ans, sol in specs["la"]:
        l_items.append(make_subj(chs[ch_i], f"[Paper {idx}] {stem}", ans, sol, "5 marks"))
    return m_items, v_items, s_items, l_items


PHYSICS_SPECS = {
    "mcqs": [
        (0, "SI unit of Electric Flux Φ is:", ["N m² C⁻¹", "N C⁻¹", "V m⁻¹", "C m⁻²"], "N m² C⁻¹", "Φ = E · A => (N/C)·m²."),
        (0, "When a dielectric slab (K > 1) fills a parallel-plate capacitor kept connected to a battery, capacitance:", ["Increases K times", "Decreases K times", "Remains unchanged", "Becomes zero"], "Increases K times", "C = K ε₀ A / d."),
        (1, "Kirchhoff's Junction Rule (ΣI = 0) is a direct consequence of conservation of:", ["Electric Charge", "Energy", "Linear Momentum", "Angular Momentum"], "Electric Charge", "Charge cannot accumulate at a steady-state node."),
        (1, "Why is a potentiometer preferred over a voltmeter for measuring EMF of a cell?", ["It draws zero current from the cell at null point", "It has low resistance", "It measures AC only", "It is smaller"], "It draws zero current from the cell at null point", "No internal potential drop Ir occurs at balance."),
        (2, "Force per unit length between two parallel straight conductors carrying currents in the SAME direction is:", ["Attractive", "Repulsive", "Zero", "Perpendicular"], "Attractive", "Parallel currents attract; antiparallel currents repel."),
        (3, "At resonance in a series LCR AC circuit, what is the phase difference between voltage and current?", ["0°", "90°", "45°", "180°"], "0°", "XL = XC => impedance Z = R (purely resistive)."),
        (3, "Lenz's Law of electromagnetic induction embodies the law of conservation of:", ["Energy", "Charge", "Mass", "Magnetic flux"], "Energy", "Induced EMF opposes the cause, requiring mechanical work."),
        (4, "Which electromagnetic waves have the shortest wavelength and highest frequency?", ["Gamma rays", "X-rays", "Ultraviolet", "Microwaves"], "Gamma rays", "Nuclear transitions emit gamma rays."),
        (5, "In Young's Double-Slit Experiment, if slit separation d is halved, fringe width β:", ["Doubles", "Halves", "Quadruples", "Remains same"], "Doubles", "β = λD / d."),
        (5, "Which phenomenon proves that light waves are transverse in nature?", ["Polarisation", "Interference", "Diffraction", "Refraction"], "Polarisation", "Only transverse waves can be polarised."),
        (6, "In photoelectric effect, maximum kinetic energy of photoelectrons depends linearly on:", ["Frequency of incident light (above threshold)", "Intensity of light", "Exposure time", "Area of emitter"], "Frequency of incident light (above threshold)", "Kmax = hν - φ₀."),
        (7, "Nuclear forces between nucleons inside a nucleus are:", ["Short-range, charge-independent, and strongly attractive", "Long-range gravitational", "Purely electrostatic", "Repulsive at all distances"], "Short-range, charge-independent, and strongly attractive", "Acts over ~1–2 fm."),
        (8, "In a p-n junction diode under forward bias, the width of the depletion layer:", ["Decreases", "Increases", "Remains constant", "Becomes infinite"], "Decreases", "Applied voltage opposes built-in barrier potential."),
        (8, "Which logic gate outputs HIGH (1) only when ALL its inputs are HIGH (1)?", ["AND gate", "OR gate", "NAND gate", "XOR gate"], "AND gate", "Y = A · B."),
    ],
    "vsa": [
        (0, "State Gauss's Theorem in Electrostatics and write its integral expression.", "Total electric flux through a closed surface equals 1/ε₀ times net enclosed charge: ∮ E·dA = q_in / ε₀.", "Applies to any closed Gaussian surface."),
        (1, "Define Drift Velocity and write its relation with electric current I.", "Average velocity of free electrons opposite to E: I = n e A v_d.", "v_d = (eE/m)τ."),
        (2, "How is a Moving Coil Galvanometer converted into an Ammeter?", "By connecting a low-resistance Shunt (S) in parallel with the galvanometer coil.", "S = Ig G / (I - Ig)."),
        (6, "Define Threshold Frequency and Work Function in photoelectric emission.", "Threshold frequency ν₀ is minimum frequency to eject electrons; Work function φ₀ = hν₀ is minimum energy.", "Characteristic of metal."),
        (8, "Draw/describe energy bands of Intrinsic Semiconductors vs Conductors at room temperature.", "Conductor: overlapping valence & conduction bands; Semiconductor: small forbidden gap (~1 eV).", "Si = 1.1 eV, Ge = 0.7 eV."),
    ],
    "sa": [
        (0, "Derive electric field on the equatorial line of an electric dipole of moment p.", "E = (1/4πε₀) · p / (r² + a²)^(3/2); for r >> a, E = p / (4πε₀ r³) opposite to p.", "Vector addition of +q and -q fields."),
        (1, "Derive the balanced condition of a Wheatstone Bridge using Kirchhoff's laws.", "When Ig = 0, I1 P = I2 R and I1 Q = I2 S => P/Q = R/S.", "Null deflection condition."),
        (3, "Derive expression for Impedance Z and Resonant Frequency f₀ of a series LCR circuit.", "Z = √(R² + (XL - XC)²); at resonance XL = XC => f₀ = 1/(2π√(LC)).", "Phasor diagram method."),
        (5, "Derive Lens Maker's Formula for a thin convex lens in air.", "1/f = (n - 1)(1/R1 - 1/R2).", "Combines refraction at two spherical surfaces."),
        (5, "Compare Interference and Diffraction of light on three key points.", "Interference: two coherent sources, equal-width bright fringes, completely dark minima; Diffraction: single slit wavelets, central max twice as wide, decreasing intensity.", "Core Wave Optics."),
        (7, "Explain Mass Defect and Binding Energy per nucleon curve.", "Δm = Zmp + (A-Z)mn - M; BE = Δm·c²; peak near Fe-56 explains stability, fission & fusion.", "Einstein mass-energy equivalence."),
        (8, "Explain working of a Full-Wave Bridge/Centre-Tap Rectifier with input/output waveforms.", "Two diodes conduct alternately on positive and negative half-cycles, producing unidirectional pulsating DC.", "Include capacitor filter note."),
    ],
    "la": [
        (2, "State Biot-Savart Law and derive magnetic field at a point on the axis of a circular current loop.", "dB = (μ₀/4π)(I dl sinθ)/r²; B_axis = μ₀ I R² / [2(R² + x²)^(3/2)].", "5-mark ISC derivation."),
        (5, "Draw ray diagram of a Compound Microscope for distinct vision and derive its magnifying power.", "M = m_o × m_e = (v_o / u_o)(1 + D / f_e) ≈ (L / f_o)(1 + D / f_e).", "Label objective, eyepiece, final virtual inverted image."),
        (7, "State Bohr's postulates for Hydrogen atom and derive radii of nth stationary orbit and energy En.", "mvr = nh/(2π); r_n ∝ n², E_n = -13.6/n² eV.", "Explains Lyman, Balmer, Paschen series."),
    ]
}

CHEMISTRY_SPECS = {
    "mcqs": [
        (0, "Which colligative property is best suited for determining molar mass of proteins/polymers?", ["Osmotic pressure", "Elevation in boiling point", "Depression in freezing point", "Relative lowering of vapour pressure"], "Osmotic pressure", "Measurable at room temp with large magnitude even for dilute macromolecular solutions."),
        (0, "An ideal solution obeys Raoult's Law across all concentrations and has:", ["ΔH_mix = 0 and ΔV_mix = 0", "ΔH_mix > 0", "ΔV_mix < 0", "Azeotrope formation"], "ΔH_mix = 0 and ΔV_mix = 0", "A-B interactions equal A-A and B-B interactions."),
        (1, "According to Kohlrausch's Law, limiting molar conductivity of an electrolyte equals:", ["Sum of individual limiting ionic conductivities of cation and anion", "Product of resistances", "Zero at infinite dilution", "Cell constant × conductance"], "Sum of individual limiting ionic conductivities of cation and anion", "Λ°m = ν+ λ°+ + ν- λ°-."),
        (2, "What are the units of the rate constant k for a first-order reaction?", ["s⁻¹ (time⁻¹)", "mol L⁻¹ s⁻¹", "L mol⁻¹ s⁻¹", "L² mol⁻² s⁻¹"], "s⁻¹ (time⁻¹)", "Rate = k[A]¹ => k has units time⁻¹."),
        (3, "Why do transition elements show variable oxidation states?", ["Small energy difference between (n-1)d and ns orbitals", "High atomic mass", "Inert pair effect only", "Empty p-orbitals"], "Small energy difference between (n-1)d and ns orbitals", "Both ns and (n-1)d electrons participate in bonding."),
        (4, "What is the IUPAC name of [Co(NH₃)₅Cl]Cl₂?", ["Pentaamminechloridocobalt(III) chloride", "Chloridopentaamminecobalt(II) chloride", "Cobalt pentaammine trichloride", "Pentaamminecobalt(III) chloride"], "Pentaamminechloridocobalt(III) chloride", "Alphabetical ligands: ammine before chlorido; Co is +3."),
        (5, "Which alkyl halide undergoes SN1 reaction fastest?", ["(CH₃)₃C-Br (tert-butyl bromide)", "CH₃Br", "CH₃CH₂Br", "(CH₃)₂CH-Br"], "(CH₃)₃C-Br (tert-butyl bromide)", "3° carbocation intermediate is most stable via hyperconjugation."),
        (6, "Which reagent distinguishes Phenol from Ethanol by giving a violet colouration?", ["Neutral FeCl₃ solution", "Lucas reagent", "Tollens' reagent", "Iodoform"], "Neutral FeCl₃ solution", "Phenol forms violet iron(III) phenoxide complex."),
        (7, "Aldehydes lacking α-hydrogen (e.g. HCHO, C₆H₅CHO) undergo disproportionation in conc. NaOH via:", ["Cannizzaro Reaction", "Aldol Condensation", "Clemmensen Reduction", "Rosenmund Reduction"], "Cannizzaro Reaction", "Self-oxidation to carboxylate + reduction to alcohol."),
        (7, "Which reagent reduces ketones to alkanes under acidic conditions (Zn-Hg / conc. HCl)?", ["Clemmensen Reduction", "Wolff-Kishner Reduction", "Stephen Reaction", "Etard Reaction"], "Clemmensen Reduction", "Wolff-Kishner uses NH₂NH₂ / KOH."),
        (8, "Which test distinguishes primary, secondary, and tertiary amines using benzenesulphonyl chloride?", ["Hinsberg's Test", "Carbylamine Test", "Biuret Test", "Fehling's Test"], "Hinsberg's Test", "1° gives alkali-soluble sulphonamide; 2° gives insoluble; 3° no reaction."),
        (8, "Carbylamine reaction (isocyanide test) is given exclusively by:", ["Primary amines (aliphatic & aromatic)", "Secondary amines", "Tertiary amines", "Amides"], "Primary amines (aliphatic & aromatic)", "R-NH₂ + CHCl₃ + 3KOH -> R-NC + 3KCl + 3H₂O."),
        (9, "Which vitamin deficiency causes Scurvy (bleeding gums)?", ["Vitamin C (Ascorbic acid)", "Vitamin A", "Vitamin D", "Vitamin B12"], "Vitamin C (Ascorbic acid)", "Water-soluble antioxidant vitamin."),
        (9, "The two strands of a DNA double helix are held together by:", ["Hydrogen bonds between complementary base pairs (A=T, G≡C)", "Peptide bonds", "Glycosidic bonds", "Disulphide bridges"], "Hydrogen bonds between complementary base pairs (A=T, G≡C)", "Specific purine-pyrimidine pairing."),
    ],
    "vsa": [
        (0, "Define van 't Hoff factor (i) and state its value for complete dissociation of K₂SO₄.", "i = observed/normal colligative property; for K₂SO₄ -> 2K⁺ + SO₄²⁻, i = 3.", "Accounts for association/dissociation."),
        (2, "Write Arrhenius equation and define Activation Energy (Ea).", "k = A e^(-Ea/RT); Ea is minimum extra energy reactant molecules need to cross the energy barrier.", "Rate rises exponentially with T."),
        (4, "Why is [Ni(CN)₄]²⁻ diamagnetic while [NiCl₄]²⁻ is paramagnetic?", "Strong-field CN⁻ pairs Ni²⁺ (3d⁸) electrons in dsp² square planar (0 unpaired); weak-field Cl⁻ leaves 2 unpaired in sp³ tetrahedral.", "Crystal Field Splitting Δ."),
        (6, "Write the Williamson Ether Synthesis equation for preparing Methoxyethane.", "CH₃CH₂ONa + CH₃Br -> CH₃CH₂-O-CH₃ + NaBr.", "SN2 attack of alkoxide on 1° alkyl halide."),
        (9, "Distinguish between Fibrous and Globular Proteins with one example each.", "Fibrous: elongated, water-insoluble (Keratin); Globular: spherical, water-soluble (Insulin/Albumin).", "Quaternary/tertiary folding differs."),
    ],
    "sa": [
        (1, "State Nernst Equation for a Daniell cell and calculate E_cell when [Zn²⁺] = 0.1 M, [Cu²⁺] = 1.0 M (E° = 1.10 V).", "E = E° - (0.059/2) log([Zn²⁺]/[Cu²⁺]) = 1.10 - 0.0295(-1) = 1.1295 V.", "298 K Nernst calculation."),
        (2, "Derive integrated rate equation and half-life t₁/₂ for a First-Order reaction.", "k = (2.303/t) log([R]₀/[R]); t₁/₂ = 0.693/k (independent of initial concentration).", "Core Chemical Kinetics."),
        (3, "Explain Lanthanoid Contraction, its cause, and two consequences.", "Poor 4f shielding increases effective nuclear charge; causes 4d/5d identical radii (Zr/Hf) and basicity decrease across La(OH)₃ to Lu(OH)₃.", "f-block periodicity."),
        (5, "Explain why Chlorobenzene is much less reactive towards nucleophilic substitution than Chloroethane.", "Resonance gives C-Cl partial double-bond character, sp² carbon holds bond tighter, and phenyl cation instability.", "Dow's process needs harsh conditions."),
        (7, "Give balanced equations for Aldol Condensation of Ethanal and Cross-Aldol with Propanal.", "2CH₃CHO --(dil. NaOH)--> CH₃CH(OH)CH₂CHO --(Δ)--> CH₃CH=CHCHO + H₂O.", "Requires α-hydrogen."),
        (8, "Why is Aniline a weaker base than Methylamine (CH₃NH₂)?", "Lone pair on N in aniline delocalises into benzene ring (resonance), whereas +I effect of CH₃ increases electron density in methylamine.", "Anilinium ion also less solvated."),
        (9, "Explain Peptide Bond formation and Zwitterion structure of α-amino acids.", "CO-NH amide link between -COOH and -NH₂; dipolar H₃N⁺-CHR-COO⁻ ion at isoelectric point.", "Biomolecules fundamentals."),
    ],
    "la": [
        (1, "Explain construction and electrode reactions of a Lead Storage Battery and a H₂-O₂ Fuel Cell.", "Lead anode + PbO₂ cathode in 38% H₂SO₄ (reversible on charging); Fuel cell: 2H₂ + O₂ -> 2H₂O (~70% efficiency, pollution-free).", "5-mark ISC Electrochemistry."),
        (3, "Describe the preparation of Potassium Dichromate (K₂Cr₂O₇) from Chromite ore (FeCr₂O₄) and its oxidising action on Fe²⁺ & I⁻.", "3-step fusion/acidification/KCl crystallisation; Cr₂O₇²⁻ + 6Fe²⁺ + 14H⁺ -> 2Cr³⁺ + 6Fe³⁺ + 7H₂O.", "Balanced ionic equations."),
        (7, "Distinguish chemically between: (a) Propanal & Propanone, (b) Formic acid & Acetic acid, (c) Ethanol & Phenol.", "(a) Tollens'/Fehling's (+ for propanal), (b) Tollens'/KMnO₄ (+ for HCOOH), (c) Neutral FeCl₃ (violet for phenol) / Iodoform (+ for ethanol).", "Organic qualitative analysis."),
    ]
}

BIOLOGY_SPECS = {
    "mcqs": [
        (0, "Which layer of the anther wall provides nourishment to developing pollen grains?", ["Tapetum", "Endothecium", "Epidermis", "Middle layers"], "Tapetum", "Tapetal cells are polyploid and dense-cytoplasmed."),
        (0, "In human females, fertilisation of the ovum normally takes place in which region?", ["Ampullary-isthmic junction of Fallopian tube", "Uterine cervix", "Vagina", "Ovary"], "Ampullary-isthmic junction of Fallopian tube", "Sperm meets ovum in the ampulla."),
        (1, "Which Assisted Reproductive Technology injects a single sperm directly into the ovum cytoplasm?", ["ICSI (Intracytoplasmic Sperm Injection)", "GIFT", "ZIFT", "IUI"], "ICSI (Intracytoplasmic Sperm Injection)", "Used for severe male infertility."),
        (2, "Which enzyme synthesises the new DNA strand in 5' -> 3' direction during replication?", ["DNA polymerase III", "DNA helicase", "DNA ligase", "Topoisomerase"], "DNA polymerase III", "Leading strand continuous; lagging strand Okazaki fragments."),
        (2, "In the Lac Operon of E. coli, what acts as the inducer binding the repressor protein?", ["Allolactose (Lactose)", "Glucose", "Tryptophan", "RNA polymerase"], "Allolactose (Lactose)", "Turns operon ON to transcribe lacZ, lacY, lacA."),
        (3, "In the Hardy-Weinberg equation p² + 2pq + q² = 1, what does 2pq represent?", ["Frequency of heterozygous individuals", "Homozygous dominant", "Homozygous recessive", "Mutation rate"], "Frequency of heterozygous individuals", "Genetic equilibrium under zero evolutionary forces."),
        (3, "Thorns of Bougainvillea and tendrils of Cucurbita are examples of:", ["Homologous organs (divergent evolution)", "Analogous organs", "Vestigial organs", "Atavism"], "Homologous organs (divergent evolution)", "Both are modified axillary buds."),
        (4, "Which antibody class is abundant in colostrum (mother's first milk) providing passive immunity?", ["IgA", "IgE", "IgG", "IgM"], "IgA", "Secretory IgA protects infant mucosal surfaces."),
        (4, "Which bacterium is used commercially to produce the clot-buster enzyme Streptokinase?", ["Streptococcus", "Lactobacillus", "Saccharomyces", "Aspergillus"], "Streptococcus", "Removes clots in myocardial infarction patients."),
        (5, "In PCR (Polymerase Chain Reaction), which thermostable enzyme extends primers at 72°C?", ["Taq polymerase (from Thermus aquaticus)", "EcoRI", "Reverse transcriptase", "Ligase"], "Taq polymerase (from Thermus aquaticus)", "Withstands 94°C denaturation step."),
        (5, "Bt cotton is engineered with cry genes from Bacillus thuringiensis to resist:", ["Bollworm (Lepidopteran pests)", "Fungal wilt", "Drought only", "Viral mosaic"], "Bollworm (Lepidopteran pests)", "Crystal protein lyses alkaline insect midgut."),
        (6, "Which ecological pyramid is ALWAYS upright in every natural ecosystem?", ["Pyramid of Energy", "Pyramid of Biomass", "Pyramid of Numbers", "None"], "Pyramid of Energy", "10% Lindeman energy transfer law prevents inversion."),
        (6, "Which hot-spot conservation strategy protects threatened species inside their natural habitat?", ["In-situ conservation (National Parks, Biosphere Reserves)", "Ex-situ conservation", "Cryopreservation", "Botanical gardens"], "In-situ conservation (National Parks, Biosphere Reserves)", "Preserves whole ecosystem interactions."),
        (2, "Which genetic disorder results from trisomy of chromosome 21?", ["Down's Syndrome", "Turner's Syndrome", "Klinefelter's Syndrome", "Haemophilia"], "Down's Syndrome", "47, XX/XY + 21."),
    ],
    "vsa": [
        (0, "Define Double Fertilisation in angiosperms and name its two products.", "Syngamy (egg + male gamete -> diploid zygote) + Triple fusion (2 polar nuclei + male gamete -> triploid PEN).", "Unique to flowering plants."),
        (2, "Distinguish between Transcription and Translation in protein synthesis.", "Transcription copies DNA template into mRNA in nucleus; Translation decodes mRNA codons into polypeptide at ribosomes.", "Central dogma of molecular biology."),
        (4, "Distinguish between Active Immunity and Passive Immunity with one example each.", "Active: host produces own antibodies (vaccination/infection, slow, memory); Passive: readymade antibodies injected (anti-venom/colostrum IgA, fast, no memory).", "Core Immunology."),
        (5, "What is a Palindromic DNA sequence? Give EcoRI's recognition site.", "Sequence reading identical on 5'->3' strands: 5'-GAATTC-3' / 3'-CTTAAG-5'.", "Produces sticky ends."),
        (6, "State the 10% Law of energy transfer in a food chain.", "Only ~10% of energy at one trophic level passes to the next; 90% is lost as heat/respiration.", "Limits food chain to 4–5 trophic levels."),
    ],
    "sa": [
        (0, "Describe the hormonal regulation of the Menstrual Cycle (FSH, LH, Estrogen, Progesterone).", "FSH stimulates follicle -> Estrogen rebuilds endometrium -> LH surge triggers ovulation (Day 14) -> Corpus luteum secretes Progesterone.", "4 phases: menstrual, follicular, ovulatory, luteal."),
        (2, "Explain Meselson and Stahl's experiment proving semi-conservative DNA replication.", "Grew E. coli in ¹⁵NH₄Cl then shifted to ¹⁴NH₄Cl; CsCl density gradient showed hybrid band at Gen 1 and 50:50 hybrid:light at Gen 2.", "Confirmed Watson-Crick model."),
        (2, "Explain Incomplete Dominance in Snapdragon (Antirrhinum) with a cross.", "Red (RR) × White (rr) -> F1 Pink (Rr); F2 ratio 1 Red : 2 Pink : 1 White (phenotypic = genotypic).", "Deviates from Mendelian dominance."),
        (3, "List the five factors known to disrupt Hardy-Weinberg equilibrium.", "Gene migration/flow, Genetic drift, Mutation, Genetic recombination, Natural selection.", "Drives evolutionary change."),
        (4, "Explain the life cycle of HIV inside a human Helper T-lymphocyte (CD4).", "Viral RNA -> reverse transcriptase -> viral DNA -> integrates into host genome -> hijacks host to bud new virions, depleting T-cells.", "Causes immunodeficiency."),
        (5, "Explain Gel Electrophoresis for separating DNA fragments.", "Negatively charged DNA migrates towards anode through agarose matrix; smaller fragments move farther; stained with EtBr under UV.", "Used in rDNA & forensics."),
        (6, "Explain Logistic Growth (Verhulst-Pearl) curve and Carrying Capacity K.", "dN/dt = rN((K - N)/K); S-shaped sigmoid curve with lag, log, deceleration, and asymptote phases.", "Realistic under limited resources."),
    ],
    "la": [
        (0, "Explain Spermatogenesis and Oogenesis in humans with a labelled schematic flow and ploidy levels.", "Spermatogonia (2n) -> Primary (2n) -> Secondary (n) -> Spermatids (n) -> 4 sperms; Oogenesis forms 1 ovum (n) + polar bodies.", "5-mark ISC Biology."),
        (2, "Describe the structure of a Nucleosome and Griffith/Avery-MacLeod-McCarty/Hershey-Chase proof that DNA is genetic material.", "200 bp DNA wrapped around H2A,H2B,H3,H4 histone octamer; ³²P DNA entered E. coli while ³⁵S protein coat stayed outside.", "5-mark Molecular Biology."),
        (5, "Explain recombinant insulin (Humulin) production and ADA deficiency Gene Therapy.", "Eli Lilly joined A & B chains separately in E. coli via disulphide bonds; ADA cDNA retroviral vector in patient lymphocytes.", "5-mark Biotechnology Applications."),
    ]
}


if __name__ == "__main__":
    build_stem_subject("mathematics.js", "ISC_12_MATH_BANK", [
        "Section A: Relations, Functions & Inverse Trigonometric Functions",
        "Section A: Matrices & Determinants",
        "Section A: Continuity, Differentiability & Applications of Derivatives",
        "Section A: Integrals & Differential Equations",
        "Section A: Probability (Bayes Theorem & Random Variables)",
        "Section B: Vectors & Three-Dimensional Geometry (Lines & Planes)",
        "Section C: Application of Calculus in Commerce, Linear Regression & Linear Programming"
    ], math_paper)
    build_stem_subject("computerScience.js", "ISC_12_CS_BANK", [
        "Boolean Algebra (Laws, De Morgan Theorems, SOP/POS & Karnaugh Maps)",
        "Computer Hardware (Logic Gates, Half/Full Adders, Encoders, Decoders & Multiplexers)",
        "Propositional Logic & Truth Tables",
        "Java Implementation of Algorithms & Recursion",
        "Object-Oriented Programming in Java: Inheritance, Polymorphism & Interfaces",
        "Data Structures (Stacks, Queues, Linked Lists, Binary Trees & Complexity)"
    ], cs_java_paper)
    build_stem_subject("physics.js", "ISC_12_PHYSICS_BANK", [
        "Electrostatics (Coulomb Law, Electric Field, Gauss Theorem & Capacitance)",
        "Current Electricity (Kirchhoff Laws, Wheatstone Bridge & Potentiometer)",
        "Magnetic Effects of Current and Magnetism (Biot-Savart, Ampere Law & Moving Coil Galvanometer)",
        "Electromagnetic Induction and Alternating Currents (LCR, Resonance & Transformer)",
        "Electromagnetic Waves",
        "Optics (Ray Optics, Optical Instruments, Huygens Wave Theory, Interference & Diffraction)",
        "Dual Nature of Radiation and Matter",
        "Atoms and Nuclei (Bohr Model, Binding Energy, Fission & Fusion)",
        "Electronic Devices (Semiconductors, p-n Junction, Rectifiers & Logic Gates)"
    ], lambda p, chs: science_paper(p, chs, PHYSICS_SPECS))
    build_stem_subject("chemistry.js", "ISC_12_CHEMISTRY_BANK", [
        "Solutions (Raoult Law, Colligative Properties & van t Hoff Factor)",
        "Electrochemistry (Nernst Equation, Kohlrausch Law & Batteries)",
        "Chemical Kinetics (Rate Law, Order, Integrated Equations & Arrhenius Equation)",
        "d- and f-Block Elements (Transition Metals, KMnO4, K2Cr2O7 & Lanthanoids)",
        "Coordination Compounds (IUPAC, Werner Theory, VBT & Crystal Field Theory)",
        "Haloalkanes and Haloarenes (SN1/SN2 & Elimination)",
        "Alcohols, Phenols and Ethers",
        "Aldehydes, Ketones and Carboxylic Acids",
        "Organic Compounds Containing Nitrogen (Amines & Diazonium Salts)",
        "Biomolecules (Carbohydrates, Proteins, Enzymes, Vitamins & Nucleic Acids)"
    ], lambda p, chs: science_paper(p, chs, CHEMISTRY_SPECS))
    build_stem_subject("biology.js", "ISC_12_BIOLOGY_BANK", [
        "Sexual Reproduction in Flowering Plants & Human Reproduction",
        "Reproductive Health",
        "Molecular Inheritance & Principles of Variation (Mendel, Linkage, DNA Replication, Lac Operon)",
        "Evolution (Origin of Life, Hardy-Weinberg Principle & Human Evolution)",
        "Human Health and Diseases (Immunity, AIDS, Cancer & Microbes in Human Welfare)",
        "Biotechnology: Principles, Processes and Applications (rDNA, PCR, Bt Crops)",
        "Organisms and Populations, Ecosystem & Biodiversity Conservation"
    ], lambda p, chs: science_paper(p, chs, BIOLOGY_SPECS))
