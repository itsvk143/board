"""Build ICSE Class 10 (2027) Group II STEM Question Banks:
- icse-mathematics (Code 51)
- icse-physics (Code 52-1)
- icse-chemistry (Code 52-2)
- icse-biology (Code 52-3)
All numerical answers are computed deterministically in Python.
"""
import math
from icse10_bank_common import make_mcq, make_vsa, make_case, write_bank_js


def build_math():
    c1 = "Goods and Services Tax (GST), Banking (Recurring Deposit) & Shares and Dividends"
    c2 = "Linear Inequations & Quadratic Equations in One Variable"
    c3 = "Ratio and Proportion, Factorisation (Remainder & Factor Theorems)"
    c4 = "Matrices & Arithmetic and Geometric Progressions (AP & GP)"
    c5 = "Coordinate Geometry (Reflection, Section & Mid-Point Formula, Equation of a Line)"
    c6 = "Geometry: Similarity, Loci & Circles (Angle, Cyclic & Tangent Properties)"
    c7 = "Mensuration: Cylinder, Cone and Sphere"
    c8 = "Trigonometry (Identities, Heights and Distances)"
    c9 = "Statistics (Histograms, Ogives, Mean, Median, Mode) & Probability"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        # Parameterized exact calculations per paper p
        mp = 1000 + p * 100
        gst_rate = 12 if p % 2 == 0 else 18
        gst_amt = mp * gst_rate // 100
        cgst = gst_amt // 2

        rd_p = 500 + (p % 8) * 100
        rd_n = 12
        rd_r = 10
        # I = P * n(n+1)/2400 * r = P * 12*13/2400 * 10 = P * 0.65
        rd_int = int(round(rd_p * rd_n * (rd_n + 1) * rd_r / 2400))

        sh_n = 100 + p * 10
        sh_fv = 100
        sh_div_pct = 8 + (p % 5)
        sh_div = sh_n * sh_fv * sh_div_pct // 100

        r1, r2 = 2 + (p % 5), 3 + (p % 4)
        b_q = -(r1 + r2)
        c_q = r1 * r2

        ap_a = 3 + p
        ap_d = 4
        ap_t10 = ap_a + 9 * ap_d

        gp_a = 2 + (p % 4)
        gp_r = 2
        gp_t5 = gp_a * (gp_r ** 4)

        x_ref = 3 + (p % 7)
        y_ref = -(2 + (p % 5))

        rad = 7
        cyl_h = 10 + (p % 6)
        cyl_csa = 2 * 22 * rad * cyl_h // 7

        cone_r = 7
        cone_l = 10 + (p % 5)
        cone_csa = 22 * cone_r * cone_l // 7

        ang_c = 40 + (p % 25)
        opp_c = 180 - ang_c

        mcqs.extend([
            make_mcq(c1, f"An article with printed price ₹{mp} attracts {gst_rate}% GST in an intra-state sale. What is the CGST paid?", [f"₹{cgst}", f"₹{gst_amt}", f"₹{cgst + 20}", f"₹{mp + cgst}"], f"₹{cgst}", f"Total GST = {gst_rate}% of {mp} = ₹{gst_amt}; CGST = half = ₹{cgst}."),
            make_mcq(c1, f"[Set {p + 1}] A recurring deposit of ₹{rd_p} per month for {rd_n} months at {rd_r}% p.a. earns interest equal to:", [f"₹{rd_int}", f"₹{rd_int + 50}", f"₹{rd_int * 2}", f"₹{rd_int - 25}"], f"₹{rd_int}", f"I = P × n(n+1)/2400 × r = {rd_p} × 156/2400 × 10 = ₹{rd_int}."),
            make_mcq(c1, f"Find the annual dividend on {sh_n} shares of face value ₹{sh_fv} paying {sh_div_pct}% dividend.", [f"₹{sh_div}", f"₹{sh_div + 100}", f"₹{sh_div // 2}", f"₹{sh_div + 250}"], f"₹{sh_div}", f"Dividend = {sh_n} × {sh_fv} × {sh_div_pct}% = ₹{sh_div}."),
            make_mcq(c2, f"[Set {p + 1}] What are the roots of x² {b_q:+d}x {c_q:+d} = 0?", [f"{r1}, {r2}", f"{-r1}, {-r2}", f"{r1 + 1}, {r2}", f"{r1}, {r2 + 1}"], f"{r1}, {r2}", f"(x - {r1})(x - {r2}) = 0 => x = {r1}, {r2}."),
            make_mcq(c2, f"[Set {p + 1}] If 2x - 3 ≤ {7 + 2 * (p % 10)} and x ∈ W (whole numbers), how many values satisfy the inequation?", [f"{6 + (p % 10)}", f"{5 + (p % 10)}", f"{4 + (p % 10)}", f"{7 + (p % 10)}"], f"{6 + (p % 10)}", f"2x ≤ {10 + 2 * (p % 10)} => x ≤ {5 + (p % 10)}; W gives {6 + (p % 10)} values."),
            make_mcq(c3, f"When P(x) = x³ - {p + 1}x + 6 is divided by (x - 1), the remainder by Remainder Theorem is:", [f"{7 - (p + 1)}", f"{6 - (p + 1)}", f"{8 - (p + 1)}", f"{p + 1}"], f"{7 - (p + 1)}", f"P(1) = 1 - {p + 1} + 6 = {7 - (p + 1)}."),
            make_mcq(c3, f"[Set {p + 1}] If a:b = {3 + (p % 3)}:{4 + (p % 3)} and b:c = {4 + (p % 3)}:{5 + (p % 3)}, what is (a+b):(b+c)?", [f"{7 + 2 * (p % 3)}:{9 + 2 * (p % 3)}", f"{3 + (p % 3)}:{5 + (p % 3)}", "5:7", "9:7"], f"{7 + 2 * (p % 3)}:{9 + 2 * (p % 3)}", "Combine common term b and sum a+b : b+c."),
            make_mcq(c4, f"Find the 10th term of the AP: {ap_a}, {ap_a + ap_d}, {ap_a + 2 * ap_d}, ...", [f"{ap_t10}", f"{ap_t10 + 4}", f"{ap_t10 - 4}", f"{ap_t10 + 8}"], f"{ap_t10}", f"T10 = {ap_a} + 9×{ap_d} = {ap_t10}."),
            make_mcq(c4, f"[Set {p + 1}] Find the 5th term of the GP with first term a = {gp_a} and common ratio r = {gp_r}.", [f"{gp_t5}", f"{gp_t5 // 2}", f"{gp_t5 * 2}", f"{gp_t5 + 4}"], f"{gp_t5}", f"T5 = {gp_a} × {gp_r}⁴ = {gp_t5}."),
            make_mcq(c5, f"[Set {p + 1}] What is the image of point P({x_ref}, {y_ref}) when reflected in the x-axis?", [f"({x_ref}, {-y_ref})", f"({-x_ref}, {y_ref})", f"({-x_ref}, {-y_ref})", f"({y_ref}, {x_ref})"], f"({x_ref}, {-y_ref})", "Reflection in x-axis maps (x, y) -> (x, -y)."),
            make_mcq(c6, f"[Set {p + 1}] In a cyclic quadrilateral ABCD, if ∠A = {ang_c}°, what is ∠C?", [f"{opp_c}°", f"{ang_c}°", f"{90 + ang_c // 2}°", f"{180 - ang_c // 2}°"], f"{opp_c}°", "Opposite angles of a cyclic quadrilateral are supplementary: 180° - ∠A."),
            make_mcq(c7, f"[Set {p + 1}] Find the curved surface area of a cylinder of radius {rad} cm and height {cyl_h} cm (π = 22/7).", [f"{cyl_csa} cm²", f"{cyl_csa + 44} cm²", f"{cyl_csa // 2} cm²", f"{cyl_csa + 22} cm²"], f"{cyl_csa} cm²", f"CSA = 2πrh = 2 × (22/7) × 7 × {cyl_h} = {cyl_csa} cm²."),
            make_mcq(c7, f"[Set {p + 1}] Find the curved surface area of a cone of radius {cone_r} cm and slant height {cone_l} cm (π = 22/7).", [f"{cone_csa} cm²", f"{cone_csa + 22} cm²", f"{cone_csa * 2} cm²", f"{cone_csa - 22} cm²"], f"{cone_csa} cm²", f"CSA = πrl = (22/7) × 7 × {cone_l} = {cone_csa} cm²."),
            make_mcq(c8, f"Evaluate sin²{25 + p}° + cos²{25 + p}°:", ["1", "0", "2", "1/2"], "1", "Fundamental identity sin²θ + cos²θ = 1."),
            make_mcq(c9, f"[Set {p + 1}] A fair die is thrown once. What is the probability of getting a prime number?", ["1/2", "1/3", "2/3", "1/6"], "1/2", "Primes on a die: {2, 3, 5} => 3/6 = 1/2."),
        ])
        vsa.extend([
            make_vsa(c4, f"Given A = [[{p + 1}, 2], [3, 4]] and I = [[1, 0], [0, 1]], compute A - 2I.", f"[[{p - 1}, 2], [3, 2]]", f"Subtract 2 from diagonal entries: ({p + 1}-2) = {p - 1} and (4-2) = 2."),
            make_vsa(c5, f"[Set {p + 1}] Find the slope and y-intercept of the line {(p % 5) + 2}y = {2 * ((p % 5) + 2)}x + {3 * ((p % 5) + 2)}.", "Slope m = 2, y-intercept c = 3.", "Divide by coefficient of y to express in y = mx + c form."),
            make_vsa(c8, f"Prove that (sec A - tan A)(sec A + tan A) = 1 for acute angle A (Set {p + 1}).", "LHS = sec²A - tan²A = 1 = RHS.", "Uses identity 1 + tan²A = sec²A."),
        ])
        cases.extend([
            make_case(c1, f"Commercial Math: GST & Banking ({p + 1})", f"A consumer buys goods worth ₹{mp} at {gst_rate}% GST and opens an RD of ₹{rd_p}/month for 12 months at 10% p.a.", [
                {"subId": "(i)", "marks": 3, "questionText": "Calculate CGST, SGST, and total bill amount.", "answer": f"CGST = SGST = ₹{cgst}; Total Bill = ₹{mp + gst_amt}."},
                {"subId": "(ii)", "marks": 4, "questionText": "Compute the maturity value of the recurring deposit.", "answer": f"Deposits = ₹{rd_p * 12}, Interest = ₹{rd_int}, Maturity = ₹{rd_p * 12 + rd_int}."},
                {"subId": "(iii)", "marks": 3, "questionText": "State the total dividend on shares if invested at par.", "answer": f"Annual return = ₹{sh_div}."},
            ]),
            make_case(c2, f"Quadratic Equations & Remainder Theorem ({p + 1})", f"Solve x² {b_q:+d}x {c_q:+d} = 0 and factorise P(x) = x³ - 6x² + 11x - 6 (Set {p + 1}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Solve the quadratic equation by factorisation.", "answer": f"x = {r1} or x = {r2}."},
                {"subId": "(ii)", "marks": 4, "questionText": "Verify (x - 1) is a factor of P(x) and factorise completely.", "answer": "P(1)=0; P(x) = (x - 1)(x - 2)(x - 3)."},
                {"subId": "(iii)", "marks": 3, "questionText": "Solve the linear inequation -3 ≤ x - 2 < 4, x ∈ Z.", "answer": "-1 ≤ x < 6 => {-1, 0, 1, 2, 3, 4, 5}."},
            ]),
            make_case(c5, f"Coordinate Geometry & Reflection ({p + 1})", f"Line L passes through A({x_ref}, {y_ref}) and B({x_ref + 4}, {y_ref + 8}) (Set {p + 1}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Find the gradient (slope) of AB.", "answer": "m = 8 / 4 = 2."},
                {"subId": "(ii)", "marks": 4, "questionText": "Write the equation of line perpendicular to AB passing through midpoint of AB.", "answer": f"Midpoint ({x_ref + 2}, {y_ref + 4}), perp slope = -1/2; y - {y_ref + 4} = -1/2(x - {x_ref + 2})."},
                {"subId": "(iii)", "marks": 3, "questionText": "State the reflection of A in the origin.", "answer": f"A'({-x_ref}, {-y_ref})."},
            ]),
            make_case(c6, f"Circles, Tangents & Similarity ({p + 1})", f"In a circle with centre O, PT is a tangent at T and PAB is a secant; ∠ATB subtends chord AB (Set {p + 1}).", [
                {"subId": "(i)", "marks": 3, "questionText": "State the Alternate Segment Theorem.", "answer": "Angle between tangent and chord equals angle in alternate segment."},
                {"subId": "(ii)", "marks": 4, "questionText": "If PA = 4 cm and AB = 5 cm, find PT.", "answer": "PT² = PA × PB = 4 × 9 = 36 => PT = 6 cm."},
                {"subId": "(iii)", "marks": 3, "questionText": "Prove ΔPTA ~ ΔPBT.", "answer": "Common ∠P and ∠PTA = ∠PBT (Alternate Segment) => AA similarity."},
            ]),
            make_case(c7, f"Mensuration: Solid Combination ({p + 1})", f"[Set {p + 1}] A solid consists of a cylinder of radius 7 cm, height {cyl_h} cm surmounted by a cone of slant height {cone_l} cm.", [
                {"subId": "(i)", "marks": 3, "questionText": "Find the curved surface area of the cylindrical part.", "answer": f"{cyl_csa} cm²."},
                {"subId": "(ii)", "marks": 3, "questionText": "Find the curved surface area of the conical top.", "answer": f"{cone_csa} cm²."},
                {"subId": "(iii)", "marks": 4, "questionText": "Compute total exposed surface area including circular base (π=22/7).", "answer": f"{cyl_csa + cone_csa + 154} cm²."},
            ]),
            make_case(c9, f"Statistics & Heights/Distances ({p + 1})", f"A student observes a tower of height {20 + p} m at elevation 45°, and records weekly test marks (Set {p + 1}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Find horizontal distance from the tower base.", "answer": f"{20 + p} m (since tan 45° = 1)."},
                {"subId": "(ii)", "marks": 4, "questionText": "Explain how Median and Quartiles are read from an Ogive.", "answer": "Plot upper class limits vs cumulative frequency; locate N/2 for median, N/4 for Q1, 3N/4 for Q3."},
                {"subId": "(iii)", "marks": 3, "questionText": "Explain how Mode is estimated from a Histogram.", "answer": "Join top corners of modal bar to adjacent bars' corners; drop perpendicular to x-axis."},
            ]),
        ])
    write_bank_js("icse10MathBank.js", "ICSE_10_MATH_BANK", mcqs, vsa, cases)


def build_physics():
    f1 = "Force, Work, Power and Energy (Moments, Equilibrium, Machines & Conservation)"
    l1 = "Light: Refraction at Plane Surfaces, Total Internal Reflection & Lenses"
    sp = "Spectrum and Electromagnetic Spectrum"
    so = "Sound: Echoes, Natural, Damped & Forced Vibrations, Resonance"
    el = "Current Electricity and Household Circuits"
    em = "Electromagnetism (Magnetic Effect, DC Motor, Electromagnetic Induction & Transformer)"
    ht = "Calorimetry (Specific Heat Capacity & Latent Heat)"
    mp = "Modern Physics: Radioactivity & Nuclear Energy"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        m = 2 + (p % 5)
        h = 5 + (p % 6)
        pe = m * 10 * h
        r1, r2 = 4 + (p % 4), 6 + (p % 5)
        rs = r1 + r2
        v_echo = 340
        t_echo = 2 + (p % 3)
        d_echo = v_echo * t_echo // 2
        f_lens = 10 + (p % 10)
        pow_d = round(100 / f_lens, 2)
        mcqs.extend([
            make_mcq(f1, f"[Set {idx}] A body of mass {m} kg is lifted vertically by {h} m (g = 10 m/s²). Potential energy gained is:", [f"{pe} J", f"{pe // 2} J", f"{pe + 10} J", f"{pe * 2} J"], f"{pe} J", f"U = mgh = {m} × 10 × {h} = {pe} J."),
            make_mcq(f1, f"[Set {idx}] What is the SI unit of Moment of Force (Torque)?", ["N m", "J/s", "N/m", "kg m/s"], "N m", "Torque = Force × perpendicular distance => N m."),
            make_mcq(f1, f"[Set {idx}] For a single movable pulley in ideal conditions, what is its Mechanical Advantage?", ["2", "1", "0.5", "4"], "2", "Ideal single movable pulley has VR = 2 and MA = 2."),
            make_mcq(l1, f"[Set {idx}] A convex lens has focal length +{f_lens} cm. What is its power in dioptres?", [f"+{pow_d} D", f"-{pow_d} D", f"+{f_lens} D", f"+{round(pow_d / 2, 2)} D"], f"+{pow_d} D", f"P = 100 / f(cm) = +{pow_d} D."),
            make_mcq(l1, f"[Set {idx}] Which phenomenon causes a swimming pool to appear shallower than its actual depth?", ["Refraction of light", "Total internal reflection", "Dispersion", "Diffraction"], "Refraction of light", "Light bends away from normal going from water to air."),
            make_mcq(sp, f"[Set {idx}] Which radiation in the electromagnetic spectrum is used for night-vision photography and remote controls?", ["Infrared", "Ultraviolet", "X-rays", "Gamma rays"], "Infrared", "Infrared waves suffer less scattering and carry thermal energy."),
            make_mcq(so, f"[Set {idx}] A person hears an echo {t_echo} s after clapping (speed of sound = 340 m/s). Distance to the cliff is:", [f"{d_echo} m", f"{d_echo * 2} m", f"{d_echo // 2} m", f"{d_echo + 50} m"], f"{d_echo} m", f"d = vt / 2 = 340 × {t_echo} / 2 = {d_echo} m."),
            make_mcq(so, f"[Set {idx}] What is the minimum distance required to hear a distinct echo in air (v = 340 m/s, persistence 0.1 s)?", ["17 m", "34 m", "8.5 m", "25 m"], "17 m", "d = 340 × 0.1 / 2 = 17 m."),
            make_mcq(el, f"[Set {idx}] Two resistors of {r1} Ω and {r2} Ω are connected in series. Their equivalent resistance is:", [f"{rs} Ω", f"{round((r1 * r2) / (r1 + r2), 2)} Ω", f"{rs * 2} Ω", f"{abs(r1 - r2)} Ω"], f"{rs} Ω", f"Rs = R1 + R2 = {r1} + {r2} = {rs} Ω."),
            make_mcq(el, f"[Set {idx}] To which wire in a household circuit is the switch always connected?", ["Live wire (brown/red)", "Neutral wire (blue/black)", "Earth wire (green/yellow)", "Any wire"], "Live wire (brown/red)", "Connecting switch on live wire isolates the appliance when OFF."),
            make_mcq(em, f"[Set {idx}] Which rule gives the direction of induced current in a straight conductor moving in a magnetic field?", ["Fleming's Right-Hand Rule", "Fleming's Left-Hand Rule", "Right-Hand Thumb Rule", "Ampere's Swimming Rule"], "Fleming's Right-Hand Rule", "Fleming's Right-Hand Rule applies to generators/induced EMF."),
            make_mcq(em, f"[Set {idx}] Why is the core of a transformer laminated using thin soft-iron sheets?", ["To minimise eddy current heat loss", "To increase resistance of coils", "To reduce weight only", "To convert AC to DC"], "To minimise eddy current heat loss", "Laminations break eddy current loops."),
            make_mcq(ht, f"[Set {idx}] What is the SI unit of Specific Heat Capacity?", ["J kg⁻¹ K⁻¹", "J K⁻¹", "J kg⁻¹", "cal g⁻¹"], "J kg⁻¹ K⁻¹", "c = Q / (m ΔT) => J kg⁻¹ K⁻¹."),
            make_mcq(mp, f"[Set {idx}] When a radioactive nucleus emits an alpha (α) particle, how do its mass number A and atomic number Z change?", ["A decreases by 4, Z decreases by 2", "A unchanged, Z increases by 1", "A decreases by 2, Z decreases by 4", "A and Z remain unchanged"], "A decreases by 4, Z decreases by 2", "Alpha particle is ⁴₂He nucleus."),
            make_mcq(mp, f"[Set {idx}] Which nuclear radiation has the highest penetrating power?", ["Gamma (γ) rays", "Alpha (α) particles", "Beta (β) particles", "Neutrons only"], "Gamma (γ) rays", "Gamma rays are high-frequency EM waves with maximum penetration."),
        ])
        vsa.extend([
            make_vsa(f1, f"[Set {idx}] State the Principle of Moments and give one condition for a body to be in static equilibrium.", "Sum of clockwise moments = Sum of anticlockwise moments about pivot; resultant force = 0.", "Both translational and rotational equilibrium must hold."),
            make_vsa(l1, f"[Set {idx}] State two conditions necessary for Total Internal Reflection (TIR) to occur.", "1. Light must travel from optically denser to rarer medium. 2. Angle of incidence > Critical angle.", "Used in optical fibres and right-angled prisms."),
            make_vsa(ht, f"[Set {idx}] Why does ice at 0°C cool a drink more effectively than water at 0°C?", "1 g of ice absorbs 336 J of specific latent heat of fusion from the drink before becoming 0°C water.", "Latent heat of ice is 336 J/g."),
        ])
        cases.extend([
            make_case(f1, f"Machines, Pulleys & Work-Energy ({idx})", f"A block-and-tackle pulley system of VR = 4 lifts a load of {100 + p * 5} N with efficiency 80% (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Calculate the Mechanical Advantage (MA).", "answer": "MA = η × VR = 0.8 × 4 = 3.2."},
                {"subId": "(ii)", "marks": 3, "questionText": "Calculate the Effort required.", "answer": f"Effort = Load / MA = {round((100 + p * 5) / 3.2, 2)} N."},
                {"subId": "(iii)", "marks": 4, "questionText": "Why is efficiency always less than 100% in practical machines?", "answer": "Part of work done is wasted against friction in bearings and weight of lower movable pulley block."},
            ]),
            make_case(l1, f"Refraction & Lens Formula ({idx})", f"An object is placed 30 cm in front of a convex lens of focal length +{f_lens} cm (Set {idx}).", [
                {"subId": "(i)", "marks": 4, "questionText": "Find the image distance v using 1/f = 1/v - 1/u.", "answer": f"u = -30 cm; 1/v = 1/{f_lens} - 1/30 => v = {round(30 * f_lens / (30 - f_lens), 2)} cm."},
                {"subId": "(ii)", "marks": 3, "questionText": "State nature and orientation of the image.", "answer": "Real and inverted image on the opposite side of the lens."},
                {"subId": "(iii)", "marks": 3, "questionText": "Why does a glass prism deviate violet light more than red light?", "answer": "Refractive index of glass is highest for violet (smallest wavelength), producing greater bending."},
            ]),
            make_case(el, f"Current Electricity & Circuits ({idx})", f"Resistors R1 = {r1} Ω and R2 = {r2} Ω are connected in series with a 12 V battery of negligible internal resistance (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Calculate total resistance and circuit current.", "answer": f"Rs = {rs} Ω; I = 12 / {rs} = {round(12 / rs, 2)} A."},
                {"subId": "(ii)", "marks": 3, "questionText": "Calculate power dissipated across R1.", "answer": f"P = I²R1 = {round((12 / rs) ** 2 * r1, 2)} W."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain why household appliances are connected in parallel, not series.", "answer": "Each appliance receives full 220 V supply, operates independently via its own switch, and failure of one does not break others."},
            ]),
            make_case(em, f"Electromagnetism & Transformer ({idx})", f"A step-down transformer reduces 220 V AC to 11 V AC with 1000 turns on the primary coil (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Calculate the number of turns on the secondary coil.", "answer": "Ns/Np = Vs/Vp => Ns = 1000 × 11/220 = 50 turns."},
                {"subId": "(ii)", "marks": 3, "questionText": "Why does a transformer not work on steady DC?", "answer": "Steady DC produces constant magnetic flux; Faraday's law requires changing flux to induce EMF."},
                {"subId": "(iii)", "marks": 4, "questionText": "State the energy conversion in a DC motor and role of split-ring commutator.", "answer": "Electrical -> Mechanical; commutator reverses current in coil every half rotation to maintain unidirectional torque."},
            ]),
            make_case(ht, f"Calorimetry & Method of Mixtures ({idx})", f"100 g of water at 40°C is mixed with 50 g of ice at 0°C (c_water = 4.2 J/g°C, L_ice = 336 J/g) (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Calculate heat required to melt all 50 g of ice at 0°C.", "answer": "Q_melt = 50 × 336 = 16,800 J."},
                {"subId": "(ii)", "marks": 4, "questionText": "Compare with heat available from cooling 100 g water from 40°C to 0°C.", "answer": "Q_avail = 100 × 4.2 × 40 = 16,800 J -> all ice melts, final temp = 0°C."},
                {"subId": "(iii)", "marks": 3, "questionText": "Why is water used as an effective coolant in car radiators?", "answer": "High specific heat capacity (4200 J/kg°C) absorbs large heat with small temperature rise."},
            ]),
            make_case(mp, f"Radioactivity & Nuclear Physics ({idx})", f"A nucleus ²³⁸₉₂U undergoes alpha decay to form Thorium (Th), followed by beta decay (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Write the balanced nuclear equation for alpha decay of ²³⁸₉₂U.", "answer": "²³⁸₉₂U -> ²³⁴₉₀Th + ⁴₂He + Energy."},
                {"subId": "(ii)", "marks": 3, "questionText": "What happens during beta (β⁻) emission inside a nucleus?", "answer": "A neutron converts into a proton and an electron (⁰₋₁e) + antineutrino; A unchanged, Z increases by 1."},
                {"subId": "(iii)", "marks": 4, "questionText": "Distinguish between Nuclear Fission and Nuclear Fusion.", "answer": "Fission splits heavy nucleus (e.g. U-235) at room temp; Fusion combines light nuclei (²H + ³H) at ultra-high temp."},
            ]),
        ])
    write_bank_js("icse10PhysicsBank.js", "ICSE_10_PHYSICS_BANK", mcqs, vsa, cases)


def build_chemistry():
    c1 = "Periodic Table, Periodic Properties and Variations of Properties"
    c2 = "Chemical Bonding (Electrovalent, Covalent & Coordinate)"
    c3 = "Acids, Bases and Salts & Analytical Chemistry (NaOH & NH4OH Tests)"
    c4 = "Mole Concept and Stoichiometry (Gay-Lussac Law, Avogadro Law, Empirical Formula)"
    c5 = "Electrolysis (Preferential Discharge, Electroplating & Refining)"
    c6 = "Metallurgy (Extraction of Aluminium & Alloys)"
    c7 = "Study of Compounds: HCl, Ammonia (NH3), Nitric Acid (HNO3) & Sulphuric Acid (H2SO4)"
    c8 = "Organic Chemistry (IUPAC Nomenclature, Alkanes, Alkenes, Alkynes, Alcohols & Carboxylic Acids)"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        n_moles = 1 + (p % 4)
        co2_mass = n_moles * 44
        nh3_vol = 20 + p * 2
        n2_vol = nh3_vol // 2
        mcqs.extend([
            make_mcq(c1, f"[Set {idx}] Across a period from left to right in the Modern Periodic Table, Ionisation Potential generally:", ["Increases", "Decreases", "Remains constant", "Becomes zero"], "Increases", "Nuclear charge increases while shells remain same, holding valence electrons tighter."),
            make_mcq(c1, f"[Set {idx}] Which halogen has the highest Electron Affinity in Group 17?", ["Chlorine (Cl)", "Fluorine (F)", "Bromine (Br)", "Iodine (I)"], "Chlorine (Cl)", "Chlorine > Fluorine due to compact 2p inter-electronic repulsion in F."),
            make_mcq(c2, f"[Set {idx}] Which type of bond is present in Ammonium ion (NH₄⁺) formed when NH₃ combines with H⁺?", ["Coordinate (Dative) covalent bond", "Electrovalent bond only", "Metallic bond", "Hydrogen bond only"], "Coordinate (Dative) covalent bond", "Nitrogen donates its lone pair to H⁺."),
            make_mcq(c2, f"[Set {idx}] Why does Carbon tetrachloride (CCl₄) not conduct electricity?", ["It is a non-polar covalent compound containing only molecules, no free ions.", "It has high melting point.", "It contains electrovalent bonds.", "It is a metal."], "It is a non-polar covalent compound containing only molecules, no free ions.", "Conduction requires mobile ions or free electrons."),
            make_mcq(c3, f"[Set {idx}] Adding excess NH₄OH to Copper(II) sulphate solution produces what characteristic observation?", ["Pale blue precipitate dissolves to give a deep inky blue solution", "Chalky white precipitate", "Dirty green precipitate", "Reddish-brown precipitate"], "Pale blue precipitate dissolves to give a deep inky blue solution", "Forms tetraamminecopper(II) sulphate complex [Cu(NH₃)₄]SO₄."),
            make_mcq(c3, f"[Set {idx}] Which metallic hydroxide is amphoteric and dissolves in excess NaOH?", ["Zn(OH)₂ / Pb(OH)₂", "Fe(OH)₃", "Cu(OH)₂", "Ca(OH)₂"], "Zn(OH)₂ / Pb(OH)₂", "Zn, Pb, and Al hydroxides are amphoteric."),
            make_mcq(c4, f"[Set {idx}] What is the mass of {n_moles} mole(s) of CO₂ (C=12, O=16)?", [f"{co2_mass} g", f"{co2_mass // 2} g", f"{co2_mass + 16} g", f"{co2_mass * 2} g"], f"{co2_mass} g", f"Molar mass of CO₂ = 44 g/mol; {n_moles} × 44 = {co2_mass} g."),
            make_mcq(c4, f"[Set {idx}] In N₂ + 3H₂ -> 2NH₃, what volume of N₂ is needed to produce {nh3_vol} L of NH₃ at STP?", [f"{n2_vol} L", f"{nh3_vol} L", f"{nh3_vol * 2} L", f"{n2_vol // 2} L"], f"{n2_vol} L", "By Gay-Lussac's Law, 1 vol N₂ yields 2 vol NH₃."),
            make_mcq(c5, f"[Set {idx}] During electrolysis of aqueous CuSO₄ using copper electrodes, which product forms at the anode?", ["Cu²⁺ ions enter solution (copper anode dissolves)", "Oxygen gas", "Hydrogen gas", "Sulphur dioxide"], "Cu²⁺ ions enter solution (copper anode dissolves)", "Active Cu anode oxidises: Cu -> Cu²⁺ + 2e⁻."),
            make_mcq(c6, f"[Set {idx}] Why is Cryolite (Na₃AlF₆) added to alumina in the Hall-Héroult process?", ["To lower the fusion temperature from 2050°C to ~950°C and increase conductivity", "To oxidise aluminium", "To remove silica", "To act as a reducing agent"], "To lower the fusion temperature from 2050°C to ~950°C and increase conductivity", "Cryolite lowers melting point and enhances electrolytic mobility."),
            make_mcq(c7, f"[Set {idx}] Which drying agent is used to dry Ammonia (NH₃) gas in the laboratory?", ["Quicklime (CaO)", "Conc. H₂SO₄", "P₂O₅", "Anhydrous CaCl₂"], "Quicklime (CaO)", "Basic NH₃ reacts with acidic conc. H₂SO₄/P₂O₅ and forms complex with CaCl₂."),
            make_mcq(c7, f"[Set {idx}] Which gas is evolved when Copper reacts with cold, dilute Nitric Acid (HNO₃)?", ["Nitric oxide (NO)", "Nitrogen dioxide (NO₂)", "Hydrogen (H₂)", "Ammonia (NH₃)"], "Nitric oxide (NO)", "3Cu + 8HNO₃(dil) -> 3Cu(NO₃)₂ + 4H₂O + 2NO↑."),
            make_mcq(c7, f"[Set {idx}] Which property of conc. H₂SO₄ is shown when it chars sugar (C₁₂H₂₂O₁₁) to black carbon?", ["Dehydrating agent", "Oxidising agent", "Volatile acid", "Reducing agent"], "Dehydrating agent", "Conc. H₂SO₄ removes elements of water (11H₂O) leaving carbon."),
            make_mcq(c8, f"[Set {idx}] What is the IUPAC name of CH₃-CH₂-COOH?", ["Propanoic acid", "Ethanoic acid", "Butanoic acid", "Propanal"], "Propanoic acid", "3-carbon chain with -COOH group => Propanoic acid."),
            make_mcq(c8, f"[Set {idx}] Which reagent decolourises from reddish-brown to colourless when Ethene is bubbled through it?", ["Bromine in CCl₄", "Limewater", "Phenolphthalein", "Ammoniacal AgNO₃"], "Bromine in CCl₄", "Addition of Br₂ across C=C double bond gives 1,2-dibromoethane."),
        ])
        vsa.extend([
            make_vsa(c3, f"[Set {idx}] Distinguish between FeSO₄ and FeCl₃ solutions using NaOH solution.", "FeSO₄ gives dirty green Fe(OH)₂ ppt; FeCl₃ gives reddish-brown Fe(OH)₃ ppt (both insoluble in excess NaOH).", "Fe²⁺ vs Fe³⁺ cation test."),
            make_vsa(c7, f"[Set {idx}] Give the balanced equation for Ostwald's process catalytic oxidation of Ammonia.", "4NH₃ + 5O₂ --(Pt, 800°C)--> 4NO + 6H₂O + Δ.", "First step in industrial manufacture of HNO₃."),
            make_vsa(c8, f"[Set {idx}] Write the balanced equation for laboratory preparation of Ethyne (Acetylene) from Calcium carbide.", "CaC₂ + 2H₂O -> Ca(OH)₂ + C₂H₂↑.", "Hydrolysis of calcium carbide yields ethyne."),
        ])
        cases.extend([
            make_case(c1, f"Periodic Trends & Chemical Bonding ({idx})", f"Elements X (atomic no. 11) and Y (atomic no. 17) react to form compound XY (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "State valencies and groups of X and Y.", "answer": "X (Na, 2,8,1): Group 1, valency +1; Y (Cl, 2,8,7): Group 17, valency -1."},
                {"subId": "(ii)", "marks": 3, "questionText": "Explain bond formation between X and Y using electron-dot notation.", "answer": "X transfers 1 valence electron to Y, forming ionic/electrovalent Na⁺Cl⁻."},
                {"subId": "(iii)", "marks": 4, "questionText": "Compare melting point and electrical conductivity of XY vs CH₄.", "answer": "XY has high m.p. and conducts in molten/aqueous state; CH₄ is covalent gas, non-conductor."},
            ]),
            make_case(c4, f"Mole Concept & Empirical Formula ({idx})", f"An organic compound contains C = 40%, H = 6.67%, O = 53.33% with vapour density {30 if p % 2 == 0 else 45} (Set {idx}).", [
                {"subId": "(i)", "marks": 4, "questionText": "Determine the empirical formula (C=12, H=1, O=16).", "answer": "Mole ratio C:H:O = 3.33 : 6.67 : 3.33 = 1:2:1 => CH₂O."},
                {"subId": "(ii)", "marks": 3, "questionText": "Calculate molecular mass from Vapour Density.", "answer": f"Molecular mass = 2 × VD = {60 if p % 2 == 0 else 90}."},
                {"subId": "(iii)", "marks": 3, "questionText": "Deduce the molecular formula.", "answer": f"Empirical mass = 30; n = {2 if p % 2 == 0 else 3} => {'C₂H₄O₂' if p % 2 == 0 else 'C₃H₆O₃'}."},
            ]),
            make_case(c5, f"Electrolysis & Electroplating ({idx})", f"An iron spoon is to be electroplated with silver using AgNO₃ + NaCN (sodium argento-cyanide) solution (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Name the cathode, anode, and reason for using Na[Ag(CN)₂].", "answer": "Cathode: Iron spoon; Anode: Pure silver block; complex cyanide gives slow, uniform, smooth deposit."},
                {"subId": "(ii)", "marks": 3, "questionText": "Write electrode reactions at cathode and anode.", "answer": "Cathode: Ag⁺ + e⁻ -> Ag; Anode: Ag -> Ag⁺ + e⁻."},
                {"subId": "(iii)", "marks": 4, "questionText": "Why is low DC current preferred over high current or AC?", "answer": "AC reverses polarity causing zero net plating; high DC causes rough, flaky deposit."},
            ]),
            make_case(c6, f"Metallurgy of Aluminium ({idx})", f"With reference to Baeyer's process and Hall-Héroult extraction of Aluminium from Bauxite (Set {idx}):", [
                {"subId": "(i)", "marks": 3, "questionText": "Why is Bauxite roasted/digested with hot conc. NaOH in Baeyer's process?", "answer": "Amphoteric Al₂O₃ dissolves as NaAlO₂ while Fe₂O₃/SiO₂ impurities are filtered off."},
                {"subId": "(ii)", "marks": 4, "questionText": "Write the cathode and anode reactions in Hall-Héroult cell.", "answer": "Cathode: 4Al³⁺ + 12e⁻ -> 4Al; Anode: 6O²⁻ -> 3O₂ + 12e⁻ (reacts with carbon anode forming CO/CO₂)."},
                {"subId": "(iii)", "marks": 3, "questionText": "Name the constituents and one use of Duralumin.", "answer": "Al (95%), Cu (4%), Mg, Mn; used in aircraft bodies due to lightness and strength."},
            ]),
            make_case(c7, f"Study of Compounds: HCl, NH3 & H2SO4 ({idx})", f"With reference to ICSE Study of Compounds (Set {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "Why is an inverted funnel arrangement used for absorbing HCl gas in water?", "answer": "Prevents back-suction into the generating flask and provides large surface area for absorption."},
                {"subId": "(ii)", "marks": 3, "questionText": "State the Fountain Experiment observation with NH₃ and red litmus.", "answer": "Blue fountain forms, proving high solubility and alkaline nature of NH₃."},
                {"subId": "(iii)", "marks": 4, "questionText": "Name the catalyst and temperature in the Contact Process for H₂SO₄.", "answer": "V₂O₅ (Vanadium pentoxide) at 450°C–500°C, 1–2 atm; SO₃ absorbed in conc. H₂SO₄ forming oleum (H₂S₂O₇)."},
            ]),
            make_case(c8, f"Organic Chemistry Reactions ({idx})", f"Answer the following organic chemistry questions on Ethanol, Ethanoic acid & Ethene (Set {idx}):", [
                {"subId": "(i)", "marks": 3, "questionText": "Write the equation for dehydration of Ethanol using conc. H₂SO₄ at 170°C.", "answer": "C₂H₅OH --(conc. H₂SO₄, 170°C)--> C₂H₄ + H₂O."},
                {"subId": "(ii)", "marks": 3, "questionText": "What is Esterification? Give the balanced equation between Ethanol and Ethanoic acid.", "answer": "CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (fruity-smelling ethyl ethanoate)."},
                {"subId": "(iii)", "marks": 4, "questionText": "Draw/describe structural isomers of Butane (C₄H₁₀).", "answer": "n-Butane (straight chain) and Isobutane / 2-methylpropane (branched chain)."},
            ]),
        ])
    write_bank_js("icse10ChemistryBank.js", "ICSE_10_CHEMISTRY_BANK", mcqs, vsa, cases)


def build_biology():
    b1 = "Basic Biology: Cell Cycle, Mitosis, Meiosis, Chromosomes & Genetics"
    b2 = "Plant Physiology: Absorption by Roots, Transpiration & Photosynthesis"
    b3 = "Chemical Coordination in Plants (Plant Hormones)"
    b4 = "Human Anatomy: Circulatory System & Excretory System"
    b5 = "Human Anatomy: Nervous System, Sense Organs & Endocrine System"
    b6 = "Human Reproductive System"
    b7 = "Population Growth, Human Evolution & Pollution Control"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        mcqs.extend([
            make_mcq(b1, f"[Set {idx}] During which phase of Mitosis do sister chromatids separate and move towards opposite poles?", ["Anaphase", "Metaphase", "Prophase", "Telophase"], "Anaphase", "Centromeres split in Anaphase and chromatids migrate to poles."),
            make_mcq(b1, f"[Set {idx}] What is the phenotypic ratio in the F₂ generation of a Mendelian monohybrid cross?", ["3 : 1", "1 : 2 : 1", "9 : 3 : 3 : 1", "1 : 1"], "3 : 1", "Monohybrid F₂ phenotypic ratio is 3 Dominant : 1 Recessive."),
            make_mcq(b1, f"[Set {idx}] Crossing over between non-sister chromatids of homologous chromosomes occurs in:", ["Meiosis (Prophase I)", "Mitosis (Metaphase)", "Mitosis (Anaphase)", "Interphase G1"], "Meiosis (Prophase I)", "Crossing over creates genetic variation during Pachytene of Prophase I."),
            make_mcq(b2, f"[Set {idx}] Which apparatus is used to measure the rate of water uptake during transpiration in a cut shoot?", ["Ganong's Potometer", "Barometer", "Hydrometer", "Sphygmomanometer"], "Ganong's Potometer", "Ganong's potometer tracks air bubble movement proportional to transpiration."),
            make_mcq(b2, f"[Set {idx}] In photosynthesis, where do the light-dependent reactions (photolysis of water) occur?", ["Thylakoids / Grana of chloroplast", "Stroma of chloroplast", "Mitochondrial matrix", "Cytoplasm"], "Thylakoids / Grana of chloroplast", "Chlorophyll in thylakoid membranes traps light; dark Calvin cycle occurs in stroma."),
            make_mcq(b2, f"[Set {idx}] Exudation of xylem sap droplets from leaf margins through hydathodes is termed:", ["Guttation", "Transpiration", "Bleeding", "Imbibition"], "Guttation", "Guttation happens in humid mornings due to high root pressure."),
            make_mcq(b3, f"[Set {idx}] Which gaseous plant hormone promotes fruit ripening and senescence?", ["Ethylene", "Auxin", "Gibberellin", "Cytokinin"], "Ethylene", "Ethylene is the gaseous ripening hormone; ABA inhibits growth."),
            make_mcq(b4, f"[Set {idx}] Which blood vessel carries oxygenated blood from the lungs to the left atrium?", ["Pulmonary vein", "Pulmonary artery", "Aorta", "Vena cava"], "Pulmonary vein", "Pulmonary veins are the only veins carrying oxygenated blood."),
            make_mcq(b4, f"[Set {idx}] Where does Ultrafiltration take place inside a nephron?", ["Malpighian capsule (Glomerulus + Bowman's capsule)", "Loop of Henle", "Collecting duct", "Distal convoluted tubule"], "Malpighian capsule (Glomerulus + Bowman's capsule)", "High hydrostatic pressure in glomerulus filters blood plasma into Bowman's capsule."),
            make_mcq(b5, f"[Set {idx}] Which hormone secreted by the adrenal medulla prepares the body for 'fight or flight'?", ["Adrenaline", "Insulin", "Thyroxine", "Glucagon"], "Adrenaline", "Adrenaline raises heart rate, blood pressure, and blood glucose."),
            make_mcq(b5, f"[Set {idx}] Which eye defect is corrected using a concave (diverging) lens?", ["Myopia (short-sightedness)", "Hypermetropia", "Presbyopia", "Astigmatism"], "Myopia (short-sightedness)", "Myopia focuses image in front of retina; concave lens diverges rays onto retina."),
            make_mcq(b5, f"[Set {idx}] Which part of the human ear maintains dynamic balance during rotation?", ["Semicircular canals", "Cochlea", "Tympanum", "Eustachian tube"], "Semicircular canals", "Semicircular canals detect rotational acceleration; cochlea handles hearing."),
            make_mcq(b6, f"[Set {idx}] Which cells in the testes secrete testosterone?", ["Leydig cells (Interstitial cells)", "Sertoli cells", "Follicle cells", "Goblet cells"], "Leydig cells (Interstitial cells)", "Leydig cells secrete male sex hormone testosterone."),
            make_mcq(b7, f"[Set {idx}] Which chemical pollutants are primarily responsible for ozone layer depletion?", ["Chlorofluorocarbons (CFCs)", "Carbon monoxide", "Methane", "Sulphur dioxide"], "Chlorofluorocarbons (CFCs)", "CFCs release chlorine radicals in stratosphere that destroy O₃."),
            make_mcq(b7, f"[Set {idx}] In Lamarck vs Darwin, 'Survival of the Fittest' (Natural Selection) was proposed by:", ["Charles Darwin", "Jean-Baptiste Lamarck", "Gregor Mendel", "Hugo de Vries"], "Charles Darwin", "Darwin published 'On the Origin of Species' (1859)."),
        ])
        vsa.extend([
            make_vsa(b2, f"[Set {idx}] Distinguish between Plasmolysis and Deplasmolysis.", "Plasmolysis: shrinkage of cytoplasm away from cell wall in hypertonic solution. Deplasmolysis: recovery of turgidity in hypotonic solution.", "Demonstrates semi-permeability of plasma membrane."),
            make_vsa(b4, f"[Set {idx}] State the exact cause of 'Lubb' and 'Dupp' heart sounds.", "Lubb: closure of AV valves (tricuspid & bicuspid) at ventricular systole start. Dupp: closure of semilunar valves at ventricular diastole start.", "Recorded via stethoscope."),
            make_vsa(b5, f"[Set {idx}] Distinguish between Simple (Inborn) Reflex and Conditioned Reflex with one example each.", "Simple reflex: unlearned, automatic (e.g. knee jerk / blinking). Conditioned reflex: acquired through practice (e.g. Pavlov's dog salivating to bell).", "Reflex arc: Receptor -> Sensory neuron -> Spinal cord -> Motor neuron -> Effector."),
        ])
        cases.extend([
            make_case(b1, f"Cell Division & Mendelian Genetics ({idx})", f"A tall pea plant (Tt) is crossed with a dwarf pea plant (tt) (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Draw/state the Punnett square and offspring genotypes.", "answer": "Gametes T, t × t -> 50% Tt (Tall) and 50% tt (Dwarf)."},
                {"subId": "(ii)", "marks": 3, "questionText": "Distinguish between Mitosis and Meiosis in chromosome number and site.", "answer": "Mitosis: diploid (2n -> 2n) in somatic cells; Meiosis: haploid (2n -> n) in gonads."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain X-linked inheritance using colour blindness or haemophilia.", "answer": "Recessive gene on X chromosome; males (XY) express trait from single affected X from carrier mother."},
            ]),
            make_case(b2, f"Transpiration & Photosynthesis ({idx})", f"A destarched potted plant is kept in sunlight with one leaf partially covered by black paper (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Why is the plant kept in the dark for 48 hours before the experiment?", "answer": "To destarch the leaves so any starch detected later is freshly synthesised."},
                {"subId": "(ii)", "marks": 3, "questionText": "Describe the iodine test result on the covered vs uncovered leaf portions.", "answer": "Uncovered part turns blue-black (starch present); covered part turns brown (no photosynthesis)."},
                {"subId": "(iii)", "marks": 4, "questionText": "State two adaptations in desert plants (xerophytes) to reduce transpiration.", "answer": "Leaves modified into spines, thick waxy cuticle, sunken stomata."},
            ]),
            make_case(b4, f"Circulatory & Excretory Systems ({idx})", f"Answer the following questions on Human Blood Circulation and Nephron function (Set {idx}):", [
                {"subId": "(i)", "marks": 3, "questionText": "Name the three types of blood cells and one function of each.", "answer": "RBCs (O₂ transport via haemoglobin), WBCs (phagocytosis/immunity), Platelets (blood clotting)."},
                {"subId": "(ii)", "marks": 3, "questionText": "Define Selective Reabsorption in the renal tubule.", "answer": "Useful glucose, amino acids, and most water are reabsorbed back into peritubular capillaries in PCT/Loop of Henle."},
                {"subId": "(iii)", "marks": 4, "questionText": "Why is human circulation called 'Double Circulation'?", "answer": "Blood passes twice through heart per cycle: Pulmonary circulation (heart-lungs) and Systemic circulation (heart-body)."},
            ]),
            make_case(b5, f"Nervous System, Eye & Endocrine Glands ({idx})", f"Answer the following on the Pituitary, Pancreas, and Human Eye (Set {idx}):", [
                {"subId": "(i)", "marks": 3, "questionText": "Why is the Pituitary called the 'Master Endocrine Gland'?", "answer": "Its trophic hormones (TSH, ACTH, FSH, LH) regulate other endocrine glands."},
                {"subId": "(ii)", "marks": 3, "questionText": "Compare Diabetes Mellitus and Diabetes Insipidus.", "answer": "Mellitus: Insulin deficiency (sugar in urine); Insipidus: ADH/Vasopressin deficiency (excess dilute urine)."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain accommodation of the eye for distant vs near objects.", "answer": "Near: ciliary muscles contract, suspensory ligaments slacken, lens becomes thicker/more convex; Distant: opposite."},
            ]),
            make_case(b6, f"Human Reproduction & Placenta ({idx})", f"With reference to the Human Reproductive System and Embryonic Development (Set {idx}):", [
                {"subId": "(i)", "marks": 3, "questionText": "State the site of fertilisation and implantation in humans.", "answer": "Fertilisation: Oviduct (Fallopian tube); Implantation: Uterine wall (endometrium)."},
                {"subId": "(ii)", "marks": 3, "questionText": "List three functions of the Placenta.", "answer": "Transfers O₂ and nutrients from mother to foetus, removes CO₂/urea, secretes progesterone."},
                {"subId": "(iii)", "marks": 4, "questionText": "Distinguish between Identical and Fraternal twins.", "answer": "Identical: 1 zygote splits (same sex, identical DNA); Fraternal: 2 separate ova fertilised by 2 sperms."},
            ]),
            make_case(b7, f"Population & Pollution Control ({idx})", f"With reference to Population Explosion and Environmental Pollution (Set {idx}):", [
                {"subId": "(i)", "marks": 3, "questionText": "State two surgical methods of contraception in males and females.", "answer": "Males: Vasectomy (cutting vas deferens); Females: Tubectomy (cutting/tying fallopian tubes)."},
                {"subId": "(ii)", "marks": 3, "questionText": "Explain Acid Rain and name its two main causative gases.", "answer": "SO₂ and NO₂ dissolve in rainwater forming H₂SO₄ and HNO₃, corroding marble and acidifying lakes."},
                {"subId": "(iii)", "marks": 4, "questionText": "What is Eutrophication and how does it harm aquatic life?", "answer": "Fertiliser runoff causes algal bloom; bacterial decay depletes dissolved oxygen (BOD rises), killing fish."},
            ]),
        ])
    write_bank_js("icse10BiologyBank.js", "ICSE_10_BIOLOGY_BANK", mcqs, vsa, cases)


if __name__ == "__main__":
    build_math()
    build_physics()
    build_chemistry()
    build_biology()
