"""
Section B Very Short Answer (VSA — 2 Marks each) Questions for CBSE Class 12 Chemistry (Code 043) — 215+ Items
Covers all 10 prescribed units with verified calculations, balanced equations, and step-marking rubrics.
"""

from .chem_helpers import (
    U_SOL, U_ELEC, U_KIN, U_DF, U_COORD,
    U_HALO, U_ALC, U_ALD, U_AMINE, U_BIO,
    subj_q,
)


def get_vsas():
    items = []
    rubric_2 = "1 mark for correct principle/formula/equation + 1 mark for accurate explanation/calculation."

    # ==========================================================
    # UNIT 1: SOLUTIONS (22 items)
    # ==========================================================
    sol_vsa = [
        ("State Henry's law. Write one important biological/industrial application of it.", "At constant temperature, the partial pressure of a gas in vapour phase (p) is proportional to its mole fraction (x) in solution: p = K_H x.", "1. Statement: p = K_H x.\n2. Application: Packaging carbonated soft drinks under high CO2 pressure (or scuba-diving gas mixtures diluted with He to prevent bends)."),
        ("Define an azeotrope. Give one example each of a minimum boiling azeotrope and a maximum boiling azeotrope.", "Azeotropes are binary liquid mixtures having the same composition in liquid and vapour phases and boiling at a constant temperature.", "Minimum boiling azeotrope: 95.5% ethanol + 4.5% water (positive deviation).\nMaximum boiling azeotrope: 68% HNO3 + 32% water (negative deviation)."),
        ("Why does a solution of phenol and aniline show negative deviation from Raoult's law?", "Stronger intermolecular hydrogen bonding forms between phenolic –OH and aniline's –NH2 group than in pure components.", "Because A–B hydrogen bonds are stronger than A–A and B–B interactions, escaping tendency decreases, lowering partial vapour pressures below Raoult's law predictions."),
        ("Define Van't Hoff factor (i). What is its value for (a) complete dissociation of Al2(SO4)3 and (b) complete dimerisation of benzoic acid in benzene?", "i = Normal molar mass / Observed molar mass (or Observed colligative property / Calculated colligative property).", "(a) Al2(SO4)3 → 2Al³⁺ + 3SO4²⁻ gives 5 ions, so i = 5.\n(b) Complete dimerisation halves particle count, so i = 0.5."),
        ("Calculate the molarity of 2.5 L of an aqueous solution containing 20 g of NaOH (M = 40 g mol⁻¹).", "0.20 M", "Moles of NaOH = 20 / 40 = 0.50 mol.\nVolume = 2.5 L.\nMolarity = 0.50 / 2.5 = 0.20 mol L⁻¹."),
        ("Why is osmotic pressure preferred over boiling point elevation for measuring the molar mass of polymers and proteins?", "1. Osmotic pressure is measured at room temperature (avoids protein denaturation). 2. Even dilute polymer solutions produce a large measurable osmotic pressure.", "Unlike ΔTb which is very small and requires heating, osmotic pressure (π = CRT) yields accurate results for high molar mass biomolecules at ambient temperature."),
        ("Define reverse osmosis. Mention its primary practical application.", "If pressure larger than osmotic pressure is applied on the solution side, pure solvent flows out of the solution through the semipermeable membrane.", "Application: Desalination of seawater to obtain potable water."),
        ("Calculate the boiling point of a solution prepared by dissolving 15 g of NaCl (M = 58.5 g mol⁻¹, assume 100% dissociation) in 250 g of water (Kb = 0.512 K kg mol⁻¹).", "374.20 K (101.05 °C)", "m = (15 / 58.5) / 0.250 = 1.026 mol kg⁻¹.\ni = 2 for complete NaCl dissociation.\nΔTb = 2 × 0.512 × 1.026 = 1.05 K.\nTb = 373.15 + 1.05 = 374.20 K."),
        ("Why do doctors advise patients with high blood pressure to take less common salt (NaCl)?", "Excess Na⁺ ions in blood increase osmotic pressure, causing water retention in tissues and raising blood pressure.", "Higher salt intake increases body fluid volume via osmosis, straining blood vessels (oedema/hypertension)."),
        ("What is meant by positive deviation from Raoult's law? Give one example and state the sign of ΔH_mix.", "When partial vapour pressures of components exceed Raoult's law values because A–B attractions are weaker than A–A and B–B.", "Example: Ethanol + acetone (or CS2 + acetone). ΔH_mix > 0 (endothermic mixing)."),
        ("Calculate the freezing point depression of a 0.2 m aqueous solution of K2SO4 assuming 100% dissociation (Kf = 1.86 K kg mol⁻¹).", "1.116 K", "K2SO4 → 2K⁺ + SO4²⁻ => i = 3.\nΔTf = i × Kf × m = 3 × 1.86 × 0.2 = 1.116 K."),
        ("Distinguish between molarity and molality. Which one is better for expressing concentration over a wide temperature range?", "Molarity (mol/L of solution) varies with temperature due to volume expansion; molality (mol/kg of solvent) is temperature-independent.", "Molality is preferred over wide temperature ranges because mass does not change with temperature."),
        ("Calculate the mole fraction of ethylene glycol (C2H6O2, M = 62 g mol⁻¹) in an aqueous solution containing 20% C2H6O2 by mass.", "0.068", "In 100 g solution: 20 g C2H6O2 (20/62 = 0.3226 mol) and 80 g H2O (80/18 = 4.444 mol).\nx_glycol = 0.3226 / (0.3226 + 4.444) = 0.068."),
        ("Why does adding ethylene glycol to water in car radiators prevent both winter freezing and summer boiling?", "As a non-volatile solute, ethylene glycol lowers the freezing point (ΔTf) and elevates the boiling point (ΔTb) of water.", "Both freezing point depression and boiling point elevation extend the liquid range of the coolant."),
        ("What are isotonic, hypertonic, and hypotonic solutions? Give one example of an isotonic solution used medically.", "Isotonic: same osmotic pressure; Hypertonic: higher π; Hypotonic: lower π.", "0.9% (w/v) aqueous NaCl (normal saline) is isotonic with human blood plasma."),
        ("If 1.0 g of a non-electrolyte dissolved in 50 g of benzene lowers the freezing point by 0.40 K (Kf = 5.12 K kg mol⁻¹), find the molar mass of the solute.", "256 g mol⁻¹", "M2 = (Kf × w2 × 1000) / (ΔTf × w1) = (5.12 × 1.0 × 1000) / (0.40 × 50) = 5120 / 20 = 256 g mol⁻¹."),
        ("Explain why a mixture of n-hexane and n-heptane behaves as an ideal solution.", "Both molecules have similar non-polar hydrocarbon structures and comparable intermolecular van der Waals forces.", "Thus A–B interactions equal A–A and B–B interactions, giving ΔH_mix = 0 and ΔV_mix = 0."),
        ("How many grams of KCl (M = 74.5 g mol⁻¹) should be dissolved in 1 kg of water to lower its freezing point to -3.72 °C? (Kf = 1.86 K kg mol⁻¹, assume 100% dissociation)", "74.5 g", "ΔTf = 3.72 K, i = 2.\n3.72 = 2 × 1.86 × m => m = 1.0 mol kg⁻¹.\nMass of KCl = 1.0 × 74.5 = 74.5 g."),
        ("State Raoult's law for a solution containing two volatile liquids A and B.", "For each volatile component, its partial vapour pressure is directly proportional to its mole fraction in the solution: p_A = p°_A x_A and p_B = p°_B x_B.", "Total vapour pressure P_total = p°_A x_A + p°_B x_B."),
        ("Why does the boiling point of water increase when common salt is added to it?", "Non-volatile Na⁺ and Cl⁻ ions lower the vapour pressure of water, so higher temperature is needed to reach atmospheric pressure.", "Hence ΔTb > 0 and water boils above 373.15 K."),
        ("Calculate the osmotic pressure of a 0.05 M urea solution at 300 K (R = 0.0821 L atm K⁻¹ mol⁻¹).", "1.23 atm", "π = C R T = 0.05 × 0.0821 × 300 = 1.2315 atm ≈ 1.23 atm."),
        ("Why do gaseous solubilities in liquids generally decrease with increasing temperature?", "Dissolution of most gases in liquids is an exothermic process (Gas + Liquid ⇌ Solution + Heat).", "By Le Chatelier's principle, raising temperature shifts equilibrium backward, decreasing gas solubility."),
    ]
    for t, a, s in sol_vsa:
        items.append(subj_q(t, U_SOL, a, s, rubric_2))

    # ==========================================================
    # UNIT 2: ELECTROCHEMISTRY (23 items)
    # ==========================================================
    elec_vsa = [
        ("State Kohlrausch's law of independent migration of ions. Write its mathematical expression for Al2(SO4)3.", "At infinite dilution, each ion makes a definite contribution to limiting molar conductivity irrespective of the co-ion.", "Λ°_m(Al2(SO4)3) = 2 λ°(Al³⁺) + 3 λ°(SO4²⁻)."),
        ("Why does the conductivity (κ) of an electrolyte solution decrease with dilution, whereas molar conductivity (Λ_m) increases?", "On dilution, the number of ions per unit volume decreases (so κ decreases), while total volume containing 1 mol electrolyte increases more than κ falls (so Λ_m = κV increases).", "1 mark for κ explanation + 1 mark for Λ_m explanation."),
        ("Write the anode, cathode, and overall cell reactions for a H2–O2 fuel cell.", "Anode: 2H2 + 4OH⁻ → 4H2O + 4e⁻; Cathode: O2 + 2H2O + 4e⁻ → 4OH⁻; Overall: 2H2 + O2 → 2H2O.", "Cleanly converts H2 and O2 to water with high efficiency."),
        ("Calculate E°_cell and ΔG° for: Mg(s) + 2Ag⁺(aq) → Mg²⁺(aq) + 2Ag(s), given E°(Mg²⁺/Mg) = -2.36 V, E°(Ag⁺/Ag) = +0.80 V.", "E°_cell = +3.16 V; ΔG° = -609.88 kJ mol⁻¹", "E°_cell = 0.80 - (-2.36) = +3.16 V.\nn = 2; ΔG° = -2 × 96500 × 3.16 = -609880 J mol⁻¹ = -609.88 kJ mol⁻¹."),
        ("How much charge in Faradays is required to deposit 40.5 g of Al from molten Al2O3? (Al = 27 g mol⁻¹)", "4.5 F", "Al³⁺ + 3e⁻ → Al (27 g requires 3 F).\nMoles of Al = 40.5 / 27 = 1.5 mol => Charge = 1.5 × 3 = 4.5 F."),
        ("Write the charging and discharging overall reactions of a lead storage battery.", "Discharging: Pb + PbO2 + 2H2SO4 → 2PbSO4 + 2H2O.\nCharging: 2PbSO4 + 2H2O → Pb + PbO2 + 2H2SO4.", "1 mark for discharging reaction + 1 mark for charging reaction."),
        ("Explain why a mercury cell gives a constant voltage of 1.35 V throughout its life.", "The overall reaction Zn(Hg) + HgO(s) → ZnO(s) + Hg(l) involves no ions in solution whose concentration can change during operation.", "Constant activities maintain constant EMF."),
        ("Calculate the Nernst potential of a Zn electrode dipped in 0.01 M ZnSO4 at 298 K (E°_Zn²⁺/Zn = -0.76 V).", "-0.819 V", "E = E° - (0.059/2) log10(1/[Zn²⁺]) = -0.76 - 0.0295 × log10(100) = -0.76 - 0.059 = -0.819 V."),
        ("What is sacrificial protection of iron? Give an example.", "Coating iron with a more active metal (more negative E°) so that the active metal oxidises preferentially even if the coating is scratched.", "Example: Galvanisation of iron with zinc (E°_Zn = -0.76 V < E°_Fe = -0.44 V)."),
        ("Calculate Λ°_m for NH4OH given Λ°_m(Ba(OH)2) = 523.2, Λ°_m(BaCl2) = 280.0, and Λ°_m(NH4Cl) = 129.8 S cm² mol⁻¹.", "251.4 S cm² mol⁻¹", "Λ°(NH4OH) = Λ°(NH4Cl) + (1/2)Λ°(Ba(OH)2) - (1/2)Λ°(BaCl2) = 129.8 + 261.6 - 140.0 = 251.4 S cm² mol⁻¹."),
        ("Predict the products of electrolysis of an aqueous solution of AgNO3 with silver electrodes.", "At cathode: Ag⁺ + e⁻ → Ag(s) deposits. At anode: Ag(s) → Ag⁺(aq) + e⁻ dissolves.", "Active silver anode oxidises preferentially over water."),
        ("Predict the products of electrolysis of dilute H2SO4 with platinum electrodes.", "At cathode: H2(g) is evolved (2H⁺ + 2e⁻ → H2). At anode: O2(g) is evolved (2H2O → O2 + 4H⁺ + 4e⁻).", "1 mark for cathode + 1 mark for anode reaction."),
        ("Define limiting molar conductivity (Λ°_m). How is it obtained graphically for strong electrolytes?", "Molar conductivity of an electrolyte as concentration approaches zero (infinite dilution).", "For strong electrolytes, Λ_m vs √c is linear (Λ_m = Λ°_m - A√c), so extrapolating to √c = 0 gives Λ°_m as the y-intercept."),
        ("Calculate the equilibrium constant K_c at 298 K for: Cu(s) + 2Ag⁺(aq) → Cu²⁺(aq) + 2Ag(s), given E°_cell = 0.46 V.", "K_c = 3.92 × 10¹⁵ (log K_c = 15.59)", "log10 K_c = (n E°_cell) / 0.059 = (2 × 0.46) / 0.059 = 15.59 => K_c = 10^15.59 ≈ 3.9 × 10¹⁵."),
        ("Why is it not possible to measure the potential of a single half-cell independently?", "Oxidation and reduction must occur simultaneously; only the potential difference between two half-cells can be measured.", "Hence a reference electrode like SHE (0.00 V) is paired with the test half-cell."),
        ("Define Faraday's second law of electrolysis.", "When the same quantity of electricity passes through different electrolytic solutions connected in series, the masses of substances deposited are proportional to their chemical equivalent weights.", "m1 / m2 = E1 / E2."),
        ("What current in amperes is needed to deposit 1.27 g of copper in 1930 seconds from CuSO4 solution? (Cu = 63.5 g mol⁻¹)", "2.0 A", "Moles of Cu = 1.27 / 63.5 = 0.02 mol => Charge Q = 0.02 × 2 × 96500 = 3860 C.\nI = Q / t = 3860 / 1930 = 2.0 A."),
        ("Write the cell representation for the reaction: Cr(s) + 3Fe³⁺(aq) → Cr³⁺(aq) + 3Fe²⁺(aq).", "Cr(s) | Cr³⁺(aq) || Fe³⁺(aq), Fe²⁺(aq) | Pt(s)", "Anode on left, salt bridge '||', inert Pt electrode on right for Fe³⁺/Fe²⁺ redox couple."),
        ("Give two advantages of fuel cells over conventional thermal power plants.", "1. High efficiency (~70% vs ~40% in thermal plants). 2. Pollution-free operation (H2–O2 fuel cell produces only water).", "1 mark per valid advantage."),
        ("Why does an aqueous solution of NaCl give H2 at the cathode instead of sodium metal during electrolysis?", "Standard reduction potential of water (-0.83 V) is much higher than that of Na⁺ (-2.71 V).", "Hence H2O is preferentially reduced to H2 gas."),
        ("Calculate the molar conductivity of 0.05 M KCl solution whose conductivity is 6.5 × 10⁻³ S cm⁻¹.", "130 S cm² mol⁻¹", "Λ_m = (κ × 1000) / M = (6.5×10⁻³ × 1000) / 0.05 = 6.5 / 0.05 = 130 S cm² mol⁻¹."),
        ("What is corrosion? Write the anodic and cathodic reactions for rusting of iron in presence of moist air.", "Slow electrochemical oxidation of metals by atmospheric gases and moisture.", "Anode: 2Fe(s) → 2Fe²⁺ + 4e⁻.\nCathode: O2(g) + 4H⁺ + 4e⁻ → 2H2O."),
        ("Can you store copper sulphate solution in a zinc pot? Justify using E° values (E°_Zn = -0.76 V, E°_Cu = +0.34 V).", "No, Zn will displace Cu from CuSO4 solution spontaneously.", "E°_cell = 0.34 - (-0.76) = +1.10 V > 0, so Zn + Cu²⁺ → Zn²⁺ + Cu occurs and corrodes the pot."),
    ]
    for t, a, s in elec_vsa:
        items.append(subj_q(t, U_ELEC, a, s, rubric_2))

    # ==========================================================
    # UNIT 3: CHEMICAL KINETICS (22 items)
    # ==========================================================
    kin_vsa = [
        ("Distinguish between order of a reaction and molecularity (give two differences).", "Order is experimental and can be 0 or fractional; molecularity is theoretical (elementary steps only) and always a positive integer (1, 2, or 3).", "1 mark per clear point of distinction."),
        ("Define pseudo first-order reaction with one balanced chemical example.", "A higher-order reaction that behaves as first-order when one reactant is present in large excess.", "Example: CH3COOC2H5 + H2O --(H⁺)--> CH3COOH + C2H5OH (Rate = k'[CH3COOC2H5])."),
        ("A first-order reaction takes 40 minutes for 30% decomposition. Calculate its rate constant k (given log10(10/7) = 0.1549).", "8.92 × 10⁻³ min⁻¹", "k = (2.303 / 40) × log10(100 / 70) = 0.057575 × 0.1549 = 8.92 × 10⁻³ min⁻¹."),
        ("Show that for a first-order reaction, the time required for 99.9% completion is 10 times its half-life.", "t_99.9% = (2.303/k)log10(1000) = 3(2.303/k); t_50% = (2.303/k)log10(2) = 0.3010(2.303/k); ratio = 3 / 0.3010 ≈ 10.", "1 mark for both expressions + 1 mark for ratio derivation."),
        ("Write the rate constant units for (a) zero-order reaction and (b) second-order reaction.", "(a) mol L⁻¹ s⁻¹  (b) L mol⁻¹ s⁻¹", "General formula: (mol L⁻¹)^(1-n) s⁻¹."),
        ("Define activation energy (Ea). How does a catalyst affect Ea and ΔH of a reaction?", "Minimum extra kinetic energy reactant molecules must acquire to cross the potential energy barrier.", "A catalyst lowers Ea by providing an alternate pathway, while ΔH remains completely unchanged."),
        ("For a reaction 2A + B → C, the rate law is Rate = k[A][B]². How will the rate change if [A] is doubled and [B] is halved?", "Rate becomes 1/2 (0.5 times) the initial rate.", "New rate = k(2[A])([B]/2)² = k × 2 × (1/4) [A][B]² = 0.5 × Initial rate."),
        ("A first-order reaction has rate constant k = 1.15 × 10⁻³ s⁻¹. How long will 5 g of this reactant take to reduce to 3 g? (log10(5/3) = 0.2219)", "444.4 s", "t = (2.303 / 1.15×10⁻³) × log10(5/3) = 2002.6 × 0.2219 = 444.4 s."),
        ("Write the integrated rate equation and half-life expression for a zero-order reaction.", "k = ([R]0 - [R]) / t;  t_1/2 = [R]0 / (2k).", "1 mark for integrated law + 1 mark for half-life."),
        ("Explain why bimolecular collisions between molecules having kinetic energy >= Ea sometimes fail to form products.", "Molecules must also collide in a proper spatial orientation (steric factor P).", "Improper orientation prevents bond breaking and bond making even when energy is sufficient."),
        ("For 2NO(g) + O2(g) → 2NO2(g), write the differential rate expression in terms of disappearance of NO, O2 and appearance of NO2.", "Rate = -1/2 d[NO]/dt = -d[O2]/dt = +1/2 d[NO2]/dt.", "1 mark for signs + 1 mark for stoichiometric reciprocals."),
        ("What is the slope and intercept of a plot of ln k versus 1/T according to the Arrhenius equation?", "Slope = -Ea / R;  y-intercept = ln A.", "From ln k = ln A - (Ea/R)(1/T)."),
        ("Identify the order of a reaction if its half-life is (a) independent of [R]0 and (b) directly proportional to [R]0.", "(a) First order  (b) Zero order", "1 mark each."),
        ("Define threshold energy. How is it related to activation energy?", "Total minimum energy colliding molecules must possess for an effective collision.", "Threshold energy = Average energy of reactants + Activation energy (Ea)."),
        ("If the half-life of a first-order reaction is 69.3 s, calculate the time required for 75% completion.", "138.6 s", "75% completion corresponds to 2 half-lives = 2 × 69.3 = 138.6 s."),
        ("Give two examples of zero-order reactions.", "1. Decomposition of NH3 on hot Pt surface at high pressure. 2. Thermal decomposition of HI on gold surface.", "1 mark per valid example."),
        ("Explain the effect of temperature on the rate constant using Maxwell–Boltzmann energy distribution.", "Raising temperature shifts the distribution curve right and broadens it, nearly doubling the fraction of molecules with energy >= Ea.", "More effective collisions per unit time increase k exponentially."),
        ("For a reaction R → P, [R] changes from 0.03 M to 0.02 M in 25 minutes. Calculate the average rate in mol L⁻¹ s⁻¹.", "6.67 × 10⁻⁶ mol L⁻¹ s⁻¹", "Rate = (0.03 - 0.02) / (25 × 60 s) = 0.01 / 1500 = 6.67 × 10⁻⁶ mol L⁻¹ s⁻¹."),
        ("Why is molecularity greater than 3 extremely rare for an elementary reaction?", "Simultaneous collision of more than three molecules in proper orientation has negligible probability.", "Complex reactions therefore proceed via sequential uni- or bimolecular elementary steps."),
        ("The rate of a reaction quadruples when temperature changes from 293 K to 313 K. Calculate log10(k2/k1) and state the formula used to find Ea.", "log10(k2/k1) = log10(4) = 0.6021; formula: log10(k2/k1) = (Ea / 2.303R) [(T2 - T1)/(T1 T2)].", "1 mark for log value + 1 mark for Arrhenius two-temperature equation."),
        ("How does a plot of [R] vs t differ for a zero-order reaction compared to a first-order reaction?", "Zero-order gives a straight line with slope -k; first-order gives an exponential decay curve.", "1 mark each."),
        ("What is the order of a reaction whose rate constant is 3.0 × 10⁻⁴ L mol⁻¹ s⁻¹? Justify.", "Second order, because the unit of k is L mol⁻¹ s⁻¹.", "Unit (mol L⁻¹)^(1-n) s⁻¹ matches n = 2."),
    ]
    for t, a, s in kin_vsa:
        items.append(subj_q(t, U_KIN, a, s, rubric_2))

    # ==========================================================
    # UNIT 4: d- AND f-BLOCK ELEMENTS (21 items)
    # ==========================================================
    df_vsa = [
        ("Write the electronic configurations of Cr (Z = 24) and Cu (Z = 29). Give the reason for their anomaly.", "Cr: [Ar] 3d⁵ 4s¹; Cu: [Ar] 3d¹⁰ 4s¹.", "Half-filled (3d⁵) and completely filled (3d¹⁰) d-subshells possess extra stability due to symmetry and high exchange energy."),
        ("Why do transition metals exhibit variable oxidation states?", "Because (n-1)d and ns orbitals have very similar energies, allowing electrons from both subshells to participate in bonding.", "1 mark for energy similarity + 1 mark for electron participation."),
        ("Calculate the spin-only magnetic moment of M²⁺(aq) ion if Z = 27 (Cobalt).", "3.87 BM", "Co (Z = 27): [Ar] 3d⁷ 4s² => Co²⁺: 3d⁷ (3 unpaired electrons, n = 3).\nμ = √(3 × 5) = √15 = 3.87 BM."),
        ("Why are Zn, Cd, and Hg soft and low-melting compared to other transition metals?", "They have completely filled d¹⁰ configurations and no unpaired d-electrons for strong interatomic metallic bonding.", "Only weak s-electron metallic bonds exist."),
        ("Why is E°(Cu²⁺/Cu) = +0.34 V positive, unlike other 3d metals?", "High enthalpy of atomisation and high first + second ionisation enthalpies of Cu are not compensated by its hydration enthalpy.", "Hence Cu does not liberate H2 from dilute acids."),
        ("Complete and balance the ionic equation: MnO4⁻ + Fe²⁺ + H⁺ → ?", "MnO4⁻ + 5Fe²⁺ + 8H⁺ → Mn²⁺ + 5Fe³⁺ + 4H2O", "Mn(+7) gains 5e⁻ to Mn²⁺; 5 Fe²⁺ lose 5e⁻ to 5 Fe³⁺."),
        ("Complete and balance: Cr2O7²⁻ + I⁻ + H⁺ → ?", "Cr2O7²⁻ + 6I⁻ + 14H⁺ → 2Cr³⁺ + 3I2 + 7H2O", "Cr2O7²⁻ gains 6e⁻ to 2Cr³⁺; 6 I⁻ oxidise to 3 I2."),
        ("What is lanthanoid contraction? State one major consequence of it.", "Steady decrease in atomic and ionic radii from La to Lu due to poor shielding of nuclear charge by 4f electrons.", "Consequence: 4d and 5d elements of the same group (e.g., Zr and Hf) have almost identical radii and similar properties."),
        ("Why do transition elements form a large number of complex compounds?", "1. Small size and high nuclear charge of metal ions. 2. Availability of vacant d-orbitals to accept ligand electron pairs.", "1 mark per reason."),
        ("Explain why Cu⁺ salts are white and unstable in aqueous solution while Cu²⁺ salts are blue and stable.", "Cu⁺ (3d¹⁰) has no d–d transition and disproportionates (2Cu⁺ → Cu²⁺ + Cu) because Cu²⁺ has much higher hydration enthalpy; Cu²⁺ (3d⁹) undergoes d–d transition.", "1 mark for disproportionation/hydration + 1 mark for colour."),
        ("Why is orange Cr2O7²⁻ converted to yellow CrO4²⁻ on adding alkali? Write the balanced ionic equation.", "Cr2O7²⁻ + 2OH⁻ ⇌ 2CrO4²⁻ + H2O", "In alkaline medium equilibrium shifts toward yellow tetrahedral chromate ion."),
        ("Compare lanthanoids and actinoids on any two points (oxidation states and reactivity/radioactivity).", "1. Lanthanoids show mainly +3 (rarely +2/+4), whereas actinoids show +3 to +7 due to comparable 5f, 6d, 7s energies. 2. Actinoids are all radioactive (except Th/U long-lived); lanthanoids are non-radioactive except Pm.", "1 mark per point."),
        ("Why do transition metals form interstitial compounds? Give one property of such compounds.", "Small atoms like H, C, or N get trapped inside crystal lattice voids of transition metals.", "Property: Very high melting points, extreme hardness, while retaining metallic conductivity."),
        ("Explain why Mn²⁺ is much more resistant to oxidation than Fe²⁺.", "Mn²⁺ has stable half-filled 3d⁵ configuration; oxidising it to Mn³⁺ (3d⁴) disrupts this stability, whereas Fe²⁺ (3d⁶) oxidises easily to stable 3d⁵ (Fe³⁺).", "1 mark for Mn²⁺ stability + 1 mark for Fe³⁺ stability."),
        ("Draw the structures of chromate (CrO4²⁻) and dichromate (Cr2O7²⁻) ions.", "CrO4²⁻ is tetrahedral; Cr2O7²⁻ consists of two CrO4 tetrahedra sharing one oxygen atom (Cr–O–Cr angle 126°).", "1 mark per structure description."),
        ("Why is TiCl4 colourless while TiCl3 is coloured?", "Ti⁴⁺ in TiCl4 is 3d⁰ (no d-electron for d–d transition); Ti³⁺ in TiCl3 is 3d¹ and undergoes d–d transition.", "1 mark each."),
        ("Why is Ce⁴⁺ used as an analytical oxidising agent while Eu²⁺ acts as a reducing agent?", "Both tend to convert into the most stable +3 lanthanoid oxidation state (Ce⁴⁺ + e⁻ → Ce³⁺; Eu²⁺ → Eu³⁺ + e⁻).", "1 mark each."),
        ("Write the balanced equation for oxidation of thiosulphate (S2O3²⁻) by KMnO4 in neutral/faintly alkaline medium.", "8MnO4⁻ + 3S2O3²⁻ + H2O → 8MnO2 + 6SO4²⁻ + 2OH⁻", "MnO4⁻ reduces to MnO2 and S2O3²⁻ oxidises to SO4²⁻."),
        ("Why do actinoids show greater tendency for complex formation than lanthanoids?", "Actinoid ions have smaller size/higher charge density and 5f/6d orbitals are more available for bonding.", "Hence actinoids form stronger complexes."),
        ("Which is a stronger reducing agent: Cr²⁺ or Fe²⁺? Give reason.", "Cr²⁺ is a stronger reducing agent.", "Cr²⁺ (3d⁴) oxidises to Cr³⁺ (3d³), which has a stable half-filled t2g³ configuration in aqueous solution."),
        ("Account for the fact that the highest oxidation state of a transition metal is shown only in oxides and fluorides (e.g., Mn2O7, VF5).", "Oxygen and fluorine have small size and highest electronegativity, enabling them to oxidise metals to their highest states (and O forms multiple pπ–dπ bonds).", "1 mark for electronegativity/size + 1 mark for multiple bonding of O."),
    ]
    for t, a, s in df_vsa:
        items.append(subj_q(t, U_DF, a, s, rubric_2))

    # ==========================================================
    # UNIT 5: COORDINATION COMPOUNDS (22 items)
    # ==========================================================
    coord_vsa = [
        ("Write the IUPAC names of: (a) [Co(NH3)5Cl]Cl2  (b) K2[Zn(OH)4]", "(a) Pentaamminechloridocobalt(III) chloride\n(b) Potassium tetrahydroxidozincate(II)", "1 mark per correct IUPAC name."),
        ("Write the formulas for: (a) Potassium trioxalatoaluminate(III)  (b) Tetraammineaquachloridocobalt(III) chloride", "(a) K3[Al(C2O4)3]\n(b) [Co(NH3)4(H2O)Cl]Cl2", "1 mark per correct formula."),
        ("Explain why [Ni(CN)4]²⁻ is square planar and diamagnetic whereas [NiCl4]²⁻ is tetrahedral and paramagnetic.", "In [Ni(CN)4]²⁻, strong-field CN⁻ pairs 3d⁸ electrons giving dsp² square planar (n = 0). In [NiCl4]²⁻, weak-field Cl⁻ leaves 2 unpaired electrons giving sp³ tetrahedral.", "1 mark for hybridisation/geometry + 1 mark for magnetic property."),
        ("What is an ambidentate ligand? Give two examples.", "A unidentate ligand capable of coordinating through two different donor atoms (one at a time).", "Examples: NO2⁻ (via N or O), SCN⁻ (via S or N)."),
        ("Draw the geometrical isomers of [Pt(NH3)2Cl2]. Which isomer is used in cancer treatment?", "cis-[Pt(NH3)2Cl2] (same ligands adjacent at 90°) and trans-[Pt(NH3)2Cl2] (same ligands opposite at 180°).", "cis-platin (cis-isomer) is used in chemotherapy."),
        ("Draw the optical isomers (enantiomers) of cis-[Co(en)2Cl2]⁺. Why is the trans isomer optically inactive?", "cis-[Co(en)2Cl2]⁺ forms a non-superimposable d/l mirror-image pair; trans-[Co(en)2Cl2]⁺ has a plane of symmetry.", "1 mark for cis chirality + 1 mark for trans symmetry."),
        ("Using crystal field theory, write the electronic configuration of d⁵ ion in an octahedral field when (a) Δo < P and (b) Δo > P.", "(a) Δo < P (weak field): t2g³ eg² (5 unpaired e⁻)\n(b) Δo > P (strong field): t2g⁵ eg⁰ (1 unpaired e⁻)", "1 mark each."),
        ("Define chelate effect. Why is [Co(en)3]³⁺ much more stable than [Co(NH3)6]³⁺?", "Enhanced thermodynamic stability of complexes containing chelate rings formed by polydentate ligands.", "Replacing 6 NH3 by 3 'en' ligands increases total particle count in solution (ΔS > 0, ΔG more negative)."),
        ("Explain the synergic bonding in metal carbonyls such as [Ni(CO)4].", "1. σ-bond: donation of lone pair from C of CO into vacant metal orbital. 2. π-bond: back-donation from filled metal d-orbital into empty π* orbital of CO.", "Synergic interaction strengthens the M–C bond."),
        ("How many ions are produced from [Pt(NH3)6]Cl4 in aqueous solution? How many moles of AgCl precipitate with excess AgNO3?", "5 ions ([Pt(NH3)6]⁴⁺ + 4Cl⁻); 4 moles of AgCl precipitate.", "1 mark each."),
        ("Give an example each of (a) ionisation isomerism and (b) linkage isomerism.", "(a) [Co(NH3)5SO4]Br and [Co(NH3)5Br]SO4\n(b) [Co(NH3)5(NO2)]Cl2 and [Co(NH3)5(ONO)]Cl2", "1 mark per valid pair."),
        ("Why is [Fe(H2O)6]³⁺ strongly paramagnetic (5.92 BM) whereas [Fe(CN)6]³⁻ is weakly paramagnetic (1.73 BM)?", "Weak-field H2O leaves Fe³⁺ (3d⁵) high-spin (t2g³ eg², n = 5); strong-field CN⁻ pairs electrons to low-spin (t2g⁵ eg⁰, n = 1).", "1 mark each."),
        ("Arrange the following complexes in increasing order of conductivity in aqueous solution: [Co(NH3)3Cl3], [Co(NH3)6]Cl3, [Co(NH3)5Cl]Cl2, [Co(NH3)4Cl2]Cl.", "[Co(NH3)3Cl3] (0 ions) < [Co(NH3)4Cl2]Cl (2 ions) < [Co(NH3)5Cl]Cl2 (3 ions) < [Co(NH3)6]Cl3 (4 ions).", "Higher number of ions gives higher molar conductivity."),
        ("Why are tetrahedral complexes generally high-spin?", "Tetrahedral splitting Δt = (4/9) Δo is always smaller than pairing energy P, so electrons prefer entering higher t2 orbitals rather than pairing.", "1 mark for Δt = 4/9 Δo + 1 mark for Δt < P."),
        ("Distinguish between a double salt (e.g., Mohr's salt) and a coordination complex (e.g., K4[Fe(CN)6]).", "Double salts dissociate completely into simple ions in water; complex ions like [Fe(CN)6]⁴⁻ retain their identity in solution.", "1 mark each."),
        ("Write the hybridisation and magnetic character of [CoF6]³⁻ and [Co(NH3)6]³⁺.", "[CoF6]³⁻: sp³d², paramagnetic (n = 4); [Co(NH3)6]³⁺: d²sp³, diamagnetic (n = 0).", "1 mark per complex."),
        ("What are homoleptic and heteroleptic complexes? Give one example of each.", "Homoleptic: central metal bound to only one kind of ligand (e.g., [Co(NH3)6]³⁺). Heteroleptic: bound to more than one kind (e.g., [Co(NH3)4Cl2]⁺).", "1 mark each."),
        ("Why is [Ti(H2O)6]³⁺ coloured, and what happens to its colour when heated to remove water?", "Ti³⁺ (3d¹) absorbs visible light for t2g → eg transition (violet). Heating removes H2O ligands, removing d-splitting and making it colourless.", "1 mark each."),
        ("Determine the oxidation number and coordination number of Fe in K3[Fe(C2O4)3].", "Oxidation number of Fe = +3; Coordination number = 6.", "1 mark each."),
        ("Draw the facial (fac) and meridional (mer) isomers of [Co(NH3)3(NO2)3].", "fac: three identical ligands occupy one triangular face of the octahedron; mer: three identical ligands lie on the same meridian (two trans to each other).", "1 mark per isomer."),
        ("Calculate the CFSE (in terms of Δo) for a d⁴ ion in (a) weak octahedral field and (b) strong octahedral field.", "(a) t2g³ eg¹: 3(-0.4Δo) + 1(+0.6Δo) = -0.6 Δo\n(b) t2g⁴ eg⁰: 4(-0.4Δo) = -1.6 Δo (+ P).", "1 mark each."),
        ("Name two biological coordination compounds and identify the metal ion in each.", "1. Chlorophyll — Magnesium (Mg²⁺)\n2. Haemoglobin — Iron (Fe²⁺) (or Vitamin B12 — Cobalt).", "1 mark each."),
    ]
    for t, a, s in coord_vsa:
        items.append(subj_q(t, U_COORD, a, s, rubric_2))

    # ==========================================================
    # UNIT 6: HALOALKANES AND HALOARENES (21 items)
    # ==========================================================
    halo_vsa = [
        ("Arrange the following in increasing order of reactivity towards SN2 displacement: 2-bromo-2-methylbutane, 1-bromopentane, 2-bromopentane.", "2-bromo-2-methylbutane (3°) < 2-bromopentane (2°) < 1-bromopentane (1°)", "SN2 rate decreases with increasing steric hindrance at the α-carbon."),
        ("Why is aryl halide (chlorobenzene) extremely unreactive towards nucleophilic substitution compared to ethyl chloride?", "1. Resonance gives partial double-bond character to C–Cl. 2. sp² carbon is more electronegative and holds electrons tightly. 3. Unstable phenyl cation.", "1 mark per valid reason (any two)."),
        ("Write the chemical equation for: (a) Finkelstein reaction  (b) Swarts reaction.", "(a) R–Cl + NaI --(dry acetone)--> R–I + NaCl↓\n(b) CH3Br + AgF → CH3F + AgBr", "1 mark per balanced equation."),
        ("How will you convert: (a) Propene to 1-bromopropane  (b) Ethanol to chloroethane cleanly?", "(a) CH3CH=CH2 + HBr --(benzoyl peroxide)--> CH3CH2CH2Br\n(b) CH3CH2OH + SOCl2 --(pyridine)--> CH3CH2Cl + SO2↑ + HCl↑", "1 mark each."),
        ("Explain why treatment of haloalkanes with KCN gives alkyl cyanides, whereas AgCN gives alkyl isocyanides.", "KCN is ionic so CN⁻ attacks via more nucleophilic carbon; AgCN is covalent so only the nitrogen lone pair is free to attack.", "1 mark for ionic KCN + 1 mark for covalent AgCN."),
        ("What are ambident nucleophiles? Give two examples.", "Nucleophiles possessing two nucleophilic centres through which they can attack.", "Examples: CN⁻ (C and N) and NO2⁻ (N and O)."),
        ("Why does p-dichlorobenzene have a higher melting point than o- and m-dichlorobenzene?", "Symmetrical para-isomer packs more closely and efficiently in the crystal lattice, requiring more thermal energy to melt.", "1 mark for symmetry + 1 mark for lattice packing."),
        ("Predict the major product when 2-bromobutane is heated with alcoholic KOH. Name the rule applied.", "But-2-ene (CH3CH=CHCH3) as major product; Zaitsev (Saytzeff) rule.", "1 mark for product + 1 mark for rule."),
        ("Distinguish chemically between chlorobenzene and benzyl chloride.", "Boil with aq. KOH followed by acidification (HNO3) and AgNO3: benzyl chloride gives white AgCl precipitate; chlorobenzene does not.", "Benzyl chloride undergoes facile hydrolysis via stable benzyl carbocation."),
        ("Explain why chloroform is stored in dark brown bottles filled up to the brim.", "In presence of light and air, CHCl3 oxidises to poisonous phosgene (COCl2): 2CHCl3 + O2 --(hν)--> 2COCl2 + 2HCl.", "1 mark for explanation + 1 mark for balanced equation."),
        ("Define (a) enantiomers and (b) racemic mixture.", "(a) Non-superimposable mirror-image stereoisomers. (b) Equimolar mixture of d- and l-enantiomers (optically inactive due to external compensation).", "1 mark each."),
        ("Write the Wurtz–Fittig reaction with a balanced equation.", "C6H5Br + CH3Br + 2Na --(dry ether)--> C6H5CH3 (toluene) + 2NaBr", "Coupling of aryl halide and alkyl halide with Na in dry ether."),
        ("Why is allyl chloride (CH2=CH–CH2Cl) more reactive than n-propyl chloride towards SN1 hydrolysis?", "Allyl chloride forms a resonance-stabilised allylic carbocation (CH2=CH–CH2⁺ ↔ ⁺CH2–CH=CH2).", "Resonance stabilisation lowers activation energy."),
        ("Explain why Grignard reagents must be prepared under strictly anhydrous conditions.", "R–MgX reacts vigorously with traces of water or protic solvents to yield alkanes: R–MgX + H2O → R–H + Mg(OH)X.", "1 mark for explanation + 1 mark for equation."),
        ("Which isomer in each pair has higher boiling point? (a) 1-bromobutane vs 2-methyl-2-bromopropane  (b) CH3Cl vs CH3I", "(a) 1-bromobutane (larger surface area, less branching)\n(b) CH3I (higher molar mass and greater polarisability).", "1 mark each."),
        ("What happens when chlorobenzene is heated with aqueous NaOH at 623 K and 300 atm followed by acidification?", "Phenol is formed (Dow's process): C6H5Cl + NaOH → C6H5ONa --(H⁺)--> C6H5OH.", "1 mark for conditions/intermediate + 1 mark for product."),
        ("How will you convert aniline to iodobenzene?", "1. Aniline + NaNO2 + HCl (273–278 K) → C6H5N2⁺Cl⁻.\n2. C6H5N2⁺Cl⁻ + KI(aq) → C6H5I + N2 + KCl.", "1 mark per step."),
        ("Give the IUPAC name of: (a) CH2=CH–CH2Br  (b) (CCl3)3CCl (Wait: simpler: CH3–CH(Cl)–CH(Br)–CH3).", "(a) 3-bromoprop-1-ene\n(b) 2-bromo-3-chlorobutane", "1 mark per IUPAC name."),
        ("Why is sulphuric acid NOT used during the reaction of alcohols with KI to prepare alkyl iodides?", "H2SO4 oxidises HI formed in situ into I2, lowering alkyl iodide yield.", "Non-oxidising H3PO4 is used instead."),
        ("Explain why (±)-butan-2-ol is optically inactive despite having a chiral carbon.", "It is an equimolar racemic mixture of (+)-butan-2-ol and (-)-butan-2-ol whose optical rotations cancel externally.", "1 mark for racemic mixture + 1 mark for external compensation."),
        ("Write the structure of the major product in: CH3CH2CH(Br)CH3 + aq. NaOH → ?", "Butan-2-ol (CH3CH2CH(OH)CH3) via nucleophilic substitution.", "Aqueous alkali favours substitution over elimination."),
    ]
    for t, a, s in halo_vsa:
        items.append(subj_q(t, U_HALO, a, s, rubric_2))

    # ==========================================================
    # UNIT 7: ALCOHOLS, PHENOLS AND ETHERS (21 items)
    # ==========================================================
    alc_vsa = [
        ("Explain why phenol is more acidic than ethanol.", "Phenoxide ion is resonance-stabilised over the benzene ring, whereas ethoxide ion has localised negative charge intensified by +I ethyl group.", "1 mark for phenoxide resonance + 1 mark for ethoxide destabilisation."),
        ("How can you distinguish chemically between propan-1-ol and 2-methylpropan-2-ol using Lucas reagent?", "Add conc. HCl + anhydrous ZnCl2: 2-methylpropan-2-ol (3°) gives immediate turbidity; propan-1-ol (1°) gives no turbidity at room temperature.", "1 mark per observation."),
        ("Write the balanced chemical equation for (a) Kolbe's reaction and (b) Reimer–Tiemann reaction of phenol.", "(a) C6H5OH + NaOH → C6H5ONa --(CO2, H⁺)--> 2-hydroxybenzoic acid (salicylic acid).\n(b) C6H5OH + CHCl3 + 3NaOH → salicylaldehyde (via intermediate) + 3NaCl + 2H2O.", "1 mark per reaction."),
        ("Why does o-nitrophenol have a lower boiling point (and steam volatility) than p-nitrophenol?", "o-Nitrophenol has intramolecular H-bonding (discrete molecules), whereas p-nitrophenol has intermolecular H-bonding associating molecules.", "1 mark each."),
        ("What happens when anisole (C6H5OCH3) is heated with concentrated HI? Explain why iodobenzene is not formed.", "Products: Phenol (C6H5OH) and iodomethane (CH3I). C_aryl–O bond has partial double-bond character and resists cleavage, so I⁻ attacks CH3.", "1 mark for products + 1 mark for explanation."),
        ("How will you prepare tert-butyl methyl ether by Williamson synthesis? Why cannot tert-butyl bromide and sodium methoxide be used?", "Use (CH3)3C–ONa + CH3Br → (CH3)3C–O–CH3 + NaBr. Using (CH3)3CBr + CH3ONa gives 2-methylpropene via E2 elimination instead of ether.", "1 mark for correct reactants + 1 mark for elimination reason."),
        ("Convert propene to propan-1-ol using hydroboration–oxidation.", "CH3CH=CH2 --(1. BH3/THF, 2. H2O2/OH⁻)--> CH3CH2CH2OH.", "Anti-Markovnikov syn-hydration."),
        ("What happens when ethanol is heated with conc. H2SO4 at (a) 413 K and (b) 443 K?", "(a) At 413 K: Ethoxyethane (C2H5OC2H5)\n(b) At 443 K: Ethene (CH2=CH2)", "1 mark per temperature product."),
        ("Arrange in increasing order of acid strength: p-nitrophenol, phenol, p-cresol. Give reason.", "p-cresol < phenol < p-nitrophenol", "–CH3 (+I) destabilises phenoxide (weakest acid); –NO2 (–M, –I) stabilises phenoxide (strongest acid)."),
        ("How is phenol prepared from cumene (isopropylbenzene)? Write equations.", "Cumene + O2 → Cumene hydroperoxide --(H3O⁺)--> Phenol + Propanone (acetone).", "1 mark for oxidation step + 1 mark for acidic cleavage."),
        ("Give a chemical test to distinguish between phenol and benzoic acid.", "1. NaHCO3 test: benzoic acid gives brisk effervescence of CO2; phenol does not. (Or neutral FeCl3: phenol gives violet colour).", "1 mark for reagent + 1 mark for observations."),
        ("Why is the C–O–C bond angle in methoxymethane (111.7°) greater than the tetrahedral angle (109.5°)?", "Steric repulsion between the two bulky –CH3 groups outweighs lone-pair repulsion on oxygen.", "1 mark for steric repulsion + 1 mark for bond angle widening."),
        ("Write the products obtained when vapours of (a) propan-1-ol and (b) 2-methylpropan-2-ol are passed over heated Cu at 573 K.", "(a) Propanal (dehydrogenation)\n(b) 2-methylpropene (dehydration)", "1 mark each."),
        ("Explain why alcohols have much higher boiling points than ethers and hydrocarbons of comparable molar mass.", "Alcohols form strong intermolecular hydrogen bonds between –OH groups, which are absent in ethers and alkanes.", "Extra energy is needed to break H-bonds."),
        ("Write the IUPAC name of: (a) (CH3)3C–OH  (b) C6H5–O–CH2CH3", "(a) 2-methylpropan-2-ol\n(b) Ethoxybenzene", "1 mark each."),
        ("How will you convert salicylic acid into aspirin?", "Treat salicylic acid with acetic anhydride ((CH3CO)2O) in presence of a few drops of conc. H2SO4/H⁺ to get acetylsalicylic acid (aspirin) + CH3COOH.", "1 mark for reagent + 1 mark for equation/product."),
        ("Predict the products when phenol is treated with (a) Br2 in water and (b) Br2 in CS2 at 273 K.", "(a) 2,4,6-tribromophenol (white ppt)\n(b) p-bromophenol (major) + o-bromophenol", "1 mark each."),
        ("Why are lower alcohols soluble in water in all proportions while higher alcohols are insoluble?", "Lower alcohols form H-bonds with water; as alkyl chain length increases, the hydrophobic hydrocarbon part dominates and prevents dissolution.", "1 mark each."),
        ("Convert ethanal to propan-2-ol using a Grignard reagent.", "CH3CHO + CH3MgBr --(dry ether)--> (CH3)2CHOMgBr --(H3O⁺)--> CH3CH(OH)CH3.", "1 mark for Grignard addition + 1 mark for hydrolysis."),
        ("What happens when tert-butyl methyl ether is heated with 1 mole of HI?", "It yields tert-butyl iodide ((CH3)3CI) and methanol (CH3OH) via SN1 mechanism because (CH3)3C⁺ carbocation is very stable.", "1 mark for products + 1 mark for SN1 reason."),
        ("How is picric acid prepared from phenol? Write the equation.", "Phenol + 3 HNO3 (conc., in presence of conc. H2SO4) → 2,4,6-trinitrophenol (picric acid) + 3H2O.", "1 mark for reagents + 1 mark for balanced equation."),
    ]
    for t, a, s in alc_vsa:
        items.append(subj_q(t, U_ALC, a, s, rubric_2))

    # ==========================================================
    # UNIT 8: ALDEHYDES, KETONES AND CARBOXYLIC ACIDS (22 items)
    # ==========================================================
    ald_vsa = [
        ("Why are aldehydes generally more reactive than ketones towards nucleophilic addition reactions?", "1. Steric factor: ketones have two bulky alkyl groups hindering attack. 2. Electronic factor: two +I alkyl groups reduce positive charge on carbonyl carbon more than one.", "1 mark per factor."),
        ("Write chemical equations for: (a) Rosenmund reduction  (b) Étard reaction.", "(a) RCOCl + H2 --(Pd–BaSO4)--> RCHO + HCl\n(b) C6H5CH3 + CrO2Cl2 --(CS2, then H3O⁺)--> C6H5CHO", "1 mark each."),
        ("Give a chemical test to distinguish between (a) propanal and propanone  (b) ethanoic acid and ethanal.", "(a) Tollens' test: propanal gives silver mirror; propanone does not.\n(b) NaHCO3 test: ethanoic acid gives brisk CO2 effervescence; ethanal does not.", "1 mark per pair."),
        ("Explain why carboxylic acids are stronger acids than phenols.", "Carboxylate ion has two equivalent resonance structures with negative charge on electronegative oxygens, whereas phenoxide has non-equivalent structures placing negative charge on less electronegative carbons.", "1 mark for carboxylate resonance + 1 mark for phenoxide comparison."),
        ("Write the products of: (a) Aldol condensation of ethanal followed by heating  (b) Cannizzaro reaction of methanal with conc. NaOH.", "(a) But-2-enal (CH3CH=CHCHO) + H2O\n(b) CH3OH (methanol) + HCOONa (sodium formate)", "1 mark each."),
        ("Arrange in increasing order of acid strength: CH3COOH, FCH2COOH, ClCH2COOH, CH3CH2COOH.", "CH3CH2COOH < CH3COOH < ClCH2COOH < FCH2COOH", "Stronger –I group increases acidity; longer +I alkyl chain decreases acidity."),
        ("Why does benzoic acid NOT undergo Friedel–Crafts reaction?", "–COOH is strongly ring-deactivating, and it binds/coordinates with the AlCl3 catalyst.", "1 mark each."),
        ("Write the chemical equations for (a) Clemmensen reduction and (b) Wolff–Kishner reduction of propanone.", "(a) CH3COCH3 --(Zn–Hg / conc. HCl)--> CH3CH2CH3 + H2O\n(b) CH3COCH3 --(NH2NH2, KOH / glycol, Δ)--> CH3CH2CH3 + N2", "1 mark each."),
        ("How will you convert: (a) Toluene to benzoic acid  (b) Ethanoyl chloride to ethanal?", "(a) C6H5CH3 --(KMnO4 / KOH, Δ, then H3O⁺)--> C6H5COOH\n(b) CH3COCl + H2 --(Pd–BaSO4)--> CH3CHO + HCl", "1 mark each."),
        ("Write the Hell–Volhard–Zelinsky (HVZ) reaction with an example.", "RCH2COOH --(1. X2 / Red P, 2. H2O)--> RCH(X)COOH (e.g., CH3COOH → ClCH2COOH).", "Selective α-halogenation of carboxylic acids."),
        ("Why does benzaldehyde give a positive Tollens' test but fail to reduce Fehling's solution?", "Aromatic –CHO is stabilised by resonance with benzene ring, so weak oxidising Fehling's solution cannot oxidise it, whereas Tollens' reagent can.", "1 mark for resonance/reactivity + 1 mark for reagent strength."),
        ("Explain why ethanoic acid shows an apparent molar mass of 120 g mol⁻¹ in benzene.", "Two CH3COOH molecules associate via strong intermolecular hydrogen bonds to form a cyclic dimer.", "Normal molar mass 60 doubles to 120 g mol⁻¹."),
        ("How can you distinguish between acetophenone (C6H5COCH3) and benzophenone (C6H5COC6H5)?", "Iodoform test (I2 + NaOH): acetophenone (contains CH3CO–) gives yellow precipitate of CHI3; benzophenone does not.", "1 mark for reagent + 1 mark for observation."),
        ("Write the Stephen reaction with a balanced equation.", "R–CN + SnCl2 + 2HCl → R–CH=NH·HCl --(H3O⁺)--> R–CHO + NH4Cl", "1 mark for imine intermediate + 1 mark for hydrolysis."),
        ("Convert ethanoic acid to methane using soda-lime decarboxylation.", "CH3COOH + NaOH → CH3COONa; CH3COONa + NaOH --(CaO, Δ)--> CH4 + Na2CO3.", "1 mark for salt + 1 mark for decarboxylation."),
        ("Why are boiling points of aldehydes and ketones lower than those of alcohols of similar molar mass?", "Aldehydes and ketones have dipole–dipole interactions but lack intermolecular O–H···O hydrogen bonding present in alcohols.", "1 mark each."),
        ("Write the reaction of propanone with (a) HCN and (b) NH2OH.", "(a) (CH3)2C=O + HCN → (CH3)2C(OH)CN (acetone cyanohydrin)\n(b) (CH3)2C=O + NH2OH → (CH3)2C=NOH (acetoxime) + H2O", "1 mark each."),
        ("Why is benzaldehyde less reactive than propanal towards nucleophilic addition?", "Resonance of the phenyl ring with –CHO reduces positive charge (electrophilicity) on the carbonyl carbon.", "1 mark for resonance + 1 mark for reduced electrophilicity."),
        ("How will you prepare ethanoic acid from methyl magnesium bromide?", "CH3MgBr + CO2(s) --(dry ether)--> CH3COOMgBr --(H3O⁺)--> CH3COOH + Mg(OH)Br.", "1 mark for carboxylation + 1 mark for hydrolysis."),
        ("Give the IUPAC name of: (a) CH3COCH2COCH3  (b) HOOC–CH2–COOH", "(a) Pentane-2,4-dione\n(b) Propane-1,3-dioic acid", "1 mark each."),
        ("Why is p-nitrobenzoic acid stronger than benzoic acid while p-methoxybenzoic acid is weaker?", "–NO2 (–M, –I) withdraws electrons and stabilises benzoate ion; –OCH3 (+M) donates electrons and destabilises benzoate ion.", "1 mark each."),
        ("Write the Gattermann–Koch reaction for the synthesis of benzaldehyde.", "C6H6 + CO + HCl --(Anhyd. AlCl3 / CuCl)--> C6H5CHO", "Direct formylation of benzene."),
    ]
    for t, a, s in ald_vsa:
        items.append(subj_q(t, U_ALD, a, s, rubric_2))

    # ==========================================================
    # UNIT 9: AMINES (21 items)
    # ==========================================================
    amine_vsa = [
        ("Arrange the following in increasing order of basic strength in aqueous solution: (CH3)2NH, CH3NH2, (CH3)3N, NH3. Explain briefly.", "NH3 < (CH3)3N < CH3NH2 < (CH3)2NH", "Determined by balance of +I effect, solvation of conjugate ammonium ion, and steric hindrance."),
        ("Why is aniline less basic than methylamine?", "In aniline, the lone pair on N is delocalised over the benzene ring by resonance, reducing its availability for protonation.", "Methylamine has +I effect increasing electron density on N."),
        ("Write chemical equations for: (a) Hoffmann bromamide degradation  (b) Carbylamine reaction.", "(a) RCONH2 + Br2 + 4KOH → RNH2 + K2CO3 + 2KBr + 2H2O\n(b) RNH2 + CHCl3 + 3KOH --(Δ)--> RNC + 3KCl + 3H2O", "1 mark per balanced equation."),
        ("Why cannot aniline be prepared by Gabriel phthalimide synthesis?", "Aryl halides do not undergo nucleophilic substitution (SN2) with potassium phthalimide salt.", "Partial double-bond character of C_aryl–X prevents cleavage."),
        ("Explain why aniline does not undergo Friedel–Crafts alkylation or acylation.", "Aniline acts as a Lewis base and reacts with Lewis acid AlCl3 to form salt C6H5N⁺H2AlCl3⁻, which strongly deactivates the ring.", "1 mark for salt formation + 1 mark for deactivation."),
        ("How will you distinguish between ethylamine and diethylamine using Hinsberg's reagent?", "React with C6H5SO2Cl followed by aq. KOH: ethylamine (1°) forms a sulphonamide soluble in KOH; diethylamine (2°) forms an insoluble sulphonamide.", "1 mark per observation."),
        ("Why does direct nitration of aniline yield 47% m-nitroaniline even though –NH2 is o/p-directing?", "In strongly acidic nitration mixture, aniline is protonated to anilinium ion (–NH3⁺), which is meta-directing.", "1 mark for protonation + 1 mark for meta-direction."),
        ("How can you obtain p-bromoaniline as the major product from aniline?", "1. Protect –NH2 by acetylation (Ac2O/pyridine → acetanilide). 2. Brominate with Br2/CH3COOH → p-bromoacetanilide. 3. Hydrolyse with H⁺/OH⁻ → p-bromoaniline.", "1 mark for protection + 1 mark for bromination/hydrolysis."),
        ("Why are aromatic diazonium salts much more stable than aliphatic diazonium salts at 273–278 K?", "Resonance delocalisation of the positive charge of –N2⁺ over the benzene ring stabilises arenediazonium ions.", "Aliphatic diazonium ions lack resonance and decompose instantly to alcohols + N2."),
        ("Write equations for converting benzenediazonium chloride to: (a) Chlorobenzene  (b) Phenol.", "(a) C6H5N2⁺Cl⁻ --(CuCl / HCl)--> C6H5Cl + N2\n(b) C6H5N2⁺Cl⁻ + H2O --(warm 283 K)--> C6H5OH + N2 + HCl", "1 mark each."),
        ("How is an orange dye prepared from benzenediazonium chloride?", "Coupling with phenol in mildly alkaline medium (pH 9–10, 273–278 K): C6H5N2⁺Cl⁻ + C6H5OH --(OH⁻)--> p-hydroxyazobenzene (orange dye).", "1 mark for reagent/pH + 1 mark for equation."),
        ("Why do primary amines have higher boiling points than tertiary amines of comparable molar mass?", "Primary amines have two N–H bonds forming extensive intermolecular hydrogen bonding, whereas tertiary amines lack N–H bonds.", "1 mark each."),
        ("Convert ethanoic acid into methanamine.", "1. CH3COOH + NH3 --(Δ)--> CH3CONH2.\n2. CH3CONH2 + Br2 + 4KOH → CH3NH2 + K2CO3 + 2KBr + 2H2O.", "1 mark per step."),
        ("Convert aniline into benzoic acid.", "1. Aniline --(NaNO2/HCl, 273 K)--> C6H5N2⁺Cl⁻.\n2. C6H5N2⁺Cl⁻ --(CuCN/KCN)--> C6H5CN.\n3. C6H5CN --(H3O⁺, Δ)--> C6H5COOH.", "1 mark for diazonium/nitrile + 1 mark for hydrolysis."),
        ("What happens when ethylamine reacts with nitrous acid (NaNO2 + HCl) at 273 K?", "Ethanol is formed with brisk evolution of nitrogen gas: CH3CH2NH2 + HNO2 → CH3CH2OH + N2↑ + H2O.", "1 mark for product + 1 mark for equation."),
        ("Arrange in increasing order of basicity in aqueous solution: aniline, p-nitroaniline, p-toluidine.", "p-nitroaniline < aniline < p-toluidine", "–NO2 (–M) decreases basicity; –CH3 (+I/hyperconjugation) increases basicity."),
        ("Write the IUPAC names of: (a) (CH3)2N–CH2CH3  (b) H2N–(CH2)6–NH2", "(a) N,N-dimethylethanamine\n(b) Hexane-1,6-diamine", "1 mark each."),
        ("Why are amines soluble in dilute mineral acids like HCl?", "Amines are basic and react with HCl to form water-soluble alkyl/arylammonium chloride salts (RNH3⁺Cl⁻).", "Ionic salts dissolve readily in water."),
        ("Write the reaction of benzenediazonium chloride with H3PO2 + H2O.", "C6H5N2⁺Cl⁻ + H3PO2 + H2O → C6H6 (benzene) + N2 + H3PO3 + HCl.", "Reduces diazonium salt to benzene."),
        ("Give a chemical test to distinguish between aniline and N-methylaniline.", "Carbylamine test (CHCl3 + alc. KOH): aniline (1°) gives foul-smelling phenyl isocyanide; N-methylaniline (2°) gives no reaction.", "1 mark for test + 1 mark for observations."),
        ("Why is N-methylbenzenesulphonamide soluble in KOH whereas N,N-dimethylbenzenesulphonamide is not?", "N-methylbenzenesulphonamide has an acidic N–H hydrogen adjacent to –SO2–, forming a soluble potassium salt; the 2° amine derivative has no N–H hydrogen.", "1 mark each."),
    ]
    for t, a, s in amine_vsa:
        items.append(subj_q(t, U_AMINE, a, s, rubric_2))

    # ==========================================================
    # UNIT 10: BIOMOLECULES (20 items — NO POLYMERS!)
    # ==========================================================
    bio_vsa = [
        ("What happens when D-glucose is treated with (a) HI on prolonged heating and (b) Bromine water?", "(a) Forms n-hexane (shows straight 6-carbon chain).\n(b) Forms gluconic acid (shows presence of –CHO group).", "1 mark each."),
        ("Define reducing and non-reducing sugars with one example of each.", "Reducing sugars reduce Tollens'/Fehling's reagent due to free aldehydic/hemiacetal group (e.g., glucose, maltose, lactose). Non-reducing sugars lack a free hemiacetal group (e.g., sucrose).", "1 mark each."),
        ("What are anomers? Give the pair of anomers of D-glucose.", "Cyclic stereoisomers of a monosaccharide differing only in the configuration at the anomeric carbon (C1).", "α-D-(+)-glucose and β-D-(+)-glucose."),
        ("Why is sucrose called invert sugar upon hydrolysis?", "Dextrorotatory sucrose (+66.5°) hydrolyses to equimolar D-glucose (+52.5°) and D-fructose (-92.4°); the net optical rotation becomes laevorotatory.", "Sign of rotation inverts from (+) to (-)."),
        ("Write the hydrolysis products of: (a) Maltose  (b) Lactose.", "(a) Maltose → 2 molecules of α-D-glucose.\n(b) Lactose → β-D-galactose + β-D-glucose.", "1 mark each."),
        ("Distinguish between amylose and amylopectin components of starch.", "Amylose is water-soluble, linear α-1,4-glucose polymer (15–20%); amylopectin is water-insoluble, branched α-1,4 and α-1,6-glucose polymer (80–85%).", "1 mark each."),
        ("Define zwitterion. Draw the zwitterionic structure of glycine.", "A dipolar ion containing both positive (–NH3⁺) and negative (–COO⁻) charges formed by internal proton transfer.", "H3N⁺–CH2–COO⁻."),
        ("Distinguish between fibrous proteins and globular proteins with one example of each.", "Fibrous: thread-like, water-insoluble, structural (e.g., keratin, myosin). Globular: spherical, water-soluble, functional (e.g., insulin, albumin).", "1 mark each."),
        ("What is denaturation of proteins? Give one everyday example and state which structural level remains intact.", "Loss of biological activity and unfolding of 2°/3° protein structures due to heat or pH change.", "Example: Boiling of egg white / curdling of milk. Primary structure (peptide bonds) remains intact."),
        ("What are essential and non-essential amino acids? Give one example of each.", "Essential: cannot be synthesised in human body, must come from diet (e.g., valine/lysine). Non-essential: synthesised in the body (e.g., glycine/alanine).", "1 mark each."),
        ("Define peptide linkage with an example.", "An amide bond (–CO–NH–) formed by condensation of –COOH of one α-amino acid with –NH2 of another with loss of H2O.", "Example: Glycylalanine (H2N–CH2–CO–NH–CH(CH3)–COOH)."),
        ("Name the deficiency diseases caused by lack of: (a) Vitamin A  (b) Vitamin C  (c) Vitamin D  (d) Vitamin B12.", "(a) Night blindness/xerophthalmia  (b) Scurvy  (c) Rickets/osteomalacia  (d) Pernicious anaemia.", "0.5 mark each."),
        ("Why must Vitamin C be supplied regularly in the diet while Vitamin A need not be taken daily?", "Vitamin C is water-soluble and excreted readily in urine, whereas fat-soluble Vitamin A is stored in liver and adipose tissues.", "1 mark each."),
        ("Write two structural differences between DNA and RNA.", "1. Sugar: DNA has β-D-2-deoxyribose; RNA has β-D-ribose. 2. Base: DNA has thymine (T); RNA has uracil (U) (also DNA is double-stranded, RNA is usually single-stranded).", "1 mark per difference."),
        ("Distinguish between a nucleoside and a nucleotide.", "Nucleoside = Pentose sugar + nitrogenous base.\nNucleotide = Pentose sugar + nitrogenous base + phosphate group.", "1 mark each."),
        ("Mention two evidence points showing that glucose exists in a cyclic hemiacetal structure rather than purely open-chain.", "1. Glucose does not give Schiff's test or NaHSO3 adduct. 2. Existence of two crystalline anomers (α and β) showing mutarotation.", "1 mark per point."),
        ("What is a glycosidic linkage? Identify the linkage in sucrose.", "Oxide (ether) linkage joining two monosaccharide units through loss of a water molecule.", "In sucrose: α-D-glucose C1 joined to β-D-fructose C2 (α,β-1,2-glycosidic bond)."),
        ("What are enzymes? Mention two characteristic features of enzyme catalysis.", "Globular proteins that act as biological catalysts.", "Features: 1. Extremely high efficiency. 2. High substrate and reaction specificity (optimum T ~310 K, pH ~7)."),
        ("Name the four nitrogenous bases present in DNA and state the complementary base-pairing rule.", "Adenine (A), Guanine (G), Cytosine (C), Thymine (T).", "Pairing: A pairs with T (2 H-bonds); G pairs with C (3 H-bonds)."),
        ("Explain why glycine is optically inactive while alanine is optically active.", "Glycine (H2N–CH2–COOH) has two identical H atoms on α-carbon (achiral), whereas alanine (H2N–CH(CH3)–COOH) has four different groups on α-carbon (chiral).", "1 mark each."),
    ]
    for t, a, s in bio_vsa:
        items.append(subj_q(t, U_BIO, a, s, rubric_2))

    return items
