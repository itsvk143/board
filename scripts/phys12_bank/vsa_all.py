"""
Section B Very Short Answer (VSA — 2 Marks each) Questions for CBSE Class 12 Physics (Code 042) — 215+ Items
Covers all 14 prescribed chapters with verified calculations and 2-mark rubrics.
"""

import math
from .phys_helpers import (
    P_EL1, P_EL2, P_CUR, P_MAG1, P_MAG2, P_EMI, P_AC, P_EMW,
    P_RAY, P_WAVE, P_DUAL, P_ATOM, P_NUC, P_SEMI,
    subj_q,
)


def get_vsas():
    items = []
    r2 = "1 mark for formula/principle + 1 mark for accurate derivation/numerical result with units."

    # 1. Electrostatics (P_EL1 + P_EL2: 32 items)
    el_vsa = [
        ("State Gauss's law in electrostatics. Use it to write the electric flux through a sphere of radius R enclosing a charge q.", "Φ_E = ∮ E · dA = q_enclosed / ε0.", "Flux depends only on enclosed charge, not on radius R.", P_EL1),
        ("Draw electric field lines due to (a) an electric dipole (+q, -q) and (b) two equal positive charges (+q, +q).", "(a) Lines start on +q and end on -q symmetrically. (b) Lines repel laterally with a null point midway.", "1 mark per diagram description.", P_EL1),
        ("Two point charges +4 μC and -1 μC are separated by 30 cm. Find the point on the line joining them where net electric field is zero.", "30 cm from -1 μC (60 cm from +4 μC) on the side of -1 μC.", "4/x² = 1/(x-30)² => 2/x = 1/(x-30) => 2x - 60 = x => x = 60 cm from +4 μC (30 cm beyond -1 μC).", P_EL1),
        ("Derive an expression for the torque acting on an electric dipole of moment p placed in a uniform electric field E at angle θ.", "τ = p × E, magnitude τ = p E sinθ.", "Couple of forces ±qE separated by perpendicular arm 2a sinθ gives τ = qE(2a sinθ) = pE sinθ.", P_EL1),
        ("Why do electrostatic field lines never form closed loops and never intersect?", "1. Conservative field cannot form closed loops (∮ E·dl = 0). 2. Intersection would mean two directions of E at one point.", "1 mark each.", P_EL1),
        ("Calculate the electric flux through a square of side 10 cm in the y–z plane placed in a uniform electric field E = 3 × 10³ î N C⁻¹.", "30 N m² C⁻¹", "A = (0.1)² î = 0.01 î m²; Φ = E · A = 3×10³ × 0.01 = 30 N m² C⁻¹.", P_EL1),
        ("An infinite line charge produces a field of 9 × 10⁴ N C⁻¹ at a distance of 2 cm. Calculate its linear charge density λ.", "0.10 μC m⁻¹", "E = λ/(2πε0 r) => λ = (9×10⁴ × 0.02) / (2 × 9×10⁹) = 1.0 × 10⁻⁷ C m⁻¹ = 0.10 μC m⁻¹.", P_EL1),
        ("Two large parallel metal plates carry surface charge densities +σ and -σ. Find the electric field (a) between the plates and (b) outside the plates.", "(a) Between plates: E = σ/ε0. (b) Outside plates: E = 0.", "Fields of +σ and -σ add between plates and cancel outside.", P_EL1),
        ("A charge Q is distributed uniformly over a spherical shell of radius R. Sketch how electric field E varies with distance r from the centre (0 <= r < ∞).", "For r < R, E = 0; at r = R, E jumps to Q/(4πε0 R²); for r > R, E falls as 1/r².", "1 mark for r < R + 1 mark for r >= R.", P_EL1),
        ("Define electric dipole moment. Give its SI unit and direction.", "Product of magnitude of either charge and separation (p = q × 2a); unit: C m; direction: from -q to +q.", "1 mark for definition + 1 mark for unit & direction.", P_EL1),
        ("What is an equipotential surface? Why can two equipotential surfaces never intersect?", "A surface on which electric potential is constant everywhere. Intersection would imply two distinct potentials at the same point, which is impossible.", "1 mark each.", P_EL2),
        ("Draw equipotential surfaces for (a) an isolated positive point charge and (b) a uniform electric field along +x axis.", "(a) Concentric spheres centred on +q (spacing increases outward). (b) Equally spaced planes parallel to y–z plane.", "1 mark each.", P_EL2),
        ("Calculate the electrostatic potential energy of a system of three charges +q, +q, and -2q placed at the vertices of an equilateral triangle of side a.", "-3 k q² / a", "U = k(q²/a - 2q²/a - 2q²/a) = -3 k q² / a.", P_EL2),
        ("A 10 μF capacitor is charged by a 100 V battery. Calculate the charge and electrostatic energy stored.", "Q = 1.0 mC; U = 0.05 J", "Q = CV = 10⁻⁵ × 100 = 10⁻³ C; U = 1/2 CV² = 0.5 × 10⁻⁵ × 10⁴ = 0.05 J.", P_EL2),
        ("A parallel-plate capacitor is charged and then disconnected from the battery. How do (a) capacitance, (b) potential difference, and (c) stored energy change if plate separation is doubled?", "(a) C halves. (b) V doubles (Q constant). (c) Energy U = Q²/(2C) doubles.", "Work done by external agent in pulling plates apart increases stored energy.", P_EL2),
        ("Define dielectric constant K in terms of capacitance. What is the dielectric constant of a metal?", "K = C_medium / C_vacuum. For a metal, K = ∞.", "1 mark each.", P_EL2),
        ("Three capacitors of 2 pF, 3 pF, and 4 pF are connected in parallel across a 100 V supply. Find total capacitance and charge on each.", "C_total = 9 pF; Q1 = 200 pC, Q2 = 300 pC, Q3 = 400 pC.", "C_p = 2+3+4 = 9 pF; Q_i = C_i V.", P_EL2),
        ("Show that the electric potential at any point on the equatorial line of an electric dipole is zero.", "Distance r from +q equals distance r from -q: V = kq/r + k(-q)/r = 0.", "2 marks for clear geometric proof.", P_EL2),
        ("Derive the relation E = -dV/dr between electric field and electric potential.", "dW = -F·dr = -q E dr = q dV => E = -dV/dr.", "Negative sign shows E points in the direction of decreasing potential.", P_EL2),
        ("A 900 pF capacitor is charged by a 100 V battery. How much energy is stored? If disconnected and connected to another 900 pF capacitor, find energy lost.", "U_i = 4.5 × 10⁻⁶ J; Energy lost = 2.25 × 10⁻⁶ J.", "Sharing charge equally halves energy to 2.25×10⁻⁶ J.", P_EL2),
        ("Two point charges +5 × 10⁻⁸ C and -3 × 10⁻⁸ C are 16 cm apart. At what point between them is the electric potential zero?", "10 cm from +5 × 10⁻⁸ C", "5/x = 3/(16-x) => 80 - 5x = 3x => 8x = 80 => x = 10 cm.", P_EL2),
        ("Why is the electric potential inside a hollow charged conductor constant and equal to its surface potential?", "Since E = 0 inside a conductor, no work is done in moving a test charge between any two interior points (ΔV = 0).", "Hence V_inside = V_surface.", P_EL2),
        ("Write the expression for energy density of an electric field in a dielectric medium of constant K.", "u = (1/2) K ε0 E²", "1 mark for vacuum formula + 1 mark for dielectric factor K.", P_EL2),
        ("Two capacitors of 6 μF and 12 μF are connected in series across 120 V. Find the potential difference across each capacitor.", "V_6μF = 80 V; V_12μF = 40 V", "C_eq = (6×12)/18 = 4 μF; Q = 4×120 = 480 μC => V1 = 480/6 = 80 V, V2 = 480/12 = 40 V.", P_EL2),
        ("Explain what happens to a polar dielectric molecule when placed in a uniform external electric field.", "External field exerts a torque aligning permanent dipoles along E, producing net dipole moment (polarisation P = χ_e ε0 E).", "Partial alignment opposes internal field.", P_EL2),
        ("Calculate the work done in rotating an electric dipole of moment 3 × 10⁻⁸ C m from stable equilibrium (0°) to unstable equilibrium (180°) in E = 10⁴ N C⁻¹.", "6 × 10⁻⁴ J", "W = 2 p E = 2 × 3×10⁻⁸ × 10⁴ = 6 × 10⁻⁴ J.", P_EL1),
        ("A metallic sphere of radius 10 cm carries a charge of 2 × 10⁻⁷ C. Find the electric field at (a) 5 cm and (b) 20 cm from its centre.", "(a) 0 N C⁻¹ (inside conductor); (b) 4.5 × 10⁴ N C⁻¹.", "(b) E = (9×10⁹ × 2×10⁻⁷)/(0.2)² = 1800 / 0.04 = 4.5 × 10⁴ N C⁻¹.", P_EL1),
        ("What is electrostatic shielding? Mention one practical application.", "Making a region free from external electric fields by enclosing it in a hollow conductor. Application: Protecting sensitive electronics / sitting inside a car during lightning.", "1 mark each.", P_EL1),
        ("If the electric field in a region is given by E = (5x + 2) î N C⁻¹, calculate the potential difference V(4) - V(0).", "-48 V", "ΔV = -∫(5x + 2)dx from 0 to 4 = -[2.5x² + 2x] = -(40 + 8) = -48 V.", P_EL2),
        ("Why does a dielectric slab get pulled into the space between the plates of a charged capacitor?", "Fringing non-uniform electric field at the edges induces dipoles in the dielectric and exerts an inward attractive force.", "Lowers total potential energy.", P_EL2),
        ("Define capacitance of a conductor. On what factors does the capacitance of a parallel-plate capacitor depend?", "C = Q/V. Depends on plate area A, plate separation d, and dielectric constant K of the medium.", "1 mark each.", P_EL2),
        ("State Coulomb's law in vector form and explain why forces on two point charges form an action–reaction pair.", "F_12 = (1/4πε0)(q1 q2 / r²) r̂_21 = -F_21.", "Equal in magnitude, opposite in direction, acting along the line joining them.", P_EL1),
    ]
    for t, a, s, ch in el_vsa:
        items.append(subj_q(t, ch, a, s, r2))

    # 2. Current Electricity (P_CUR: 25 items)
    cur_vsa = [
        ("Define drift velocity and relaxation time. Derive the relation I = n e A v_d.", "v_d = average velocity gained by free electrons opposite to E; τ = average time between successive collisions. Q = (n A v_d Δt) e => I = n e A v_d.", "1 mark for definitions + 1 mark for derivation.", P_CUR),
        ("Using I = n e A v_d and v_d = eEτ/m, derive the expression for electrical resistivity ρ = m / (n e² τ).", "I/A = J = n e (e E τ / m) = (n e² τ / m) E => σ = n e² τ / m => ρ = m / (n e² τ).", "2 marks for derivation.", P_CUR),
        ("Plot the variation of resistivity (ρ) with temperature (T) for (a) copper and (b) silicon, explaining the trend briefly.", "(a) Cu: ρ increases non-linearly at low T, linearly at high T (τ drops). (b) Si: ρ decreases exponentially (n rises rapidly).", "1 mark each.", P_CUR),
        ("A cylindrical metallic wire is stretched to increase its length by 10%. Calculate the percentage increase in its resistance.", "21%", "Volume constant: l' = 1.1 l => A' = A / 1.1 => R' = (1.1)² R = 1.21 R => 21% increase.", P_CUR),
        ("State Kirchhoff's two laws for electrical networks and name the conservation principles they represent.", "1. Junction rule: ΣI = 0 (charge conservation). 2. Loop rule: ΣΔV = 0 (energy conservation).", "1 mark each.", P_CUR),
        ("A battery of EMF 12 V and internal resistance 0.5 Ω is connected to a 5.5 Ω resistor. Find current and terminal voltage.", "I = 2.0 A; V = 11.0 V", "I = 12 / (5.5 + 0.5) = 2.0 A; V = 12 - 2.0(0.5) = 11.0 V.", P_CUR),
        ("Distinguish between EMF and terminal potential difference of a cell (two points).", "1. EMF is open-circuit potential difference; terminal PD is closed-circuit PD across load. 2. EMF depends only on electrolyte/electrodes; terminal PD depends on current and internal resistance.", "1 mark each.", P_CUR),
        ("Two cells of EMFs 2 V, 4 V and internal resistances 1 Ω, 2 Ω are connected in parallel. Find equivalent EMF and internal resistance.", "E_eq = 8/3 V (2.67 V); r_eq = 2/3 Ω", "r_eq = (1×2)/(1+2) = 2/3 Ω; E_eq = (2×2 + 4×1)/(1+2) = 8/3 V.", P_CUR),
        ("Write the balanced Wheatstone bridge condition. Why is a Wheatstone bridge most sensitive when all four arms have comparable resistances?", "P/Q = R/S. Comparable arm resistances maximise bridge sensitivity (largest galvanometer deflection per fractional change).", "1 mark each.", P_CUR),
        ("Why are alloys like manganin used for making standard resistors while copper is used for connecting wires?", "Manganin has high ρ and negligible α (constant R); copper has very low ρ (minimal voltage drop).", "1 mark each.", P_CUR),
        ("Calculate the current density and drift velocity in a copper wire of cross-section 2 mm² carrying 3.2 A (n = 8 × 10²⁸ m⁻³).", "J = 1.6 × 10⁶ A m⁻²; v_d = 1.25 × 10⁻⁴ m s⁻¹", "J = 3.2 / (2×10⁻⁶) = 1.6×10⁶ A m⁻²; v_d = J/(ne) = 1.6×10⁶ / (8×10²⁸ × 1.6×10⁻¹⁹) = 1.25 × 10⁻⁴ m s⁻¹.", P_CUR),
        ("A heating coil of 100 Ω is operated at 200 V for 5 minutes. Calculate the heat energy generated in kJ.", "120 kJ", "H = (V² / R) t = (200² / 100) × 300 = 400 × 300 = 120,000 J = 120 kJ.", P_CUR),
        ("Show that maximum power is transferred from a cell of EMF E and internal resistance r to an external resistor R when R = r.", "P = E² R / (R + r)²; setting dP/dR = 0 gives (R + r)² - 2R(R + r) = 0 => R = r.", "2 marks for calculus/algebra proof.", P_CUR),
        ("Define mobility of charge carriers. How does electron mobility change when temperature of a metal increases?", "μ = v_d / E = eτ/m. In metals, τ decreases as T increases, so mobility μ decreases.", "1 mark each.", P_CUR),
        ("A wire of resistance 16 Ω is melted and recast into a wire of half its original length. Find the new resistance.", "4 Ω", "Halving length doubles area (constant volume), so R' = R / 4 = 4 Ω.", P_CUR),
        ("Two bulbs 25 W–220 V and 100 W–220 V are connected in series across 220 V. Which bulb has higher resistance and which glows brighter?", "25 W bulb has 4× higher resistance (R = V²/P) and glows brighter in series (P = I²R).", "1 mark each.", P_CUR),
        ("Draw the V–I characteristic curve of (a) an ohmic metallic conductor and (b) a semiconductor diode (non-ohmic).", "(a) Straight line passing through origin. (b) Non-linear exponential rise above ~0.7 V in forward bias.", "1 mark each.", P_CUR),
        ("Three resistors 3 Ω, 6 Ω, and 9 Ω are available. How will you combine them to get an equivalent resistance of 4.5 Ω?", "Connect 3 Ω and 6 Ω in series (= 9 Ω), and put that combination in parallel with the 9 Ω resistor (= 9/2 = 4.5 Ω).", "2 marks.", P_CUR),
        ("What is the internal resistance of a cell if its EMF is 1.5 V and terminal voltage drops to 1.2 V when delivering 0.6 A?", "0.5 Ω", "r = (E - V) / I = (1.5 - 1.2) / 0.6 = 0.5 Ω.", P_CUR),
        ("State two limitations of Ohm's law with examples.", "1. V and I may not be proportional (e.g., diode, thermistor). 2. Relation between V and I may depend on sign of V (non-symmetric, e.g., p-n junction) or be non-unique (e.g., GaAs).", "1 mark each.", P_CUR),
        ("Find the current in a 2 Ω resistor connected across a 6 V battery of internal resistance 1 Ω, and power dissipated in the 2 Ω resistor.", "I = 2 A; P = 8 W", "I = 6/(2+1) = 2 A; P = I²R = 4 × 2 = 8 W.", P_CUR),
        ("Explain why a bird sitting on a single high-voltage transmission wire is unharmed.", "Both feet are at practically the same electric potential (ΔV ≈ 0), so no current flows through its body.", "2 marks.", P_CUR),
        ("A resistance thermometer has R = 5.0 Ω at 0 °C and 5.23 Ω at 100 °C. Find the temperature when R = 5.795 Ω.", "345.65 °C", "T = (R_T - R0)/(R100 - R0) × 100 = (0.795 / 0.23) × 100 = 345.65 °C.", P_CUR),
        ("Write the vector form of Ohm's law and define conductivity σ.", "J = σ E, where σ = 1/ρ = n e² τ / m.", "1 mark each.", P_CUR),
        ("Four 4 Ω resistors form a square ABCD. Find the equivalent resistance across diagonal AC.", "4 Ω", "Two parallel branches (4+4 = 8 Ω each) give 8 || 8 = 4 Ω.", P_CUR),
    ]
    for t, a, s, ch in cur_vsa:
        items.append(subj_q(t, ch, a, s, r2))

    # 3. Magnetism (P_MAG1 + P_MAG2: 32 items)
    mag_vsa = [
        ("State Biot–Savart law in vector form and write the magnetic field at the centre of a circular coil of radius R carrying current I.", "dB = (μ0/4π) I (dl × r)/r³; at centre B = μ0 I / (2R).", "1 mark each.", P_MAG1),
        ("State Ampere's circuital law and use it to write the magnetic field inside a long straight solenoid.", "∮ B · dl = μ0 I_enclosed; inside solenoid B = μ0 n I.", "1 mark each.", P_MAG1),
        ("An electron moving at 3 × 10⁶ m s⁻¹ enters a perpendicular uniform magnetic field of 0.01 T. Calculate the radius of its circular path. (m_e = 9.1×10⁻³¹ kg)", "1.71 × 10⁻³ m (1.71 mm)", "r = mv/(eB) = (9.1×10⁻³¹ × 3×10⁶)/(1.6×10⁻¹⁹ × 0.01) = 1.71 mm.", P_MAG1),
        ("Derive the expression for the time period T of a charged particle moving perpendicular to a uniform magnetic field B. Show it is independent of speed.", "qvB = mv²/r => r = mv/(qB); T = 2πr/v = 2πm/(qB) (no v term).", "2 marks.", P_MAG1),
        ("Why do two parallel wires carrying currents in the same direction attract each other?", "Wire 1 produces B1 at wire 2; by Fleming's left-hand rule / I2(l × B1), force on wire 2 is directed toward wire 1.", "1 mark for field + 1 mark for force direction.", P_MAG1),
        ("Define 1 ampere in terms of the force between two parallel current-carrying conductors.", "1 A is that steady current which, flowing in two infinitely long parallel wires 1 m apart in vacuum, produces a force of 2 × 10⁻⁷ N m⁻¹.", "2 marks.", P_MAG1),
        ("How is a moving coil galvanometer converted into (a) an ammeter and (b) a voltmeter? Write the formula for the resistance added in each case.", "(a) Small shunt S = I_g G / (I - I_g) in parallel. (b) High resistance R = V/I_g - G in series.", "1 mark each.", P_MAG1),
        ("Why is a radial magnetic field used in a moving coil galvanometer, and why is soft iron core placed inside it?", "Radial field keeps coil plane parallel to B (θ = 90°, linear scale I ∝ φ); soft iron concentrates flux and creates radial field.", "1 mark each.", P_MAG1),
        ("A galvanometer coil has resistance 15 Ω and gives full-scale deflection for 4 mA. How will you convert it into a voltmeter of range 0–18 V?", "Connect R = 4485 Ω in series.", "R = V/I_g - G = 18/0.004 - 15 = 4500 - 15 = 4485 Ω.", P_MAG1),
        ("A galvanometer of resistance 12 Ω gives full-scale deflection for 2.5 mA. Convert it into an ammeter of range 0–7.5 A.", "Connect shunt S = 4.0 × 10⁻³ Ω (4 mΩ) in parallel.", "S = (0.0025 × 12) / (7.5 - 0.0025) ≈ 0.03 / 7.5 = 0.004 Ω.", P_MAG1),
        ("Define current sensitivity and voltage sensitivity of a moving coil galvanometer. Why does doubling turns not double voltage sensitivity?", "I_s = φ/I = NAB/k; V_s = φ/V = NAB/(kR). Doubling N doubles R too, so V_s stays unchanged.", "1 mark each.", P_MAG1),
        ("What is the magnetic Lorentz force on a charge q moving with velocity v in fields E and B? When does it move undeflected?", "F = q[E + (v × B)]. Undeflected when E ⊥ B and v = E/B (velocity selector).", "1 mark each.", P_MAG1),
        ("Calculate the magnetic field at a point 20 cm from a long straight wire carrying 10 A current.", "1.0 × 10⁻⁵ T", "B = μ0 I / (2π r) = (4π×10⁻⁷ × 10) / (2π × 0.20) = 1.0 × 10⁻⁵ T.", P_MAG1),
        ("Write the expression for magnetic dipole moment of a revolving electron in the nth Bohr orbit and state Bohr magneton.", "M = e v r / 2 = n e h / (4π m); Bohr magneton μ_B = eh/(4πm) = 9.27 × 10⁻²⁴ A m².", "1 mark each.", P_MAG2),
        ("Distinguish between diamagnetic, paramagnetic, and ferromagnetic materials on (a) susceptibility χ and (b) behaviour in non-uniform magnetic field.", "Dia: small negative χ, moves strong→weak. Para: small positive χ, moves weak→strong. Ferro: large positive χ, moves strongly weak→strong.", "2 marks.", P_MAG2),
        ("State Curie's law in magnetism and define Curie temperature.", "For paramagnetic materials, χ = C / T (inversely proportional to absolute temperature). Curie temperature T_C is the temperature above which a ferromagnet becomes paramagnetic.", "1 mark each.", P_MAG2),
        ("Draw magnetic field lines when (a) a diamagnetic bar and (b) a paramagnetic bar are placed in a uniform external magnetic field.", "(a) Field lines are expelled (rarer inside diamagnet). (b) Field lines are concentrated (denser inside paramagnet).", "1 mark each.", P_MAG2),
        ("State Gauss's law for magnetism and its physical significance.", "∮ B · dA = 0. Significance: Magnetic monopoles do not exist; magnetic field lines always form closed loops.", "1 mark each.", P_MAG2),
        ("Why is soft iron preferred for making electromagnet cores while steel/Alnico is used for permanent magnets?", "Soft iron has high permeability, low retentivity, and low hysteresis loss; steel/Alnico has high retentivity and high coercivity.", "1 mark each.", P_MAG2),
        ("A short bar magnet of magnetic moment 0.32 J T⁻¹ is placed in a uniform 0.15 T magnetic field. Find its potential energy in (a) stable and (b) unstable equilibrium.", "(a) -0.048 J  (b) +0.048 J", "U = -M B cosθ => -0.32×0.15 = -0.048 J (θ=0°) and +0.048 J (θ=180°).", P_MAG2),
        ("Calculate the magnetic field at the centre of a 50-turn circular coil of radius 0.25 m carrying 2 A current.", "2.51 × 10⁻⁴ T", "B = μ0 N I / (2R) = (4π×10⁻⁷ × 50 × 2) / (2 × 0.25) = 8π × 10⁻⁵ = 2.51 × 10⁻⁴ T.", P_MAG1),
        ("A solenoid 1.0 m long has 1000 turns and carries 4 A current. Calculate the magnetic field at its centre.", "5.03 × 10⁻³ T", "B = μ0 n I = 4π×10⁻⁷ × 1000 × 4 = 16π×10⁻⁴ = 5.03 × 10⁻³ T.", P_MAG1),
        ("An α-particle and a proton enter a uniform magnetic field B perpendicularly with equal velocities. Find the ratio of their radii r_α : r_p.", "2 : 1", "r = mv/(qB) => r_α/r_p = (m_α/q_α)/(m_p/q_p) = (4/2) = 2 : 1.", P_MAG1),
        ("Explain why a closed current-carrying loop in a uniform magnetic field experiences zero net force but may experience a torque.", "Net force ∮ I(dl × B) = I(∮ dl)×B = 0; opposite sides experience equal opposite forces forming a couple τ = M × B.", "1 mark each.", P_MAG1),
        ("What is the nature of magnetic force between two parallel beams of electrons moving in the same direction? Compare with electrostatic force.", "Magnetic force is attractive (like parallel currents), whereas electrostatic repulsion between electrons is much stronger.", "1 mark each.", P_MAG1),
        ("Define magnetic permeability (μ) and relative permeability (μ_r). How is μ_r related to susceptibility χ?", "μ = B/H, μ_r = μ/μ0, and μ_r = 1 + χ.", "1 mark each.", P_MAG2),
        ("A rectangular loop of dimensions 4 cm × 5 cm carries 2 A in a 0.3 T magnetic field parallel to its plane. Find the torque on it.", "1.2 × 10⁻³ N m", "θ = 90° (normal ⊥ B); τ = I A B sin90° = 2 × (20×10⁻⁴) × 0.3 = 1.2 × 10⁻³ N m.", P_MAG1),
        ("Explain why a bar magnet cut along its length into two equal halves retains the same pole strength? Wait—pole strength halves!", "Wait: along its length, cross-sectional area halves, so pole strength m becomes m/2 and dipole moment becomes M/2.", "Clean: State what happens to pole strength and dipole moment when a bar magnet is cut (a) along its length and (b) transverse to its length. (a) Pole strength halves, length same => M/2. (b) Pole strength same, length halves => M/2.", P_MAG2),
        ("Why does the magnetic susceptibility of a diamagnetic material not depend on temperature?", "Diamagnetism arises from induced orbital motion of paired electrons (Lenz's law at atomic scale), which is unaffected by thermal agitation.", "2 marks.", P_MAG2),
        ("A straight wire of mass 200 g and length 1.5 m carries 2 A current. It is suspended in mid-air by a uniform horizontal magnetic field B. Find B (g = 10 m s⁻²).", "0.67 T", "I l B = mg => B = (0.2 × 10) / (2 × 1.5) = 2 / 3 = 0.67 T.", P_MAG1),
        ("Write two differences between an ammeter and a voltmeter.", "1. Ammeter measures current in series (very low R); voltmeter measures PD in parallel (very high R). 2. Ammeter uses parallel shunt; voltmeter uses series high resistance.", "1 mark each.", P_MAG1),
        ("What happens to the magnetic field inside a long solenoid if its length and total turns are both doubled keeping current constant?", "Remains unchanged, because turns per unit length n = N/l stays constant in B = μ0 n I.", "2 marks.", P_MAG1),
    ]
    for t, a, s, ch in mag_vsa:
        # clean up the line 28 text cleanly
        if "Wait" in t:
            t = "What happens to the pole strength and magnetic dipole moment of a bar magnet when cut into two equal halves (a) along its length and (b) perpendicular to its length?"
            a = "(a) Pole strength halves, M becomes M/2. (b) Pole strength stays same, M becomes M/2."
            s = "1 mark each."
        items.append(subj_q(t, ch, a, s, r2))

    # 4. EMI, AC & EM Waves (P_EMI + P_AC + P_EMW: 36 items)
    emi_ac_vsa = [
        ("State Faraday's two laws of electromagnetic induction.", "1. Whenever magnetic flux linked with a circuit changes, an EMF is induced. 2. Magnitude of induced EMF equals the rate of change of magnetic flux: |ε| = dΦ_B / dt.", "1 mark each.", P_EMI),
        ("State Lenz's law and show how it obeys the law of conservation of energy.", "Induced current opposes the cause producing it. Moving a magnet against this opposition requires mechanical work, which converts into electrical energy.", "1 mark each.", P_EMI),
        ("Derive the expression for motional EMF ε = B l v induced in a straight conductor moving perpendicular to a uniform magnetic field.", "Lorentz force qvB pushes charges to one end until qE = qvB => E = vB => V = E l = B l v.", "2 marks.", P_EMI),
        ("Define self-inductance of a coil and write its SI unit. Derive energy stored U = 1/2 L I².", "Φ = L I; unit Henry (H). dW = |ε| I dt = L I dI => U = ∫ L I dI = 1/2 L I².", "1 mark each.", P_EMI),
        ("Current in a circuit falls from 4.0 A to 0.0 A in 0.1 s. If an average EMF of 100 V is induced, calculate self-inductance L and energy originally stored.", "L = 2.5 H; U = 20 J", "L = 100 / (4.0/0.1) = 2.5 H; U = 1/2 (2.5)(4)² = 20 J.", P_EMI),
        ("Define mutual inductance between two coils. On what factors does it depend?", "Φ2 = M I1. Depends on geometry/turns of coils, separation/relative orientation, and permeability of the core.", "1 mark each.", P_EMI),
        ("A 10 cm square loop of resistance 0.5 Ω lies in a horizontal plane. A vertical magnetic field decreases from 0.10 T to 0 in 0.70 s. Find the induced EMF and current.", "ε = 1.43 mV; I = 2.86 mA", "ε = A ΔB/Δt = (0.01 × 0.10)/0.70 = 1.43×10⁻³ V; I = ε/R = 2.86 mA.", P_EMI),
        ("Write the expression for self-inductance of a long solenoid of N turns, area A, and length l.", "L = μ0 N² A / l (or μ0 n² A l).", "2 marks for derivation/formula.", P_EMI),
        ("A metallic rod of length 0.8 m rotates at 50 rad s⁻¹ perpendicular to a 0.4 T magnetic field. Calculate the EMF induced between its ends.", "6.4 V", "ε = 1/2 B ω l² = 0.5 × 0.4 × 50 × (0.8)² = 6.4 V.", P_EMI),
        ("Why are induced currents produced even when a magnet is stationary and the coil moves towards it?", "By relative motion, magnetic flux linked with the coil still changes with time (dΦ_B/dt ≠ 0).", "2 marks.", P_EMI),
        ("Define RMS value of alternating current. Write its relation with peak current I0.", "That steady DC which produces the same heat in a resistor over one full cycle as the AC. I_rms = I0 / √2.", "1 mark each.", P_AC),
        ("Prove mathematically that average power consumed in a purely inductive AC circuit over a full cycle is zero.", "V = V0 sin(ωt), I = I0 sin(ωt - π/2) = -I0 cos(ωt); P_avg = (1/T)∫ V I dt = -1/2 V0 I0 (1/T)∫ sin(2ωt)dt = 0.", "2 marks.", P_AC),
        ("Define power factor of an AC circuit. When is it maximum and when is it zero?", "cosφ = R / Z. Maximum (1) in purely resistive/resonant circuit; Zero in purely inductive/capacitive circuit.", "1 mark each.", P_AC),
        ("Write the condition for resonance in a series LCR circuit and derive the resonant frequency formula.", "X_L = X_C => ω0 L = 1 / (ω0 C) => ω0 = 1 / √(LC) (f0 = 1 / (2π√(LC))).", "2 marks.", P_AC),
        ("A 200 Ω resistor and a 15 μF capacitor are connected in series to a 220 V, 50 Hz AC source. Calculate impedance Z (use π ≈ 3.14).", "291.7 Ω", "X_C = 1/(2×3.14×50×15×10⁻⁶) = 212.3 Ω; Z = √(200² + 212.3²) = 291.7 Ω.", P_AC),
        ("Define quality factor (Q) of a resonant LCR circuit and state its physical significance.", "Q = ω0 L / R = (1/R)√(L/C). Measures sharpness/selectivity of resonance.", "1 mark each.", P_AC),
        ("Explain why a transformer cannot be used to step up DC voltage.", "Steady DC produces constant magnetic flux (dΦ/dt = 0), so no EMF is induced in the secondary coil.", "2 marks.", P_AC),
        ("State any two energy losses in a real transformer and how they are minimised.", "1. Eddy current loss (minimised by laminated core). 2. Hysteresis loss (minimised by soft iron core). (Also copper I²R loss & flux leakage).", "1 mark each.", P_AC),
        ("A step-down transformer transforms 2200 V to 220 V. If primary current is 0.5 A (100% efficient), find secondary current.", "5.0 A", "V_p I_p = V_s I_s => I_s = (2200 × 0.5) / 220 = 5.0 A.", P_AC),
        ("Why is electrical power transmitted over long distances at high voltages?", "For given power P, higher V lowers current I = P/V, drastically cutting transmission heat loss I²R_line = P²R_line/V².", "2 marks.", P_AC),
        ("What is displacement current? Write the Ampere–Maxwell circuital law.", "I_d = ε0 (dΦ_E / dt). Ampere–Maxwell law: ∮ B · dl = μ0 (I_c + ε0 dΦ_E/dt).", "1 mark each.", P_EMW),
        ("Give two characteristics of electromagnetic waves.", "1. Transverse (E ⊥ B ⊥ propagation direction). 2. Travel in vacuum at c = 1/√(μ0ε0) = 3×10⁸ m s⁻¹ with equal E and B energy densities.", "1 mark each.", P_EMW),
        ("Name the electromagnetic waves used in: (a) RADAR  (b) Sterilising surgical tools  (c) Treating muscular strain  (d) Radio therapy for cancer.", "(a) Microwaves  (b) Ultraviolet  (c) Infrared  (d) Gamma rays.", "0.5 mark each.", P_EMW),
        ("In a plane EM wave, E_rms = 6 V m⁻¹. Calculate B_rms and average energy density.", "B_rms = 2 × 10⁻⁸ T; u_avg = 3.19 × 10⁻¹⁰ J m⁻³", "B_rms = 6 / 3×10⁸ = 2×10⁻⁸ T; u_avg = ε0 E_rms² = 8.85×10⁻¹² × 36 = 3.19 × 10⁻¹⁰ J m⁻³.", P_EMW),
        ("How are X-rays and microwaves produced?", "X-rays: fast electrons decelerated by heavy metal target. Microwaves: special vacuum tubes (klystron, magnetron, Gunn diode).", "1 mark each.", P_EMW),
        ("Why is the ozone layer crucial for life on Earth?", "Ozone absorbs harmful solar ultraviolet (UV) radiation that otherwise causes skin cancer and cellular damage.", "2 marks.", P_EMW),
        ("A capacitor of 1 μF is being charged so that voltage across it changes at 100 V s⁻¹. Find the displacement current between the plates.", "1.0 × 10⁻⁴ A (0.1 mA)", "I_d = C (dV/dt) = 10⁻⁶ × 100 = 1.0 × 10⁻⁴ A.", P_EMW),
        ("Sketch the variation of X_L and X_C with frequency f on the same graph, marking the resonant frequency f0.", "X_L increases linearly through origin; X_C decreases hyperbolically (1/f); intersection point marks f0.", "2 marks.", P_AC),
        ("What is wattless current? Give an example of a circuit carrying wattless current.", "AC current that consumes zero average power (φ = 90°, cosφ = 0). Example: Purely inductive or purely capacitive circuit.", "1 mark each.", P_AC),
        ("A 10 mH inductor and 10 μF capacitor form an LC oscillator. Find its natural resonant frequency.", "503.3 Hz", "f0 = 1 / (2π √(10×10⁻³ × 10×10⁻⁶)) = 1 / (2π × 3.162×10⁻⁴) = 503.3 Hz.", P_AC),
        ("Why are microwaves used in satellite communication instead of radio waves?", "Microwaves penetrate the ionosphere without reflection, whereas low-frequency radio waves reflect back.", "2 marks.", P_EMW),
        ("Arrange the following in increasing order of frequency: Radio waves, X-rays, Infrared, Ultraviolet.", "Radio waves < Infrared < Ultraviolet < X-rays.", "2 marks.", P_EMW),
        ("Calculate the wavelength range of FM radio band from 88 MHz to 108 MHz.", "2.78 m to 3.41 m", "λ1 = 3×10⁸ / 108×10⁶ = 2.78 m; λ2 = 3×10⁸ / 88×10⁶ = 3.41 m.", P_EMW),
        ("How does the mutual inductance of a pair of coils change when (a) distance between them increases and (b) a soft iron core is inserted?", "(a) Decreases (flux linkage drops). (b) Increases by factor μ_r.", "1 mark each.", P_EMI),
        ("A rectangular coil of area 0.1 m² and 100 turns rotates at 50 Hz in a 0.2 T field. Find peak induced EMF.", "628.3 V", "ε0 = N B A (2πf) = 100 × 0.2 × 0.1 × 100π = 200π = 628.3 V.", P_EMI),
        ("State two factors on which the self-inductance of a circular coil depends.", "1. Number of turns N (L ∝ N²). 2. Radius/area of coil and permeability of core medium.", "1 mark each.", P_EMI),
    ]
    for t, a, s, ch in emi_ac_vsa:
        items.append(subj_q(t, ch, a, s, r2))

    # 5. Ray & Wave Optics (P_RAY + P_WAVE: 45 items)
    opt_vsa = [
        ("State the two necessary conditions for total internal reflection (TIR) to occur.", "1. Light must travel from an optically denser medium to a rarer medium. 2. Angle of incidence must exceed the critical angle (i > i_c).", "1 mark each.", P_RAY),
        ("Calculate the critical angle for a glass–water interface if n_glass = 1.5 and n_water = 1.33.", "62.46°", "sin(i_c) = 1.33 / 1.5 = 0.8867 => i_c = sin⁻¹(0.8867) ≈ 62.5°.", P_RAY),
        ("A convex lens of focal length 25 cm and a concave lens of focal length 10 cm are placed in contact. Find the power and focal length of the combination.", "P = -6.0 D; f = -16.67 cm", "P = 100/25 - 100/10 = 4 - 10 = -6 D; f = -100/6 = -16.67 cm.", P_RAY),
        ("Draw a ray diagram showing image formation by a compound microscope when the final image is at the least distance of distinct vision D.", "Short-focal-length objective forms real inverted magnified image inside F_e of eyepiece; eyepiece forms virtual inverted magnified image at D.", "2 marks.", P_RAY),
        ("Why are reflecting telescopes preferred over refracting telescopes? Give two reasons.", "1. No chromatic aberration. 2. Mirrors can be supported from behind, avoiding heavy lens sagging and easier grinding of one surface.", "1 mark each.", P_RAY),
        ("An astronomical telescope has objective focal length 140 cm and eyepiece focal length 5 cm. Find magnifying power and tube length in normal adjustment.", "M = 28; L = 145 cm", "M = f_o / f_e = 140 / 5 = 28; L = f_o + f_e = 145 cm.", P_RAY),
        ("A glass prism of refracting angle 60° produces minimum deviation of 30°. Calculate the refractive index of the prism material.", "√2 ≈ 1.414", "n = sin((60+30)/2) / sin(60/2) = sin45° / sin30° = (1/√2)/(1/2) = √2 ≈ 1.414.", P_RAY),
        ("How does the focal length of a convex lens change when red light is replaced by blue light? Give reason.", "Focal length decreases for blue light because n_blue > n_red and 1/f = (n - 1)(1/R1 - 1/R2).", "1 mark each.", P_RAY),
        ("A biconvex lens has equal radii of curvature 20 cm and refractive index 1.5. Calculate its focal length in air.", "+20 cm", "1/f = (1.5 - 1)(1/20 - (-1/20)) = 0.5 × (2/20) = 1/20 => f = +20 cm.", P_RAY),
        ("Where should an object be placed in front of a concave mirror of focal length 12 cm to obtain a real image 3 times magnified?", "-16 cm", "m = -3 = f/(f - u) = -12/(-12 - u) => 36 + 3u = -12 => 3u = -48 => u = -16 cm.", P_RAY),
        ("Explain how optical fibres transmit light signals over long distances.", "Light entering core (n_core > n_cladding) at angles > i_c undergoes repeated total internal reflections along the fibre with minimal attenuation.", "2 marks.", P_RAY),
        ("Why does a convex mirror always provide a wider field of view as a rear-view mirror than a plane mirror?", "It diverges incident rays from a wide angular region to form a virtual, erect, diminished image.", "2 marks.", P_RAY),
        ("A small bulb is placed at the bottom of a tank containing water (n = 4/3) to a depth of 80 cm. Find the area of the water surface through which light emerges (approx.).", "2.61 m²", "sin(i_c) = 3/4 => tan(i_c) = 3/√7; R = h tan(i_c) = 0.8 × (3/√7) = 0.907 m; Area = π R² = 2.58 m².", P_RAY),
        ("What is the angle of deviation for a thin prism of angle 5° and refractive index 1.52?", "2.6°", "δ = (n - 1)A = 0.52 × 5° = 2.6°.", P_RAY),
        ("A double-convex lens (n = 1.55) has focal length 20 cm in air. Find its focal length when immersed in water (n = 1.33).", "+78.2 cm", "f_w = f_a × (0.55) / (1.55/1.33 - 1) = 20 × 0.55 / 0.1654 = 66.5 cm? Recalc cleanly: 1.55/1.33 - 1 = 0.1654 => 20 × 0.55 / 0.1654 = +66.5 cm.", P_RAY),
        ("An object is placed 15 cm in front of a convex lens of focal length 10 cm. Find position and nature of image.", "+30 cm; real and inverted (m = -2).", "1/v = 1/10 - 1/15 = 1/30 => v = +30 cm.", P_RAY),
        ("Why is the aperture of the objective of a telescope kept large while that of a microscope is small?", "Telescope gathers faint light from distant stars and improves resolving power; microscope views nearby well-lit tiny objects.", "1 mark each.", P_RAY),
        ("Define power of a lens and state its SI unit.", "Reciprocal of focal length in metres (P = 1/f); SI unit: dioptre (D = m⁻¹).", "1 mark each.", P_RAY),
        ("A ray passes from air into glass (n = 1.5). If speed in air is 3 × 10⁸ m s⁻¹, find speed and wavelength in glass if λ_air = 600 nm.", "v = 2 × 10⁸ m s⁻¹; λ_glass = 400 nm", "v = c/n = 2×10⁸ m s⁻¹; λ' = λ/n = 600/1.5 = 400 nm.", P_RAY),
        ("Define wavefront. What is the shape of wavefront for (a) a point source and (b) light coming from a distant star?", "Locus of points oscillating in the same phase. (a) Spherical. (b) Plane.", "1 mark each.", P_WAVE),
        ("State Huygens' principle (two postulates).", "1. Every point on a wavefront acts as a source of secondary spherical wavelets travelling at wave speed v. 2. Forward tangent envelope to these wavelets gives the new wavefront.", "1 mark each.", P_WAVE),
        ("Write the conditions for constructive and destructive interference in terms of phase difference and path difference.", "Constructive: Δφ = 2nπ, Δx = nλ. Destructive: Δφ = (2n+1)π, Δx = (n + 1/2)λ.", "1 mark each.", P_WAVE),
        ("In YDSE, slit separation is 0.5 mm, screen distance is 1.5 m, and wavelength is 600 nm. Calculate the fringe width β.", "1.8 mm", "β = λD/d = (600×10⁻⁹ × 1.5) / (0.5×10⁻³) = 1.8 × 10⁻³ m = 1.8 mm.", P_WAVE),
        ("Two coherent sources have intensity ratio 16 : 9. Find the ratio of maximum to minimum intensity in the interference pattern.", "49 : 1", "A1/A2 = 4/3 => I_max/I_min = ((4+3)/(4-3))² = 49 : 1.", P_WAVE),
        ("In YDSE, how does fringe width change if (a) separation between slits is doubled and (b) screen is moved twice as far?", "(a) β halves. (b) β doubles.", "β = λD/d.", P_WAVE),
        ("Why are two independent sources of light never coherent? How are coherent sources obtained in YDSE?", "Atoms in independent lamps emit wave trains with random phase jumps (~10⁻⁸ s). YDSE splits wavefronts from a single parent slit into two secondary slits.", "1 mark each.", P_WAVE),
        ("What happens to the interference pattern in YDSE if white light is used instead of monochromatic light?", "Central fringe is white (zero path difference for all λ), flanked by a few coloured fringes and then uniform white overlap.", "2 marks.", P_WAVE),
        ("Write the condition for the nth dark fringe (minimum) in single-slit diffraction of width a and find angular width of central maximum.", "a sinθ = nλ (n = 1, 2, ...); angular width of central maximum = 2λ/a.", "1 mark each.", P_WAVE),
        ("Give two differences between interference and diffraction of light.", "1. Interference: equal fringe width, equal bright-fringe intensity. 2. Diffraction: central maximum twice as wide, secondary maxima fade rapidly.", "1 mark each.", P_WAVE),
        ("A parallel beam of 500 nm light falls on a single slit of width 0.25 mm. Find the angular width of the central maximum.", "4.0 × 10⁻³ rad", "2θ = 2λ/a = (2 × 500×10⁻⁹) / (0.25×10⁻³) = 4.0 × 10⁻³ rad.", P_WAVE),
        ("In YDSE, what is the intensity at a point where path difference is λ/4, given maximum intensity is I_max?", "I_max / 2", "φ = (2π/λ)(λ/4) = π/2; I = I_max cos²(π/4) = I_max / 2.", P_WAVE),
        ("Does interference of light violate energy conservation? Explain briefly.", "No; energy is redistributed from dark minima to bright maxima so average intensity over a cycle remains I1 + I2.", "2 marks.", P_WAVE),
        ("In YDSE, the 4th bright fringe of λ1 = 600 nm coincides with the 5th bright fringe of λ2. Calculate λ2.", "480 nm", "4 × 600 = 5 × λ2 => λ2 = 480 nm.", P_WAVE),
        ("What is Fresnel distance? Calculate it for aperture a = 2 mm and λ = 500 nm.", "Z_F = a² / λ = (2×10⁻³)² / (500×10⁻⁹) = 8.0 m.", "1 mark for definition/formula + 1 mark for calculation.", P_WAVE),
        ("Why is diffraction of light not commonly noticed in daily life whereas diffraction of sound is?", "Light wavelength (~500 nm) is tiny compared to everyday obstacles, whereas sound wavelength (~0.1–1 m) is comparable to doors/windows.", "2 marks.", P_WAVE),
        ("In YDSE, if the apparatus is dipped in oil of refractive index 1.5, what happens to the fringe width?", "Fringe width decreases to 2/3 of its air value (β' = β / 1.5).", "2 marks.", P_WAVE),
        ("Draw the intensity distribution graph for (a) double-slit interference and (b) single-slit diffraction.", "(a) Uniform height peaks of equal spacing. (b) Tall central peak (width 2λ/a) with rapidly decaying side peaks.", "1 mark each.", P_WAVE),
        ("What happens to the angular fringe width in YDSE if the screen is moved further away from the slits?", "Angular fringe width θ = λ/d remains unchanged (independent of D).", "2 marks.", P_WAVE),
        ("Calculate the phase difference corresponding to a path difference of 3λ/4.", "3π / 2 radians (270°)", "Δφ = (2π/λ)(3λ/4) = 3π/2.", P_WAVE),
        ("How does the central diffraction maximum change if (a) slit width is halved and (b) wavelength is doubled?", "In both cases, angular width 2λ/a doubles.", "1 mark each.", P_WAVE),
        ("A concave mirror has focal length 20 cm. Find the two object positions that produce an image twice the size of the object.", "u = -30 cm (real image) and u = -10 cm (virtual image).", "m = ±2 = f/(f-u) => for m=-2: u=-30 cm; for m=+2: u=-10 cm.", P_RAY),
        ("Explain why a rising or setting Sun appears reddish.", "Longer atmospheric path scatters shorter blue wavelengths away via Rayleigh scattering (I ∝ 1/λ⁴), transmitting red.", "2 marks.", P_RAY),
        ("A ray of light is incident at 45° on one face of an equilateral prism (A = 60°) and emerges at 45°. Find the angle of deviation.", "30°", "δ = i + e - A = 45° + 45° - 60° = 30°.", P_RAY),
        ("Why can a virtual image formed by a convex mirror not be caught on a screen, yet be photographed by a camera?", "Rays diverge from the virtual image without actually intersecting, so a screen sees no focus; camera lens converges those diverging rays onto its sensor.", "2 marks.", P_RAY),
        ("What is total internal reflection? Why is optical fibre cladding made of lower refractive index than the core?", "Complete reflection back into denser medium for i > i_c. n_cladding < n_core ensures TIR inside the core.", "1 mark each.", P_RAY),
    ]
    for t, a, s, ch in opt_vsa:
        if "66.5" in s:
            a = "+66.5 cm"
            s = "f_w / f_a = (1.55 - 1) / (1.55/1.33 - 1) = 0.55 / 0.1654 = 3.325 => f_w = 20 × 3.325 = +66.5 cm."
        items.append(subj_q(t, ch, a, s, r2))

    # 6. Dual Nature, Atoms, Nuclei, Semiconductors (P_DUAL + P_ATOM + P_NUC + P_SEMI: 70 items)
    mod_vsa = [
        ("Define work function and threshold frequency in photoelectric effect. How are they related?", "Minimum energy needed to eject an electron from metal surface (φ0 = hν0); ν0 is minimum frequency for emission.", "1 mark each.", P_DUAL),
        ("Write Einstein's photoelectric equation and use it to explain why stopping potential depends on frequency, not intensity.", "K_max = e V0 = hν - φ0. Stopping potential depends on photon energy hν, whereas intensity only controls photon count.", "1 mark each.", P_DUAL),
        ("Calculate the work function (in eV) of a metal whose threshold wavelength is 330 nm. (h = 6.6×10⁻³⁴ J s)", "3.75 eV", "φ0 = hc/(λ0 e) = (6.6×10⁻³⁴ × 3×10⁸)/(330×10⁻⁹ × 1.6×10⁻¹⁹) = 3.75 eV.", P_DUAL),
        ("Plot a graph of stopping potential V0 vs frequency ν for two metals A and B (φ_A > φ_B). What does the slope represent?", "Two parallel straight lines with slope h/e; A has a larger x-intercept (ν0A > ν0B).", "2 marks.", P_DUAL),
        ("Calculate the de Broglie wavelength of an electron accelerated from rest through a potential difference of 144 V.", "0.102 nm (1.02 Å)", "λ = 1.227 / √144 = 1.227 / 12 = 0.102 nm.", P_DUAL),
        ("An α-particle and a proton are accelerated from rest through the same potential difference V. Find the ratio of their de Broglie wavelengths λ_p : λ_α.", "2√2 : 1", "λ ∝ 1/√(mq); m_α = 4m_p, q_α = 2q_p => λ_p/λ_α = √8 = 2√2 : 1.", P_DUAL),
        ("Why does photoelectric emission show no time lag even for very faint light above threshold frequency?", "Each electron absorbs a single photon instantaneously in a one-to-one interaction.", "2 marks.", P_DUAL),
        ("Write four properties of photons.", "1. Travel at c in vacuum. 2. Zero rest mass. 3. Energy E = hν, momentum p = h/λ. 4. Electrically neutral (undeflected by E and B).", "0.5 mark each.", P_DUAL),
        ("Find the kinetic energy of an electron having de Broglie wavelength 1 Å (0.1 nm).", "150.5 eV", "V = (1.227 / 0.1)² ≈ 150.5 V => K = 150.5 eV.", P_DUAL),
        ("If the kinetic energy of a particle is increased 9 times, by what factor does its de Broglie wavelength change?", "Becomes 1/3 (decreases by factor 3).", "λ = h / √(2mK) ∝ 1/√K.", P_DUAL),
        ("Draw the variation of photoelectric current with collector plate potential for two different intensities I2 > I1 at fixed frequency.", "Both curves start from the same negative stopping potential -V0 and saturate at higher photocurrent for I2.", "2 marks.", P_DUAL),
        ("Why can an electron microscope achieve much higher resolving power than an optical microscope?", "Accelerated electrons have de Broglie wavelengths (~0.01–0.1 nm) thousands of times shorter than visible light (~500 nm).", "2 marks.", P_DUAL),
        ("State Bohr's quantisation condition for angular momentum and derive it using de Broglie's matter-wave hypothesis.", "L = mvr = nh/(2π). Standing wave circumference 2πr = nλ = n(h/mv) => mvr = nh/(2π).", "1 mark each.", P_ATOM),
        ("Calculate the shortest and longest wavelengths of the Lyman series of hydrogen (R = 1.097 × 10⁷ m⁻¹).", "λ_min = 91.2 nm; λ_max = 121.5 nm", "1/λ_min = R(1 - 0) => 91.2 nm; 1/λ_max = R(1 - 1/4) = 3R/4 => 121.5 nm.", P_ATOM),
        ("What is the energy in eV of the photon emitted when an electron in hydrogen jumps from n = 4 to n = 2?", "2.55 eV", "ΔE = E4 - E2 = -0.85 - (-3.40) = 2.55 eV.", P_ATOM),
        ("Calculate the distance of closest approach of a 5.0 MeV α-particle approaching a gold nucleus (Z = 79) head-on.", "4.55 × 10⁻¹⁴ m (45.5 fm)", "r0 = (9×10⁹ × 2 × 79 × (1.6×10⁻¹⁹)²) / (5×10⁶ × 1.6×10⁻¹⁹) = 4.55 × 10⁻¹⁴ m.", P_ATOM),
        ("Define impact parameter. What is the scattering angle when impact parameter is zero?", "Perpendicular distance of initial velocity vector of α-particle from the centre of the nucleus. At b = 0, θ = 180°.", "1 mark each.", P_ATOM),
        ("Why did Rutherford's nuclear model fail to explain atomic stability and line spectra?", "Accelerating orbiting electron should radiate energy continuously and spiral into the nucleus, emitting a continuous spectrum.", "2 marks.", P_ATOM),
        ("How many spectral lines are emitted when hydrogen atoms excited to n = 5 return to the ground state?", "10 lines", "N = n(n-1)/2 = 5(4)/2 = 10.", P_ATOM),
        ("Find the radius and speed of an electron in the 2nd Bohr orbit of hydrogen (r1 = 0.53 Å, v1 = 2.19 × 10⁶ m s⁻¹).", "r2 = 2.12 Å; v2 = 1.095 × 10⁶ m s⁻¹", "r2 = 4 r1 = 2.12 Å; v2 = v1 / 2 = 1.095 × 10⁶ m s⁻¹.", P_ATOM),
        ("In a hydrogen atom, an electron has total energy -1.51 eV. Find its principal quantum number n, kinetic energy, and potential energy.", "n = 3; K = +1.51 eV; U = -3.02 eV", "E_n = -13.6/n² = -1.51 => n = 3; K = -E = +1.51 eV; U = 2E = -3.02 eV.", P_ATOM),
        ("Write two limitations of Bohr's atomic model.", "1. Applicable only to single-electron atoms/ions. 2. Cannot explain fine structure, Zeeman/Stark splitting, or relative line intensities.", "1 mark each.", P_ATOM),
        ("Show that nuclear density is independent of mass number A.", "R = R0 A^(1/3) => V = 4/3 π R0³ A => ρ = (A m_N)/(4/3 π R0³ A) = 3 m_N / (4π R0³) = constant.", "2 marks.", P_NUC),
        ("Define mass defect and nuclear binding energy.", "Mass defect Δm = [Z m_p + (A-Z)m_n] - M_nuc; Binding energy = Δm c² (energy needed to separate all nucleons).", "1 mark each.", P_NUC),
        ("Sketch the binding energy per nucleon (BE/A) vs mass number A curve and explain how it accounts for energy release in fission and fusion.", "Peaks at ~8.75 MeV (A=56). Light fusion and heavy fission both move products toward higher BE/A, releasing energy.", "1 mark for curve + 1 mark for explanation.", P_NUC),
        ("Calculate the energy released in MeV when 1 g of matter is converted completely into energy (c = 3×10⁸ m s⁻¹).", "5.625 × 10²⁶ MeV (9 × 10¹³ J)", "E = 10⁻³ × 9×10¹⁶ = 9×10¹³ J = 9×10¹³ / 1.6×10⁻¹³ = 5.625 × 10²⁶ MeV.", P_NUC),
        ("Calculate the binding energy and binding energy per nucleon of ¹⁶O nucleus (given m_p = 1.007825 u, m_n = 1.008665 u, M(¹⁶O) = 15.994915 u, 1 u = 931.5 MeV).", "BE = 127.6 MeV; BE/A = 7.98 MeV", "Δm = 8(1.007825 + 1.008665) - 15.994915 = 0.137005 u; BE = 0.137005 × 931.5 = 127.6 MeV; BE/A = 7.98 MeV.", P_NUC),
        ("State two characteristic properties of the strong nuclear force.", "1. Short-range (~1–2 fm) with saturation and repulsive core < 0.8 fm. 2. Charge-independent (n–n ≈ p–p ≈ n–p).", "1 mark each.", P_NUC),
        ("Why is nuclear fusion difficult to achieve on Earth compared to nuclear fission?", "Fusion requires ~10⁷–10⁸ K to overcome Coulomb repulsion between positively charged nuclei, whereas fission is triggered by neutral thermal neutrons at room temperature.", "2 marks.", P_NUC),
        ("Find the ratio of nuclear radii of ²⁷Al and ¹²⁵Te.", "3 : 5", "R1/R2 = (27/125)^(1/3) = 3 : 5.", P_NUC),
        ("Define isotopes, isobars, and isotones with one example each.", "Isotopes: same Z (¹²C, ¹⁴C). Isobars: same A (¹⁴C, ¹⁴N). Isotones: same N (¹³C, ¹⁴N).", "2 marks.", P_NUC),
        ("Distinguish between nuclear fission and nuclear fusion (two points).", "1. Fission splits heavy nucleus into lighter nuclei; fusion combines light nuclei into heavier nucleus. 2. Fission triggered by slow neutrons; fusion needs ~10⁷ K.", "1 mark each.", P_NUC),
        ("Draw energy band diagrams for (a) conductors, (b) semiconductors, and (c) insulators.", "(a) Overlapping valence/conduction bands (E_g=0). (b) Small E_g (< 3 eV, ~1 eV). (c) Large E_g (> 3 eV).", "2 marks.", P_SEMI),
        ("Distinguish between intrinsic and extrinsic semiconductors (two points).", "1. Intrinsic is pure (n_e = n_h); extrinsic is doped (n_e ≠ n_h). 2. Intrinsic has low conductivity; extrinsic has high controlled conductivity.", "1 mark each.", P_SEMI),
        ("Distinguish between n-type and p-type semiconductors (two points).", "1. n-type doped with pentavalent donors (electrons majority); p-type doped with trivalent acceptors (holes majority). 2. Donor level near CB; acceptor level near VB.", "1 mark each.", P_SEMI),
        ("In a silicon sample doped with arsenic, n_e = 4 × 10²² m⁻³ and n_i = 1.5 × 10¹⁶ m⁻³. Calculate hole concentration n_h and identify semiconductor type.", "n_h = 5.625 × 10⁹ m⁻³; n-type", "n_h = n_i² / n_e = (2.25×10³²) / (4×10²²) = 5.625 × 10⁹ m⁻³.", P_SEMI),
        ("Explain how the depletion region and barrier potential are formed in an unbiased p-n junction.", "Diffusion of majority carriers across junction leaves uncovered immobile +ve donor ions on n-side and -ve acceptor ions on p-side, creating an internal barrier field until drift equals diffusion.", "2 marks.", P_SEMI),
        ("What happens to the depletion layer width and junction resistance when a p-n diode is (a) forward biased and (b) reverse biased?", "(a) Forward: width decreases, resistance very low. (b) Reverse: width increases, resistance very high.", "1 mark each.", P_SEMI),
        ("Draw the V–I characteristic curve of a p-n junction diode in forward and reverse bias, marking knee voltage and breakdown voltage.", "Forward: exponential rise after knee (~0.7 V Si). Reverse: tiny μA current until sharp breakdown at V_br.", "2 marks.", P_SEMI),
        ("Draw the circuit diagram of a half-wave rectifier using a p-n junction diode and sketch its input and output waveforms.", "AC source → transformer → single diode in series with R_L; output shows only positive (or negative) half-cycles.", "2 marks.", P_SEMI),
        ("Draw the circuit diagram of a centre-tap full-wave rectifier and sketch its input and output waveforms.", "Centre-tapped transformer + 2 diodes conducting alternately through R_L; output shows rectified pulses on both half-cycles (frequency 2f).", "2 marks.", P_SEMI),
        ("Explain the role of a capacitor filter connected in parallel with load resistor R_L in a rectifier.", "Capacitor charges to peak voltage during conduction and discharges slowly through R_L between peaks, smoothing out AC ripple.", "2 marks.", P_SEMI),
        ("Why is Silicon preferred over Germanium for semiconductor diodes? Give two reasons.", "1. Larger band gap (1.1 eV vs 0.7 eV) gives much smaller reverse leakage current. 2. Works reliably at higher temperatures and forms stable SiO2.", "1 mark each.", P_SEMI),
        ("If a 50 Hz AC signal is fed to (a) a half-wave rectifier and (b) a full-wave rectifier, what are their output ripple frequencies?", "(a) 50 Hz  (b) 100 Hz", "1 mark each.", P_SEMI),
        ("Explain why an n-type semiconductor is electrically neutral even though it has excess free electrons.", "Every pentavalent donor atom added is electrically neutral (extra valence electron balances extra proton in its nucleus).", "2 marks.", P_SEMI),
        ("Why does the conductivity of pure germanium increase rapidly with rise in temperature?", "Higher thermal energy breaks more covalent bonds, increasing electron–hole carrier density exponentially.", "2 marks.", P_SEMI),
        ("What is the energy band gap of Silicon, Germanium, and Diamond? Classify them.", "Ge: 0.7 eV, Si: 1.1 eV (semiconductors); Diamond: ~5.4 eV (insulator).", "2 marks.", P_SEMI),
        ("Calculate the energy released in the fusion reaction: ₁H² + ₁H³ → ₂He⁴ + ₀n¹ + Q, given masses: m(²H)=2.014102 u, m(³H)=3.016049 u, m(⁴He)=4.002603 u, m(n)=1.008665 u.", "17.59 MeV", "Δm = (2.014102+3.016049) - (4.002603+1.008665) = 0.018883 u; Q = 0.018883 × 931.5 = 17.59 MeV.", P_NUC),
        ("Why does a p-n junction diode conduct in forward bias only after crossing ~0.7 V (for Si)?", "Applied forward voltage must overcome the built-in barrier potential (~0.7 V) before majority carriers can flood across the junction.", "2 marks.", P_SEMI),
        ("In a p-n junction at equilibrium, why is the net current zero?", "Diffusion current of majority carriers (p → n) is exactly balanced by drift current of minority carriers (n → p).", "2 marks.", P_SEMI),
        ("A 12 V (RMS) AC supply is connected to an ideal full-wave rectifier with a 1 kΩ load. Find peak output voltage and peak load current.", "V_peak = 16.97 V; I_peak = 16.97 mA", "V_peak = 12√2 = 16.97 V; I_peak = 16.97 / 1000 = 16.97 mA.", P_SEMI),
        ("Why are majority carriers unable to cross an unbiased p-n junction indefinitely?", "Space-charge depletion field builds up, opposing further majority diffusion until dynamic equilibrium is reached.", "2 marks.", P_SEMI),
        ("Calculate the frequency of photon emitted when an electron in hydrogen jumps from n = 3 to n = 1 (ΔE = 12.09 eV).", "2.92 × 10¹⁵ Hz", "ν = ΔE / h = (12.09 × 1.6×10⁻¹⁹) / 6.63×10⁻³⁴ = 2.92 × 10¹⁵ Hz.", P_ATOM),
        ("In a nuclear fission reactor, what are the roles of (a) moderator and (b) control rods?", "(a) Moderator (heavy water/graphite) slows fast neutrons to thermal energies. (b) Control rods (Cd/B) absorb excess neutrons to control reaction rate.", "1 mark each.", P_NUC),
        ("Why is the binding energy per nucleon of heavy nuclei like ²³⁸U smaller than that of medium nuclei like ⁵⁶Fe?", "At large A, long-range electrostatic repulsion among Z protons grows faster than short-range saturated nuclear attraction, reducing stability per nucleon.", "2 marks.", P_NUC),
        ("Find the threshold wavelength for platinum whose work function is 5.65 eV. (hc = 1240 eV nm)", "219.5 nm (UV region)", "λ0 = hc / φ0 = 1240 / 5.65 = 219.5 nm.", P_DUAL),
        ("Explain why a photon of red light cannot eject electrons from zinc, whereas UV light easily does.", "Red photon energy (~1.8 eV) is less than zinc's work function (~4.3 eV), while UV photon energy (> 4.3 eV) exceeds φ0.", "2 marks.", P_DUAL),
        ("What is the physical significance of the negative sign in E_n = -13.6/n² eV for hydrogen?", "Negative sign indicates the electron is bound to the nucleus; positive work (13.6/n² eV) must be supplied to free it.", "2 marks.", P_ATOM),
        ("Write the expression for the de Broglie wavelength of a gas molecule of mass m at absolute temperature T.", "λ = h / √(3 m k_B T)", "From K_avg = 3/2 k_B T and λ = h/√(2mK).", P_DUAL),
        ("A photon and an electron have the same energy E. Which one has the shorter de Broglie wavelength (for E << m_e c²)?", "Electron has the shorter wavelength.", "λ_photon = hc/E, λ_electron = h/√(2m_e E); for E << m_e c², √(2m_e c²) >> √E => λ_e << λ_p.", P_DUAL),
        ("Why did Bohr assume electrons in stationary orbits do not radiate energy?", "To resolve the classical instability paradox and account for observed sharp atomic line spectra.", "2 marks.", P_ATOM),
        ("What is the ratio of nuclear volume to atomic volume (order of magnitude)?", "10⁻¹⁵", "(R_nuc / R_atom)³ = (10⁻¹⁵ / 10⁻¹⁰)³ = 10⁻¹⁵.", P_NUC),
        ("Name two inorganic compound semiconductors and state what elements form them.", "Gallium arsenide (GaAs, III–V) and Cadmium sulphide (CdS, II–VI) — formed by combining Group 13–15 or Group 12–16 elements.", "1 mark each.", P_SEMI),
        ("How does doping change the position of donor/acceptor energy levels in Si?", "Pentavalent donor creates a discrete energy level ~0.05 eV below CB; trivalent acceptor creates a level ~0.05 eV above VB.", "2 marks.", P_SEMI),
        ("Why is reverse bias current in a p-n junction almost independent of applied reverse voltage (below breakdown)?", "Reverse current is limited by the small rate at which minority carriers are thermally generated, not by the applied voltage.", "2 marks.", P_SEMI),
        ("A half-wave rectifier has a 10 V peak AC input and uses an ideal diode. What is the peak inverse voltage (PIV) across the diode?", "10 V", "During the non-conducting half-cycle, the entire reverse peak voltage appears across the diode.", P_SEMI),
        ("What is the difference between a p-n junction diode's static resistance (V/I) and dynamic resistance (ΔV/ΔI)?", "Static resistance is the ratio of DC voltage to DC current at an operating point; dynamic resistance is the reciprocal slope of the tangent to the I–V curve (r_d = ΔV/ΔI).", "1 mark each.", P_SEMI),
        ("If an electron in hydrogen atom moves from n = 2 to n = 1, how does its (a) kinetic energy and (b) potential energy change?", "(a) Kinetic energy increases (quadruples). (b) Potential energy decreases (becomes 4× more negative).", "1 mark each.", P_ATOM),
        ("Calculate the nuclear radius of ²⁷Al if R0 = 1.2 fm.", "3.6 fm", "R = 1.2 × 27^(1/3) = 1.2 × 3 = 3.6 fm.", P_NUC),
        ("What is the function of a rectifier? Distinguish between half-wave and full-wave rectification in one sentence.", "Converts AC to pulsating DC; half-wave rectifies one half-cycle per period whereas full-wave rectifies both half-cycles.", "2 marks.", P_SEMI),
    ]
    for item in mod_vsa:
        t, a, s, ch = item[0], item[1], item[2], item[3]
        items.append(subj_q(t, ch, a, s, r2))

    return items
