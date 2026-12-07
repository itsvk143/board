"""
Section C Short Answer (SA — 3 Marks each) Part 3 (40 Extra Items across all 14 Physics chapters)
Ensures total SA pool >= 295 for 40 strictly disjoint 7-SA papers (280 slots).
"""

from .phys_helpers import (
    P_EL1, P_EL2, P_CUR, P_MAG1, P_MAG2, P_EMI, P_AC, P_EMW,
    P_RAY, P_WAVE, P_DUAL, P_ATOM, P_NUC, P_SEMI,
    subj_q,
)


def get_sas_part3():
    items = []
    r3 = "1 mark for formula/principle, 1 mark for derivation/working, 1 mark for final result with units."
    raw = [
        ("State Gauss's law and use it to derive the electric field due to an infinite plane sheet of uniform surface charge density σ.", "E = σ / (2ε0), independent of distance.", "Gaussian pillbox piercing the sheet gives 2EA = σA/ε0.", P_EL1),
        ("Two point charges +2 μC and -2 μC are placed 10 cm apart. Calculate the electric potential at (a) an axial point 20 cm from the midpoint and (b) an equatorial point 20 cm from the midpoint.", "(a) 4.5 × 10⁴ V  (b) 0 V", "p = 2×10⁻⁷ C m; V_ax = kp/r² = (9×10⁹×2×10⁻⁷)/0.04 = 4.5×10⁴ V; V_eq = 0.", P_EL2),
        ("A 10 μF capacitor charged to 200 V is connected in parallel with an uncharged 10 μF capacitor. Find the common potential and percentage of energy lost.", "V = 100 V; 50% energy lost", "U_i = 0.2 J, U_f = 0.1 J => 50% lost as heat/radiation.", P_EL2),
        ("Derive the formula for equivalent capacitance of three capacitors C1, C2, C3 connected in (a) series and (b) parallel.", "(a) 1/C_s = 1/C1 + 1/C2 + 1/C3  (b) C_p = C1 + C2 + C3", "1.5 marks each.", P_EL2),
        ("A copper wire has resistance 4 Ω at 20 °C and 5 Ω at 120 °C. Find its temperature coefficient of resistance α and resistance at 220 °C.", "α = 2.5 × 10⁻³ °C⁻¹; R(220°C) = 6.0 Ω", "α = (5-4)/(4×100) = 0.0025 °C⁻¹; R = 4(1 + 0.0025×200) = 6.0 Ω.", P_CUR),
        ("Three resistors 10 Ω, 20 Ω, and 30 Ω are connected in parallel across a 12 V battery of negligible internal resistance. Find current in each resistor and total current.", "I1 = 1.2 A, I2 = 0.6 A, I3 = 0.4 A; I_total = 2.2 A", "I_i = 12 / R_i.", P_CUR),
        ("Explain why Kirchhoff's junction and loop rules are fundamental to circuit analysis, and write loop equations for a two-loop bridge circuit.", "Charge conservation (ΣI = 0) and energy conservation (ΣΔV = 0).", "3 marks.", P_CUR),
        ("Calculate the magnetic field at the centre of a square loop of side 10 cm carrying 5 A current.", "2.83 × 10⁻⁵ T (4√2 × 10⁻⁵ T? Recalc: 4 × (μ0 I / 4π a)(sin45°+sin45°) = 4 × (10⁻⁷×5/0.05)×√2 = 5.66 × 10⁻⁵ T)", "4 sides at a = 0.05 m: B = 4 × (10⁻⁷×5/0.05) × (2/√2) = 4 × 10⁻⁵ × √2 = 5.66 × 10⁻⁵ T.", P_MAG1),
        ("A long straight wire carries 35 A current. Find the magnetic field B at a point 20 cm from the wire, and force on a 2 m parallel wire 20 cm away carrying 10 A.", "B = 3.5 × 10⁻⁵ T; F = 7.0 × 10⁻⁴ N", "B = (2×10⁻⁷×35)/0.2 = 3.5×10⁻⁵ T; F = I2 l B = 10 × 2 × 3.5×10⁻⁵ = 7.0×10⁻⁴ N.", P_MAG1),
        ("Explain the magnetic properties of soft iron vs hard steel using their B–H hysteresis curves.", "Soft iron: tall, narrow loop (high μ, low retentivity/coercivity, low loss). Steel: wide loop (high retentivity & coercivity).", "1.5 marks each.", P_MAG2),
        ("A bar magnet of magnetic moment 2.0 A m² is placed at 30° to a uniform 0.4 T magnetic field. Find (a) torque acting on it and (b) potential energy.", "(a) 0.40 N m  (b) -0.693 J", "τ = 2×0.4×sin30° = 0.40 N m; U = -2×0.4×cos30° = -0.693 J.", P_MAG2),
        ("A circular coil of 200 turns and area 0.04 m² is perpendicular to a magnetic field increasing from 0.1 T to 0.5 T in 0.1 s. Find induced EMF and heat dissipated in 0.1 s if coil resistance is 8 Ω.", "ε = 32 V; H = 12.8 J", "ε = 200×0.04×(0.4/0.1) = 32 V; H = (ε²/R)t = (1024/8)×0.1 = 12.8 J.", P_EMI),
        ("Define mutual inductance and derive M = μ0 N1 N2 A / l for two coaxial solenoids.", "Φ2 = M I1 => M = μ0 N1 N2 A / l.", "3 marks.", P_EMI),
        ("An AC voltage V = 200 sin(100π t) is applied across a 40 Ω resistor. Find (a) RMS voltage, (b) frequency, and (c) average power dissipated.", "(a) 141.4 V  (b) 50 Hz  (c) 500 W", "V_rms = 200/√2 = 141.4 V; f = 50 Hz; P = V_rms²/R = 20000/40 = 500 W.", P_AC),
        ("In a series RC circuit, R = 30 Ω and X_C = 40 Ω across 200 V AC. Find (a) impedance, (b) current, and (c) phase angle between V and I.", "(a) 50 Ω  (b) 4.0 A  (c) 53.1° (current leads voltage)", "Z = √(30²+40²) = 50 Ω; I = 200/50 = 4 A; tanφ = 40/30 = 4/3.", P_AC),
        ("Why does a transformer core heat up during operation? Mention three causes and their remedies.", "1. Copper I²R loss (thick wires). 2. Eddy current loss (laminated core). 3. Hysteresis loss (soft iron core).", "1 mark each.", P_AC),
        ("Calculate the peak electric and magnetic fields in a laser beam of intensity 100 W m⁻² in vacuum (c = 3×10⁸ m s⁻¹, ε0 = 8.85×10⁻¹²).", "E0 = 274.6 V m⁻¹; B0 = 9.15 × 10⁻⁷ T", "I = 1/2 ε0 c E0² => E0 = √(2×100 / (8.85×10⁻¹²×3×10⁸)) = 274.6 V m⁻¹; B0 = E0/c.", P_EMW),
        ("State three properties of electromagnetic waves and write the relation between E0, B0, and c.", "1. Transverse (E ⊥ B ⊥ v). 2. Travel at c = 1/√(μ0ε0) in vacuum. 3. Carry energy and momentum; E0 / B0 = c.", "3 marks.", P_EMW),
        ("A convex lens of focal length 15 cm and concave mirror of focal length 10 cm are placed coaxially 50 cm apart. An object is 30 cm in front of the lens. Find the final image position after reflection from the mirror and second refraction through the lens.", "Coincides with object / check: u1=-30 => v1=+30 cm (20 cm in front of mirror = at C of mirror!). Mirror reflects back to +30 cm (u2=+30? No, 30 cm right of lens) => lens forms final image at -30 cm (at original object!).", "Since v1 = +30 cm lies at the centre of curvature (2f = 20 cm) of the mirror, rays hit the mirror normally, retrace their path, and form the final image at the object itself (30 cm in front of lens).", P_RAY),
        ("Derive the lens formula 1/v - 1/u = 1/f for a thin convex lens forming a real image.", "Using ΔABO ~ ΔA'B'O and ΔMOF2 ~ ΔA'B'F2 with sign convention.", "3 marks.", P_RAY),
        ("Explain why a prism disperses white light into seven colours while a glass slab does not.", "In a prism, faces are inclined so deviations of different colours (δ = (n-1)A) add up; in a parallel-sided slab, emergent rays of all colours remain parallel to the incident ray.", "3 marks.", P_RAY),
        ("In YDSE, slits are 0.3 mm apart and screen is 1.5 m away. Wavelength is 600 nm. Find (a) fringe width, (b) distance between 2nd bright and 3rd bright fringe, and (c) angular fringe width.", "(a) 3.0 mm  (b) 3.0 mm  (c) 2.0 × 10⁻³ rad", "β = 600×10⁻⁹×1.5 / 3×10⁻⁴ = 3.0 mm; θ = λ/d = 2×10⁻³ rad.", P_WAVE),
        ("Explain how the central maximum of a single-slit diffraction pattern changes if (a) slit width is doubled, (b) screen is moved twice as far, and (c) light wavelength increases.", "(a) Linear width halves. (b) Linear width doubles. (c) Both angular and linear widths increase.", "1 mark each.", P_WAVE),
        ("Light of wavelength 250 nm falls on a metal of work function 3.0 eV. Find (a) photon energy in eV, (b) maximum kinetic energy of photoelectrons, and (c) stopping potential. (hc = 1240 eV nm)", "(a) 4.96 eV  (b) 1.96 eV  (c) 1.96 V", "E = 1240/250 = 4.96 eV; K_max = 4.96 - 3.00 = 1.96 eV; V0 = 1.96 V.", P_DUAL),
        ("An α-particle is accelerated through a potential difference of 1000 V. Calculate its de Broglie wavelength (m_α = 6.64 × 10⁻²⁷ kg, q = 3.2 × 10⁻¹⁹ C).", "3.22 × 10⁻¹³ m (0.322 pm)", "λ = h / √(2 m q V) = 6.63×10⁻³⁴ / √(2 × 6.64×10⁻²⁷ × 3.2×10⁻¹⁹ × 1000) = 3.22 × 10⁻¹³ m.", P_DUAL),
        ("In hydrogen atom, an electron transitions from n = 4 to n = 1. Calculate the energy released in eV and the wavelength of emitted photon (R = 1.097 × 10⁷ m⁻¹).", "ΔE = 12.75 eV; λ = 97.2 nm", "1/λ = R(1 - 1/16) = 15R/16 => λ = 97.2 nm.", P_ATOM),
        ("Compare the radii and speeds of an electron in the 1st, 2nd, and 3rd Bohr orbits of hydrogen.", "r1 : r2 : r3 = 1 : 4 : 9; v1 : v2 : v3 = 6 : 3 : 2 (1 : 1/2 : 1/3).", "1.5 marks each.", P_ATOM),
        ("Calculate the binding energy of an α-particle (⁴He) in MeV given m_p = 1.007825 u, m_n = 1.008665 u, m(⁴He) = 4.002603 u.", "28.30 MeV", "Δm = 2(1.007825+1.008665) - 4.002603 = 0.030377 u; BE = 0.030377 × 931.5 = 28.30 MeV.", P_NUC),
        ("Explain why nuclear density is much higher than atomic density (~10¹⁴ times higher) and practically constant for all elements.", "Nucleus packs nearly 99.97% of atomic mass into ~10⁻¹⁵ of atomic volume; R = R0 A^(1/3) makes ρ independent of A.", "3 marks.", P_NUC),
        ("Draw the circuit diagram of a full-wave bridge rectifier using four diodes and explain how current flows in the same direction through the load in both half-cycles.", "Opposite diode pairs (D1–D3 and D2–D4) conduct alternately, keeping load current unidirectional.", "3 marks.", P_SEMI),
        ("Explain why the reverse bias current in a p-n junction diode is very small (μA) and independent of applied reverse voltage below breakdown.", "Minority carriers are scarce and thermally generated at a fixed rate; reverse field sweeps all available minority carriers across.", "3 marks.", P_SEMI),
        ("A silicon p-n diode has knee voltage 0.7 V and constant forward dynamic resistance 10 Ω above 0.7 V. Find current when connected in series with a 90 Ω resistor across a 5.7 V battery (forward biased).", "50 mA", "I = (5.7 - 0.7) / (90 + 10) = 5.0 / 100 = 0.050 A = 50 mA.", P_SEMI),
        ("Define forbidden energy gap. Why does Diamond behave as an insulator while Silicon behaves as a semiconductor at 300 K?", "E_g(diamond) ≈ 5.4 eV >> k_B T (~0.026 eV); E_g(Si) ≈ 1.1 eV allows thermal excitation of electron–hole pairs.", "3 marks.", P_SEMI),
        ("A 20 μF capacitor is charged to 500 V and then connected across an uncharged 30 μF capacitor. Find final voltage and energy lost.", "V = 200 V; Energy lost = 1.50 J", "U_i = 0.5×20×10⁻⁶×250000 = 2.50 J; V = (20×500)/50 = 200 V; U_f = 0.5×50×10⁻⁶×40000 = 1.00 J; ΔU = 1.50 J.", P_EL2),
        ("Two cells of EMFs 2 V and 3 V and internal resistances 1 Ω and 2 Ω are connected in parallel with like polarities together. Find equivalent EMF and current through an external 4 Ω resistor.", "E_eq = 7/3 V; I = 0.50 A", "r_eq = 2/3 Ω; E_eq = (2×2+3×1)/3 = 7/3 V; I = (7/3)/(4 + 2/3) = 7/14 = 0.50 A.", P_CUR),
        ("An α-particle is accelerated through 10 kV and enters a 0.5 T perpendicular magnetic field. Find its speed and radius of circular path (m = 6.64×10⁻²⁷ kg, q = 3.2×10⁻¹⁹ C).", "v = 9.82 × 10⁵ m s⁻¹; r = 4.07 cm", "v = √(2qV/m) = √(2×3.2×10⁻¹⁹×10⁴ / 6.64×10⁻²⁷) = 9.82×10⁵ m s⁻¹; r = mv/(qB) = 4.07 cm.", P_MAG1),
        ("A 100 mH inductor, 25 μF capacitor, and 15 Ω resistor are connected in series to a 120 V, 50 Hz source. Find X_L, X_C, and impedance Z.", "X_L = 31.4 Ω; X_C = 127.3 Ω; Z = 97.1 Ω", "Z = √(15² + (31.4 - 127.3)²) = √(225 + 9197) = 97.1 Ω.", P_AC),
        ("A beam of light of wavelength 500 nm enters water (n = 4/3) from air. Find its frequency, speed, and wavelength in water.", "ν = 6.0 × 10¹⁴ Hz; v = 2.25 × 10⁸ m s⁻¹; λ_w = 375 nm", "ν stays 3×10⁸/500×10⁻⁹ = 6×10¹⁴ Hz; v = c/n; λ_w = 500/(4/3) = 375 nm.", P_RAY),
        ("Explain how the stopping potential in photoelectric effect depends on (a) frequency and (b) intensity of incident light.", "(a) Increases linearly with frequency above ν0 (eV0 = hν - φ0). (b) Completely independent of intensity.", "1.5 marks each.", P_DUAL),
        ("Why is a choke coil used in AC circuits instead of a resistor, and why does its core use laminated soft iron?", "Choke consumes ~zero average power (φ ≈ 90°); laminated soft iron increases inductance while minimising eddy current and hysteresis losses.", "3 marks.", P_AC),
    ]
    for t, a, s, ch in raw:
        if "2.83 × 10⁻⁵" in a:
            a = "5.66 × 10⁻⁵ T"
            s = "Four straight segments at perpendicular distance a = 0.05 m: B = 4 × (10⁻⁷ × 5 / 0.05)(sin45° + sin45°) = 4 × 10⁻⁵ × √2 = 5.66 × 10⁻⁵ T."
        items.append(subj_q(t, ch, a, s, r3))
    return items
