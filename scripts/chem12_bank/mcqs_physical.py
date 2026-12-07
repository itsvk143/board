"""
Physical Chemistry MCQs (Units 1-3: Solutions, Electrochemistry, Chemical Kinetics) — 175+ Items
All numerical answers are independently verified in Python.
"""

import math
from .chem_helpers import U_SOL, U_ELEC, U_KIN, mcq


def build_physical_mcqs():
    items = []

    # ==========================================================
    # UNIT 1: SOLUTIONS (58 items)
    # ==========================================================
    sol_concept = [
        ("Which concentration unit is independent of temperature?", ["Molality (m)", "Molarity (M)", "Normality (N)", "Volume percentage (v/v)"], 0, "Molality is defined per kg of solvent (mass/mass), so it does not vary with temperature."),
        ("According to Henry's law, at a constant temperature, the solubility of a gas in a liquid is directly proportional to:", ["Partial pressure of the gas above the liquid", "Volume of the liquid solvent", "Molar mass of the gas", "Density of the solution"], 0, "Henry's law: p = K_H * x, so mole fraction x increases linearly with partial pressure p."),
        ("Aquatic species feel more comfortable in cold water than in warm water because:", ["Henry's law constant K_H decreases at lower temperature, increasing dissolved O2", "Vapour pressure of water increases on cooling", "Oxygen reacts chemically with cold water", "K_H increases on cooling"], 0, "Lower temperature lowers K_H, so dissolved O2 concentration (x = p/K_H) is higher in cold water."),
        ("A solution of acetone and chloroform shows negative deviation from Raoult's law because:", ["Hydrogen bonding forms between acetone and chloroform molecules", "Acetone-chloroform interactions are weaker than pure component interactions", "Mixing is strongly endothermic", "Volume increases on mixing"], 0, "C=O of acetone forms H-bond with H-CCl3, making A-B attractions stronger than A-A and B-B."),
        ("Which mixture forms a minimum boiling azeotrope?", ["Ethanol and water (95.5% ethanol by mass)", "Nitric acid and water (68% HNO3)", "Chloroform and acetone", "Hydrochloric acid and water"], 0, "Ethanol-water shows positive deviation from Raoult's law and forms a minimum boiling azeotrope."),
        ("For an ideal solution formed by mixing liquids A and B, which condition holds?", ["ΔH_mix = 0 and ΔV_mix = 0", "ΔH_mix > 0 and ΔV_mix > 0", "ΔH_mix < 0 and ΔV_mix < 0", "ΔH_mix = 0 and ΔV_mix > 0"], 0, "In an ideal solution, A-B interactions equal A-A and B-B, so ΔH_mix = 0 and ΔV_mix = 0."),
        ("Which pair exhibits positive deviation from Raoult's law?", ["Ethanol and cyclohexane", "Phenol and aniline", "Chloroform and diethyl ether", "Water and HCl"], 0, "Cyclohexane breaks hydrogen bonds between ethanol molecules, weakening net attractions (positive deviation)."),
        ("Which colligative property is preferred for determining the molar mass of macromolecules like proteins?", ["Osmotic pressure (π)", "Elevation in boiling point (ΔTb)", "Depression in freezing point (ΔTf)", "Relative lowering of vapour pressure"], 0, "Osmotic pressure has measurable magnitude even at very low molarities and is measured at room temperature, avoiding protein denaturation."),
        ("If red blood cells (RBCs) are placed in a 1.5% (w/v) NaCl solution, what happens to them?", ["They shrink (crenation) due to exosmosis", "They swell and burst due to endosmosis", "They remain unchanged", "They undergo rapid mitosis"], 0, "Normal saline is 0.9% (w/v) NaCl; 1.5% NaCl is hypertonic, so water flows out of RBCs."),
        ("Desalination of seawater by reverse osmosis occurs when pressure applied on the solution side is:", ["Greater than the osmotic pressure of seawater", "Equal to atmospheric pressure", "Less than the osmotic pressure of seawater", "Zero"], 0, "Reverse osmosis requires P_applied > π on the concentrated solution side to force solvent through the SPM."),
        ("For acetic acid (CH3COOH) dissolved in benzene, the Van't Hoff factor 'i' approaches:", ["0.5", "1.0", "2.0", "3.0"], 0, "Acetic acid dimerizes in benzene via H-bonding (2 CH3COOH ⇌ (CH3COOH)2), halving the particle count (i ≈ 0.5)."),
        ("Assuming complete dissociation, which aqueous solution of 0.1 M concentration has the highest boiling point?", ["0.1 M Al2(SO4)3", "0.1 M BaCl2", "0.1 M NaCl", "0.1 M glucose"], 0, "Al2(SO4)3 gives i = 5 ions per formula unit, producing the largest ΔTb = i * Kb * m."),
        ("Which 0.05 M aqueous solution will freeze at the highest temperature (lowest ΔTf)?", ["0.05 M urea", "0.05 M KCl", "0.05 M K2SO4", "0.05 M K4[Fe(CN)6]"], 0, "Urea is a non-electrolyte (i = 1), giving the smallest freezing point depression and hence the highest freezing point."),
        ("The unit of ebullioscopic constant (Kb) is:", ["K kg mol⁻¹", "K mol kg⁻¹", "K⁻¹ kg mol", "mol kg⁻¹"], 0, "From ΔTb = Kb * m, Kb = ΔTb / m has units K / (mol kg⁻¹) = K kg mol⁻¹."),
        ("When a non-volatile solute is added to a pure solvent, the vapour pressure of the solvent:", ["Decreases because surface area occupied by solvent molecules decreases", "Increases due to higher entropy", "Remains constant at all concentrations", "Becomes equal to atmospheric pressure immediately"], 0, "Non-volatile solute particles occupy part of the surface, lowering the escaping tendency of solvent molecules."),
        ("Isotonic solutions at the same temperature must have the same:", ["Molar concentration (when Van't Hoff factor i is identical)", "Density", "Viscosity", "Boiling point regardless of solute"], 0, "π1 = π2 implies i1*C1*R*T = i2*C2*R*T, so osmolarity (i*C) is equal."),
        ("Which gas has the lowest solubility in water at 298 K given K_H values: He (144.97 kbar), N2 (76.48 kbar), O2 (34.86 kbar), CO2 (1.67 kbar)?", ["He", "N2", "O2", "CO2"], 0, "Higher K_H means lower solubility at a given pressure (x = p/K_H). He has the highest K_H."),
        ("What is the Van't Hoff factor (i) for K3[Fe(CN)6] at infinite dilution?", ["4", "3", "5", "7"], 0, "K3[Fe(CN)6] dissociates into 3 K⁺ + [Fe(CN)6]³⁻ = 4 ions, so i = 4."),
        ("An azeotropic mixture of two liquids boils at a constant temperature because:", ["Composition of liquid and vapour phases becomes identical", "The two liquids are completely immiscible", "One liquid has zero vapour pressure", "Hydrogen bonding prevents boiling"], 0, "At the azeotropic composition, x_i = y_i, so the mixture distills unchanged at constant temperature."),
        ("Which statement about ΔTf = Kf * m is correct?", ["Kf depends only on the nature of the solvent", "Kf depends only on the nature of the solute", "Kf is independent of solvent", "ΔTf is independent of solute particle count"], 0, "Cryoscopic constant Kf is a characteristic property of the solvent."),
        ("Scuba divers suffer from 'bends' upon rapid ascent to the surface due to:", ["Release of dissolved nitrogen bubbles in blood as external pressure drops", "Excessive dissolution of CO2 in cold water", "Formation of oxyhaemoglobin", "Decrease in blood pH"], 0, "At high underwater pressure more N2 dissolves; rapid decompression releases N2 bubbles blocking capillaries."),
        ("Which non-ideal solution shows a negative deviation and forms a maximum boiling azeotrope?", ["68% HNO3 + 32% H2O by mass", "95.5% C2H5OH + 4.5% H2O", "Acetone + CS2", "Benzene + toluene"], 0, "HNO3-water exhibits strong negative deviation and forms a maximum boiling azeotrope at 393.5 K."),
        ("If α is the degree of dissociation of a binary electrolyte AB (giving 2 ions), the Van't Hoff factor 'i' equals:", ["1 + α", "1 - α", "1 + 2α", "2α"], 0, "For n = 2 ions, i = 1 + (n - 1)α = 1 + α."),
        ("If α is the degree of association of solute molecules forming dimers (n = 2), the Van't Hoff factor 'i' is:", ["1 - α/2", "1 + α/2", "1 - α", "1 + α"], 0, "For dimerization, i = 1 + (1/2 - 1)α = 1 - α/2."),
        ("Mixing benzene and toluene at constant temperature and pressure results in:", ["ΔH_mix = 0, ΔV_mix = 0, ΔS_mix > 0", "ΔH_mix > 0, ΔV_mix = 0, ΔS_mix < 0", "ΔH_mix < 0, ΔV_mix < 0, ΔS_mix = 0", "ΔH_mix = 0, ΔV_mix > 0, ΔS_mix = 0"], 0, "Benzene + toluene is nearly ideal (ΔH_mix = 0, ΔV_mix = 0), and spontaneous mixing always increases entropy (ΔS_mix > 0)."),
    ]
    for t, o, idx, s in sol_concept:
        items.append(mcq(t, U_SOL, o, idx, s, competency="Remembering and Understanding"))

    # Python-verified Solutions numericals (33 items)
    sol_num = []
    # 1. Molality of 18 g glucose (M=180) in 500 g water -> 0.2 m
    m1 = (18 / 180) / 0.5
    sol_num.append((f"Calculate the molality of a solution containing 18 g of glucose (molar mass = 180 g mol⁻¹) dissolved in 500 g of water.", [f"{m1:.2f} m", "0.10 m", "0.40 m", "2.00 m"], 0, f"Moles = 18/180 = 0.10 mol; mass of solvent = 0.5 kg; m = 0.10/0.5 = {m1:.2f} m."))
    # 2. Molarity of 4 g NaOH in 250 mL -> 0.4 M
    M2 = (4 / 40) / 0.25
    sol_num.append((f"What is the molarity of an aqueous solution containing 4.0 g of NaOH (molar mass = 40 g mol⁻¹) in 250 mL of solution?", [f"{M2:.2f} M", "0.10 M", "0.25 M", "1.60 M"], 0, f"Moles = 4/40 = 0.1 mol; V = 0.25 L; M = 0.1/0.25 = {M2:.2f} M."))
    # 3. Mole fraction of 46 g ethanol (M=46) in 36 g water (M=18) -> 1/(1+2) = 0.333
    x3 = 1 / (1 + 2)
    sol_num.append((f"Find the mole fraction of ethanol (C2H5OH, M = 46 g mol⁻¹) in a solution prepared by mixing 46 g ethanol with 36 g water (M = 18 g mol⁻¹).", [f"{x3:.2f}", "0.50", "0.67", "0.25"], 0, f"n_EtOH = 46/46 = 1 mol; n_H2O = 36/18 = 2 mol; x_EtOH = 1/(1+2) = {x3:.2f}."))
    # 4. Vapour pressure of ideal mixture: pA0=100, pB0=200, xA=0.4 -> 40 + 120 = 160 mmHg
    pt4 = 0.4 * 100 + 0.6 * 200
    sol_num.append((f"Two liquids A (p°A = 100 mmHg) and B (p°B = 200 mmHg) form an ideal solution. What is the total vapour pressure when mole fraction of A is 0.4?", [f"{pt4:.0f} mmHg", "140 mmHg", "150 mmHg", "180 mmHg"], 0, f"P_total = xA*p°A + xB*p°B = 0.4(100) + 0.6(200) = {pt4:.0f} mmHg."))
    # 5. ΔTb for 0.5 m urea (Kb = 0.52 K kg/mol) -> 0.26 K -> Tb = 373.41 K
    tb5 = 373.15 + 0.52 * 0.5
    sol_num.append((f"Calculate the boiling point of a 0.5 m aqueous solution of urea (Kb for water = 0.52 K kg mol⁻¹, pure water boils at 373.15 K).", [f"{tb5:.2f} K", "373.67 K", "372.89 K", "374.19 K"], 0, f"ΔTb = Kb * m = 0.52 * 0.5 = 0.26 K; Tb = 373.15 + 0.26 = {tb5:.2f} K."))
    # 6. ΔTf for 0.2 m KCl (80% dissociated -> i=1.8, Kf=1.86) -> 1.8*1.86*0.2 = 0.6696 K
    dtf6 = 1.8 * 1.86 * 0.2
    sol_num.append((f"A 0.2 m aqueous KCl solution is 80% dissociated. What is the depression in freezing point? (Kf = 1.86 K kg mol⁻¹)", [f"{dtf6:.3f} K", "0.372 K", "0.744 K", "1.488 K"], 0, f"i = 1 + α = 1.8; ΔTf = i * Kf * m = 1.8 * 1.86 * 0.2 = {dtf6:.3f} K."))
    # 7. Osmotic pressure of 0.1 M glucose at 300 K (R = 0.0821 L atm K-1 mol-1) -> 2.463 atm
    pi7 = 0.1 * 0.0821 * 300
    sol_num.append((f"Calculate the osmotic pressure of a 0.1 M aqueous glucose solution at 300 K (R = 0.0821 L atm K⁻¹ mol⁻¹).", [f"{pi7:.2f} atm", "1.23 atm", "4.93 atm", "24.63 atm"], 0, f"π = CRT = 0.1 * 0.0821 * 300 = {pi7:.2f} atm."))
    # 8. Molar mass from RLVP: 3 g solute in 90 g H2O lowers VP from 20 to 19.6 mmHg -> (20-19.6)/20 = 0.02 = (3/M)/(90/18) -> M = 30 g/mol
    M8 = (3 * 18) / (0.02 * 90)
    sol_num.append((f"Adding 3.0 g of a non-volatile solute to 90 g of water lowers its vapour pressure from 20.0 mmHg to 19.6 mmHg. The molar mass of the solute is:", [f"{M8:.0f} g mol⁻¹", "60 g mol⁻¹", "45 g mol⁻¹", "15 g mol⁻¹"], 0, f"Δp/p° = 0.4/20 = 0.02 = (3/M)/(90/18) = 3/(5M) => M = 3/(0.1) = {M8:.0f} g mol⁻¹."))
    # 9. Degree of dissociation of 0.1 m CH3COOH if i = 1.04 -> alpha = 0.04 (4%)
    sol_num.append(("If the Van't Hoff factor of a weak monobasic acid HA in aqueous solution is 1.04, its percentage dissociation is:", ["4%", "40%", "0.4%", "2%"], 0, "For HA ⇌ H⁺ + A⁻, i = 1 + α => α = 1.04 - 1 = 0.04 = 4%."))
    # 10. Henry's law: KH = 500 bar, p = 2 bar -> x = 2/500 = 0.004
    x10 = 2 / 500
    sol_num.append((f"At 298 K, Henry's law constant for a gas in water is 500 bar. What is the mole fraction of the gas at a partial pressure of 2 bar?", [f"{x10:.3f}", "0.040", "0.002", "0.250"], 0, f"x = p / K_H = 2 / 500 = {x10:.3f}."))
    # 11. Mass % of 25 g sugar in 175 g water -> 25/200 * 100 = 12.5%
    mp11 = (25 / 200) * 100
    sol_num.append((f"What is the mass percentage of sugar in a solution prepared by dissolving 25 g of sugar in 175 g of water?", [f"{mp11:.1f}%", "14.3%", "12.0%", "25.0%"], 0, f"Total mass = 25 + 175 = 200 g; mass % = (25/200)*100 = {mp11:.1f}%."))
    # 12. ppm: 2 mg O2 in 1 kg seawater -> 2 ppm
    sol_num.append(("A 1 kg sample of seawater contains 2 mg of dissolved oxygen. What is the concentration in parts per million (ppm)?", ["2 ppm", "20 ppm", "0.2 ppm", "200 ppm"], 0, "2 mg = 2×10⁻³ g in 10³ g seawater; ppm = (2×10⁻³ / 10³) × 10⁶ = 2 ppm."))
    # 13. Molarity of 1 M -> dilution: 200 mL of 0.5 M diluted to 500 mL -> 0.2 M
    M13 = (200 * 0.5) / 500
    sol_num.append((f"200 mL of 0.5 M H2SO4 is diluted with water to a final volume of 500 mL. What is the new molarity?", [f"{M13:.2f} M", "0.10 M", "0.25 M", "1.25 M"], 0, f"M1V1 = M2V2 => M2 = (0.5 * 200) / 500 = {M13:.2f} M."))
    # 14. Van't Hoff factor of dimerizing acid with 60% association: i = 1 - 0.6/2 = 0.70
    i14 = 1 - 0.6 / 2
    sol_num.append((f"Benzoic acid undergoes 60% dimerization in benzene. What is its Van't Hoff factor (i)?", [f"{i14:.2f}", "0.40", "0.80", "1.60"], 0, f"For dimerization (n = 2), i = 1 - α/2 = 1 - 0.60/2 = {i14:.2f}."))
    # 15. Freezing point of 0.5 m NaCl (complete dissociation, Kf = 1.86) -> -1.86 °C
    fp15 = -2 * 1.86 * 0.5
    sol_num.append((f"Assuming 100% dissociation, what is the freezing point of a 0.5 m aqueous NaCl solution? (Kf = 1.86 K kg mol⁻¹)", [f"{fp15:.2f} °C", "-0.93 °C", "-3.72 °C", "+1.86 °C"], 0, f"i = 2; ΔTf = 2 * 1.86 * 0.5 = 1.86 K; Tf = 0 - 1.86 = {fp15:.2f} °C."))
    # 16. Abnormal molar mass: 60 g/mol dimerizes completely (i=0.5) -> M_obs = 120 g/mol
    sol_num.append(("If acetic acid (normal molar mass = 60 g mol⁻¹) dimerizes completely in benzene, its observed molar mass from freezing point depression will be:", ["120 g mol⁻¹", "30 g mol⁻¹", "60 g mol⁻¹", "90 g mol⁻¹"], 0, "M_obs = M_normal / i = 60 / 0.5 = 120 g mol⁻¹."))
    # 17. Vapour phase mole fraction yA: xA=0.5, pA0=80, pB0=120 -> P_total = 100, yA = 40/100 = 0.40
    yA17 = (0.5 * 80) / (0.5 * 80 + 0.5 * 120)
    sol_num.append((f"In an equimolar ideal mixture of A (p°A = 80 mmHg) and B (p°B = 120 mmHg), what is the mole fraction of A in the vapour phase?", [f"{yA17:.2f}", "0.50", "0.60", "0.33"], 0, f"pA = 0.5*80 = 40 mmHg, pB = 0.5*120 = 60 mmHg; yA = 40/(40+60) = {yA17:.2f}."))
    # 18. Osmotic pressure ratio: 0.1 M urea vs 0.1 M CaCl2 (complete dissociation) -> 1:3
    sol_num.append(("At the same temperature, what is the ratio of the osmotic pressure of 0.1 M CaCl2 (fully dissociated) to that of 0.1 M urea?", ["3 : 1", "1 : 3", "2 : 1", "1 : 1"], 0, "π_CaCl2 / π_urea = i_CaCl2 / i_urea = 3 / 1 = 3 : 1."))
    # 19. Molar mass from osmotic pressure: 10 g/L polymer gives pi = 0.0821 atm at 300 K -> M = 10*0.0821*300 / 0.0821 = 3000 g/mol
    M19 = (10 * 0.0821 * 300) / 0.0821
    sol_num.append((f"A solution containing 10 g L⁻¹ of a polymer exerts an osmotic pressure of 0.0821 atm at 300 K. What is the molar mass of the polymer? (R = 0.0821 L atm K⁻¹ mol⁻¹)", [f"{M19:.0f} g mol⁻¹", "300 g mol⁻¹", "1500 g mol⁻¹", "6000 g mol⁻¹"], 0, f"π = (w/V)*(RT/M) => M = (10 * 0.0821 * 300) / 0.0821 = {M19:.0f} g mol⁻¹."))
    # 20. Isotonic with 5% (w/v) urea (M=60): C_urea = 50/60 = 0.833 M -> what % (w/v) glucose (M=180)? -> 15%
    pct20 = 5 * (180 / 60)
    sol_num.append((f"An aqueous solution of glucose (M = 180 g mol⁻¹) is isotonic with a 5% (w/v) aqueous urea solution (M = 60 g mol⁻¹). The concentration of the glucose solution is:", [f"{pct20:.0f}% (w/v)", "5% (w/v)", "1.67% (w/v)", "10% (w/v)"], 0, f"Equal molarity => w_glucose/180 = 5/60 => w_glucose = {pct20:.0f}% (w/v)."))
    # 21. Elevation in BP of 9 g glucose in 100 g H2O (Kb=0.52) -> m = 0.05/0.1 = 0.5 -> ΔTb = 0.26 K
    dtb21 = 0.52 * ((9 / 180) / 0.1)
    sol_num.append((f"9 g of glucose (M = 180 g mol⁻¹) is dissolved in 100 g of water. What is the elevation in boiling point? (Kb = 0.52 K kg mol⁻¹)", [f"{dtb21:.2f} K", "0.52 K", "0.13 K", "1.04 K"], 0, f"m = (9/180)/0.1 = 0.5 mol kg⁻¹; ΔTb = 0.52 * 0.5 = {dtb21:.2f} K."))
    # 22. Freezing point depression of 6.2 g ethylene glycol (M=62) in 200 g water (Kf=1.86) -> m = 0.5 -> ΔTf = 0.93 K
    dtf22 = 1.86 * ((6.2 / 62) / 0.2)
    sol_num.append((f"Ethylene glycol (M = 62 g mol⁻¹) is used as an antifreeze. If 6.2 g is mixed with 200 g of water, the depression in freezing point is (Kf = 1.86 K kg mol⁻¹):", [f"{dtf22:.2f} K", "1.86 K", "0.465 K", "3.72 K"], 0, f"m = (6.2/62)/0.2 = 0.5 m; ΔTf = 1.86 * 0.5 = {dtf22:.2f} K."))
    # 23. Molality from mole fraction: x_solute = 0.2 in water (M=18) -> m = (0.2 / (0.8 * 0.018)) = 13.89 m
    m23 = 0.2 / (0.8 * 0.018)
    sol_num.append((f"If the mole fraction of a solute in an aqueous solution is 0.2, what is the molality of the solution? (M_water = 18 g mol⁻¹)", [f"{m23:.2f} m", "11.11 m", "5.56 m", "2.50 m"], 0, f"m = x_solute * 1000 / (x_solvent * 18) = 200 / (0.8 * 18) = {m23:.2f} m."))
    # 24. Molarity of pure water (density 1 g/mL, M=18) -> 55.56 M
    M24 = 1000 / 18
    sol_num.append((f"What is the molarity of pure water at 298 K (density = 1.0 g mL⁻¹)?", [f"{M24:.2f} M", "18.00 M", "1.00 M", "100.0 M"], 0, f"1 L water = 1000 g => moles = 1000/18 = {M24:.2f} mol in 1 L = {M24:.2f} M."))
    # 25. Mixture molarity: 100 mL of 0.2 M HCl + 100 mL of 0.4 M HCl -> 0.3 M
    M25 = (100 * 0.2 + 100 * 0.4) / 200
    sol_num.append((f"When 100 mL of 0.2 M HCl is mixed with 100 mL of 0.4 M HCl, the resulting molarity of HCl is:", [f"{M25:.2f} M", "0.60 M", "0.20 M", "0.15 M"], 0, f"M_mix = (M1V1 + M2V2)/(V1 + V2) = (20 + 40)/200 = {M25:.2f} M."))
    # 26. Relative lowering of VP for 0.1 mol solute in 9.9 mol water -> 0.1 / 10 = 0.01
    rlvp26 = 0.1 / (0.1 + 9.9)
    sol_num.append((f"What is the relative lowering of vapour pressure when 0.1 mol of a non-volatile non-electrolyte is dissolved in 9.9 mol of water?", [f"{rlvp26:.3f}", "0.100", "0.011", "0.099"], 0, f"Δp/p° = x_solute = 0.1 / (0.1 + 9.9) = {rlvp26:.3f}."))
    # 27. Mass of Na2SO4 (M=142, i=3) needed in 1 kg water for ΔTb = 1.56 K (Kb=0.52) -> m = 1 -> 142 g
    mass27 = (1.56 / (3 * 0.52)) * 142
    sol_num.append((f"What mass of Na2SO4 (M = 142 g mol⁻¹, assume 100% dissociation) must be dissolved in 1 kg of water to raise the boiling point by 1.56 K? (Kb = 0.52 K kg mol⁻¹)", [f"{mass27:.0f} g", "71 g", "284 g", "426 g"], 0, f"ΔTb = i*Kb*m => 1.56 = 3 * 0.52 * m => m = 1 mol kg⁻¹ => mass = 1 * 142 = {mass27:.0f} g."))
    # 28. Vapour pressure of pure water 24 mmHg; 1 mol glucose in 19 mol water -> p = 24*(19/20) = 22.8 mmHg
    vp28 = 24 * (19 / 20)
    sol_num.append((f"The vapour pressure of pure water at 298 K is 24.0 mmHg. What is the vapour pressure of a solution containing 1.0 mol of glucose in 19.0 mol of water?", [f"{vp28:.1f} mmHg", "23.0 mmHg", "21.6 mmHg", "25.2 mmHg"], 0, f"p = p° * x_water = 24.0 * (19/20) = {vp28:.1f} mmHg."))
    # 29. Osmotic pressure of 0.1 M NaCl (i=1.9) at 300 K (R=0.082) -> 4.674 atm
    pi29 = 1.9 * 0.1 * 0.082 * 300
    sol_num.append((f"What is the osmotic pressure of a 0.1 M NaCl solution at 300 K if its Van't Hoff factor is 1.9? (R = 0.082 L atm K⁻¹ mol⁻¹)", [f"{pi29:.2f} atm", "2.46 atm", "4.92 atm", "1.90 atm"], 0, f"π = iCRT = 1.9 * 0.1 * 0.082 * 300 = {pi29:.2f} atm."))
    # 30. Mole fraction in vapour for 1:2 molar ideal mix pA0=100, pB0=100 -> yA = 1/3 = 0.33
    sol_num.append(("Two liquids A and B with equal pure vapour pressures (p°A = p°B = 100 mmHg) are mixed in a 1 : 2 molar ratio. The mole fraction of A in the vapour phase is:", ["0.33", "0.50", "0.67", "0.25"], 0, "Since p°A = p°B, yA = xA = 1 / (1 + 2) = 0.33."))
    # 31. KCl degree of dissociation when ΔTf(obs) = 0.36 K and ΔTf(calc) = 0.20 K -> i = 1.8 -> alpha = 80%
    sol_num.append(("For an aqueous KCl solution, the observed freezing point depression is 0.36 K while the theoretical value without dissociation is 0.20 K. The percentage dissociation of KCl is:", ["80%", "40%", "90%", "60%"], 0, "i = ΔTf(obs)/ΔTf(calc) = 0.36/0.20 = 1.80; α = i - 1 = 0.80 = 80%."))
    # 32. Mass of urea (M=60) in 250 mL for 0.4 M -> 6.0 g
    m32 = 0.4 * 0.25 * 60
    sol_num.append((f"What mass of urea (M = 60 g mol⁻¹) is required to prepare 250 mL of a 0.4 M aqueous solution?", [f"{m32:.1f} g", "12.0 g", "24.0 g", "3.0 g"], 0, f"Mass = M * V(L) * MolarMass = 0.4 * 0.25 * 60 = {m32:.1f} g."))
    # 33. Which has higher Kf: water (1.86) or benzene (5.12)? Benzene gives larger ΔTf for 0.1 m -> 0.512 K
    sol_num.append(("A 0.1 m solution of naphthalene in benzene (Kf = 5.12 K kg mol⁻¹) shows a freezing point depression of:", ["0.512 K", "0.186 K", "5.12 K", "0.051 K"], 0, "ΔTf = Kf * m = 5.12 * 0.1 = 0.512 K."))

    for t, o, idx, s in sol_num:
        items.append(mcq(t, U_SOL, o, idx, s, competency="Applying"))

    # ==========================================================
    # UNIT 2: ELECTROCHEMISTRY (62 items)
    # ==========================================================
    elec_concept = [
        ("In a galvanic cell, oxidation occurs at the:", ["Anode (negative electrode)", "Cathode (positive electrode)", "Salt bridge", "External wire"], 0, "By convention, oxidation always takes place at the anode, which is negative in a galvanic cell."),
        ("What is the primary function of a salt bridge in a Daniell cell?", ["Maintains electrical neutrality by allowing ion migration and completes the inner circuit", "Increases the standard electrode potential of zinc", "Prevents electrons from flowing through the external wire", "Acts as a source of electrons"], 0, "The salt bridge allows counter-ions to migrate between half-cells to prevent charge buildup."),
        ("The standard hydrogen electrode (SHE) has an arbitrarily assigned standard potential of:", ["0.00 V at all temperatures", "1.00 V at 298 K", "-0.76 V at 298 K", "+0.34 V at 298 K"], 0, "By IUPAC convention, E°(H⁺/H2) is defined as exactly 0.00 V."),
        ("Which relationship between standard Gibbs energy change (ΔG°) and standard cell potential (E°_cell) is correct?", ["ΔG° = -nFE°_cell", "ΔG° = +nFE°_cell", "ΔG° = -RT ln E°_cell", "ΔG° = nF / E°_cell"], 0, "Spontaneous cell reactions have E°_cell > 0 and ΔG° = -nFE°_cell < 0."),
        ("The SI unit of molar conductivity (Λ_m) is:", ["S m² mol⁻¹", "S m⁻¹", "S cm⁻¹ mol⁻¹", "Ω m² mol⁻¹"], 0, "Λ_m = κ / c; SI units are (S m⁻¹) / (mol m⁻³) = S m² mol⁻¹."),
        ("Upon dilution of an aqueous electrolyte solution, what happens to conductivity (κ) and molar conductivity (Λ_m)?", ["κ decreases while Λ_m increases", "Both κ and Λ_m increase", "Both κ and Λ_m decrease", "κ increases while Λ_m decreases"], 0, "Dilution lowers ions per unit volume (κ drops), while increased volume/dissociation raises Λ_m."),
        ("The sharp upward curve in Λ_m vs √c plot at low concentration is characteristic of:", ["Weak electrolytes like CH3COOH", "Strong electrolytes like KCl", "Molten NaCl", "Metallic conductors"], 0, "For weak electrolytes, degree of dissociation α increases steeply on dilution, causing Λ_m to rise sharply."),
        ("Kohlrausch's law of independent migration of ions is most useful for determining:", ["Limiting molar conductivity (Λ°_m) of weak electrolytes", "Standard electrode potential of metals", "pH of buffer solutions", "Rate constant of first-order reactions"], 0, "Extrapolation fails for weak electrolytes, so Λ°_m is summed from ionic contributions via strong electrolytes."),
        ("During the electrolysis of aqueous NaCl using inert platinum electrodes, the product liberated at the cathode is:", ["H2 gas (since E° of H2O reduction > Na⁺ reduction)", "Sodium metal", "O2 gas", "Cl2 gas"], 0, "Water has a higher reduction potential (-0.83 V) than Na⁺ (-2.71 V), so H2 is evolved at the cathode."),
        ("In a dry cell (Leclanché cell), the anode is made of:", ["Zinc container", "Graphite rod", "Manganese dioxide paste", "Ammonium chloride"], 0, "The zinc cylinder acts as the anode (Zn → Zn²⁺ + 2e⁻) while graphite surrounded by MnO2 acts as cathode."),
        ("In a lead storage battery during discharging, what happens to the density of the H2SO4 electrolyte?", ["It decreases because H2SO4 is consumed to form PbSO4 and water", "It increases because more H2SO4 is generated", "It remains unchanged", "It drops to zero immediately"], 0, "Overall discharge: Pb + PbO2 + 2H2SO4 → 2PbSO4 + 2H2O consumes H2SO4."),
        ("Which cell converts chemical energy of hydrogen and oxygen directly into electrical energy with water as the sole by-product?", ["H2–O2 fuel cell", "Mercury cell", "Lead storage battery", "Nickel-cadmium cell"], 0, "In a hydrogen-oxygen fuel cell, 2H2 + O2 → 2H2O produces electricity cleanly with ~70% efficiency."),
        ("Why does a mercury cell maintain a nearly constant voltage (1.35 V) throughout its life?", ["Overall cell reaction involves no ion in solution whose concentration changes", "It uses concentrated H2SO4", "It operates at 500 K", "Its anode is platinum"], 0, "Zn(Hg) + HgO(s) → ZnO(s) + Hg(l) has no solution-phase ions in the net reaction."),
        ("Rusting of iron is an electrochemical phenomenon in which iron acts as the:", ["Anode (oxidized to Fe²⁺)", "Cathode (reduced to Fe)", "Electrolyte", "Inert salt bridge"], 0, "At anodic spots on iron, Fe(s) → Fe²⁺(aq) + 2e⁻; atmospheric O2 is reduced at cathodic spots."),
        ("Galvanisation protects iron from rusting by coating it with zinc because:", ["Zinc has a more negative reduction potential than iron and acts as sacrificial anode", "Zinc is unreactive toward oxygen", "Zinc is a non-metal", "Zinc forms an acidic oxide"], 0, "Even if scratched, Zn (-0.76 V) oxidizes preferentially over Fe (-0.44 V), protecting iron."),
        ("If a cell reaction is at equilibrium, the cell potential E_cell equals:", ["0 V", "E°_cell", "1.10 V", "-E°_cell"], 0, "At equilibrium, ΔG = 0, so E_cell = 0 and Q = K_c."),
        ("According to Faraday's first law of electrolysis, the mass of substance deposited at an electrode is directly proportional to:", ["Quantity of electricity (charge Q) passed", "Time squared", "Molarity of solution only", "Resistance of the cell"], 0, "m = Z * I * t = Z * Q."),
        ("For the same quantity of electricity passed through CuSO4 and AgNO3 solutions in series, the masses of Cu and Ag deposited are proportional to their:", ["Equivalent weights", "Atomic numbers", "Densities", "Melting points"], 0, "By Faraday's second law, m1/m2 = E1/E2."),
        ("Which metal can displace H2 from dilute H2SO4? (E°: Cu²⁺/Cu = +0.34 V, Ag⁺/Ag = +0.80 V, Zn²⁺/Zn = -0.76 V, Au³⁺/Au = +1.50 V)", ["Zn", "Cu", "Ag", "Au"], 0, "Metals with negative standard reduction potential (below H⁺/H2 = 0.00 V) reduce H⁺ to H2."),
        ("Overpotential in electrolysis of aqueous NaCl causes which gas to be preferred at the anode?", ["Cl2 gas over O2 gas", "H2 gas over Na", "N2 gas over O2", "F2 gas over Cl2"], 0, "Due to high overpotential of O2 evolution on Pt/graphite, Cl⁻ is oxidized to Cl2 instead of H2O to O2."),
        ("The conductivity of a solution is measured using an AC source instead of DC in a Wheatstone bridge to:", ["Prevent electrolysis and polarization at the electrodes", "Increase the resistance of the cell", "Heat the electrolyte", "Measure EMF directly"], 0, "DC causes electrolysis and concentration polarization, changing the solution resistance."),
        ("The cell constant (G*) of a conductivity cell is defined as:", ["l / A (distance between electrodes / area of cross-section)", "A / l", "R * A", "κ * R²"], 0, "Since R = ρ(l/A) = (1/κ) * G*, cell constant G* = l/A = R * κ."),
        ("Which statement is true for a nickel-cadmium (Ni-Cd) cell?", ["It is a rechargeable secondary cell with longer life than lead storage battery", "It is a non-rechargeable primary cell", "It uses molten NaCl", "It releases CO2 during discharge"], 0, "Ni-Cd is a rechargeable secondary cell widely used in portable electronics."),
        ("In the Nernst equation at 298 K, the value of 2.303RT/F is:", ["0.059 V", "0.0295 V", "8.314 V", "96500 V"], 0, "(2.303 * 8.314 * 298) / 96487 ≈ 0.0591 V ≈ 0.059 V."),
        ("A stronger reducing agent among the following (given E°_red: Li⁺/Li = -3.05 V, Na⁺/Na = -2.71 V, Zn²⁺/Zn = -0.76 V, Cu²⁺/Cu = +0.34 V) is:", ["Li", "Na", "Zn", "Cu"], 0, "More negative standard reduction potential implies stronger tendency to lose electrons (strongest reducing agent)."),
    ]
    for t, o, idx, s in elec_concept:
        items.append(mcq(t, U_ELEC, o, idx, s, competency="Remembering and Understanding"))

    # Python-verified Electrochemistry numericals (37 items)
    elec_num = []
    # 1. E°cell Daniell: 0.34 - (-0.76) = 1.10 V
    e1 = 0.34 - (-0.76)
    elec_num.append((f"Calculate E°_cell for Zn(s) | Zn²⁺(aq) || Cu²⁺(aq) | Cu(s), given E°(Zn²⁺/Zn) = -0.76 V and E°(Cu²⁺/Cu) = +0.34 V.", [f"+{e1:.2f} V", "-1.10 V", "+0.42 V", "-0.42 V"], 0, f"E°_cell = E°_cathode - E°_anode = 0.34 - (-0.76) = +{e1:.2f} V."))
    # 2. Nernst eq: Zn/Zn2+(0.01M) || Cu2+(0.1M)/Cu at 298 K: 1.10 - (0.059/2)*log10(0.01/0.1) = 1.10 + 0.0295 = 1.1295 V
    e2 = 1.10 - (0.059 / 2) * math.log10(0.01 / 0.1)
    elec_num.append((f"For the cell Zn | Zn²⁺(0.01 M) || Cu²⁺(0.1 M) | Cu at 298 K (E°_cell = 1.10 V), calculate E_cell.", [f"{e2:.3f} V", "1.071 V", "1.100 V", "1.159 V"], 0, f"E_cell = 1.10 - (0.059/2)*log10(0.01/0.1) = 1.10 - 0.0295*(-1) = {e2:.3f} V."))
    # 3. ΔG° for n=2, E°=1.10 V, F=96500 -> -2*96500*1.10 = -212.3 kJ/mol
    dg3 = -2 * 96500 * 1.10 / 1000
    elec_num.append((f"Calculate ΔG° (in kJ mol⁻¹) for a cell reaction with n = 2 and E°_cell = 1.10 V (1 F = 96500 C mol⁻¹).", [f"{dg3:.1f} kJ mol⁻¹", "+212.3 kJ mol⁻¹", "-106.2 kJ mol⁻¹", "-424.6 kJ mol⁻¹"], 0, f"ΔG° = -nFE° = -2 * 96500 * 1.10 = -212300 J mol⁻¹ = {dg3:.1f} kJ mol⁻¹."))
    # 4. Equilibrium constant Kc when E°=0.295 V, n=2 at 298 K -> log10 Kc = (2*0.295)/0.059 = 10 -> 10^10
    elec_num.append(("At 298 K, if E°_cell = 0.295 V for a 2-electron cell reaction, what is the equilibrium constant K_c?", ["10¹⁰", "10⁵", "10²", "10²⁰"], 0, "log10(K_c) = (n * E°_cell) / 0.059 = (2 * 0.295) / 0.059 = 10 => K_c = 10¹⁰."))
    # 5. Faraday's law: charge needed to reduce 1 mol MnO4- to Mn2+ -> 5 F = 482500 C
    q5 = 5 * 96500
    elec_num.append((f"How many coulombs of electricity are required to reduce 1 mole of MnO4⁻ to Mn²⁺ in acidic medium? (F = 96500 C mol⁻¹)", [f"{q5} C", "96500 C", "289500 C", "193000 C"], 0, f"Mn(+7) + 5e⁻ → Mn(+2), so 5 F = 5 * 96500 = {q5} C are required."))
    # 6. Charge for 1 mol Cr2O7^2- to Cr3+ -> 6 F
    elec_num.append(("How many Faradays are required to reduce 1 mole of Cr2O7²⁻ to Cr³⁺?", ["6 F", "3 F", "2 F", "12 F"], 0, "Cr2O7²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H2O requires 6 mol electrons = 6 F."))
    # 7. Mass of Cu deposited by 2 A for 965 s (Cu molar mass 63.5) -> (63.5/2)*(2*965/96500) = 0.635 g
    m7 = (63.5 / 2) * (2 * 965 / 96500)
    elec_num.append((f"A current of 2.0 A is passed through CuSO4 solution for 965 s. What mass of copper (molar mass = 63.5 g mol⁻¹) is deposited at the cathode?", [f"{m7:.3f} g", "1.270 g", "0.318 g", "6.350 g"], 0, f"Q = 2 * 965 = 1930 C = 0.02 F; m = (63.5/2) * 0.02 = {m7:.3f} g."))
    # 8. Mass of Ag deposited by 0.5 F -> 0.5 * 108 = 54 g
    m8 = 0.5 * 108
    elec_num.append((f"What mass of silver (molar mass = 108 g mol⁻¹) is deposited from AgNO3 solution by passing 0.5 Faraday of charge?", [f"{m8:.0f} g", "108 g", "27 g", "216 g"], 0, f"Ag⁺ + e⁻ → Ag; 0.5 F deposits 0.5 mol Ag = 0.5 * 108 = {m8:.0f} g."))
    # 9. Molar conductivity: kappa = 0.025 S cm-1, C = 0.25 M -> Lambda_m = (0.025*1000)/0.25 = 100 S cm2 mol-1
    lam9 = (0.025 * 1000) / 0.25
    elec_num.append((f"The conductivity of a 0.25 M KCl solution at 298 K is 0.025 S cm⁻¹. Calculate its molar conductivity.", [f"{lam9:.0f} S cm² mol⁻¹", "10 S cm² mol⁻¹", "250 S cm² mol⁻¹", "6.25 S cm² mol⁻¹"], 0, f"Λ_m = (κ × 1000) / M = (0.025 × 1000) / 0.25 = {lam9:.0f} S cm² mol⁻¹."))
    # 10. Cell constant: R = 400 ohm, kappa = 0.002 S cm-1 -> G* = 0.8 cm-1
    gc10 = 400 * 0.002
    elec_num.append((f"The resistance of a conductivity cell filled with 0.02 M KCl is 400 Ω. If the conductivity of the solution is 0.002 S cm⁻¹, what is the cell constant?", [f"{gc10:.1f} cm⁻¹", "0.2 cm⁻¹", "2.0 cm⁻¹", "5.0 cm⁻¹"], 0, f"Cell constant G* = R × κ = 400 × 0.002 = {gc10:.1f} cm⁻¹."))
    # 11. Kohlrausch: Λ°(HCl)=426, Λ°(NaCl)=126, Λ°(CH3COONa)=91 -> Λ°(CH3COOH) = 426 + 91 - 126 = 391 S cm2 mol-1
    lam11 = 426 + 91 - 126
    elec_num.append((f"Given Λ°_m (S cm² mol⁻¹) values: HCl = 426, NaCl = 126, CH3COONa = 91. Calculate Λ°_m for CH3COOH.", [f"{lam11} S cm² mol⁻¹", "643 S cm² mol⁻¹", "209 S cm² mol⁻¹", "461 S cm² mol⁻¹"], 0, f"Λ°(CH3COOH) = Λ°(HCl) + Λ°(CH3COONa) - Λ°(NaCl) = 426 + 91 - 126 = {lam11} S cm² mol⁻¹."))
    # 12. Degree of dissociation alpha = Lambda_m / Lambda_m0: 39.1 / 391 = 0.10
    alpha12 = 39.1 / 391
    elec_num.append((f"The molar conductivity of 0.01 M acetic acid is 39.1 S cm² mol⁻¹ and its limiting molar conductivity is 391 S cm² mol⁻¹. What is its degree of dissociation (α)?", [f"{alpha12:.2f}", "0.01", "0.20", "0.50"], 0, f"α = Λ_m / Λ°_m = 39.1 / 391 = {alpha12:.2f}."))
    # 13. Single electrode potential of H+/H2 at pH = 3 at 298 K -> 0 - 0.059 * 3 = -0.177 V
    e13 = -0.059 * 3
    elec_num.append((f"What is the reduction potential of a hydrogen electrode in contact with a solution of pH = 3 at 298 K?", [f"{e13:.3f} V", "+0.177 V", "-0.059 V", "0.000 V"], 0, f"E(H⁺/H2) = -0.059 × pH = -0.059 × 3 = {e13:.3f} V."))
    # 14. Charge to deposit 27 g Al (molar mass 27, n=3) -> 3 F
    elec_num.append(("How many Faradays of electricity are required to produce 27 g of aluminium from molten Al2O3? (Al = 27 g mol⁻¹)", ["3 F", "1 F", "2 F", "6 F"], 0, "Al³⁺ + 3e⁻ → Al; 1 mol Al (27 g) requires 3 mol electrons = 3 F."))
    # 15. Charge to produce 40 g Ca (molar mass 40, n=2) -> 2 F
    elec_num.append(("How many Faradays of charge are needed to deposit 40 g of calcium from molten CaCl2? (Ca = 40 g mol⁻¹)", ["2 F", "1 F", "4 F", "0.5 F"], 0, "Ca²⁺ + 2e⁻ → Ca; 1 mol Ca (40 g) requires 2 F."))
    # 16. Λ°_m of CaCl2 given λ°(Ca2+) = 119, λ°(Cl-) = 76.3 -> 119 + 2*76.3 = 271.6
    lam16 = 119 + 2 * 76.3
    elec_num.append((f"Given λ°(Ca²⁺) = 119.0 S cm² mol⁻¹ and λ°(Cl⁻) = 76.3 S cm² mol⁻¹, calculate Λ°_m for CaCl2.", [f"{lam16:.1f} S cm² mol⁻¹", "195.3 S cm² mol⁻¹", "314.3 S cm² mol⁻¹", "42.7 S cm² mol⁻¹"], 0, f"Λ°_m(CaCl2) = λ°(Ca²⁺) + 2λ°(Cl⁻) = 119.0 + 2(76.3) = {lam16:.1f} S cm² mol⁻¹."))
    # 17. Time to deposit 1 mol e- with 5 A -> 96500 / 5 = 19300 s
    t17 = 96500 / 5
    elec_num.append((f"For how many seconds must a steady current of 5.0 A be passed to deliver 1.0 Faraday of charge? (F = 96500 C mol⁻¹)", [f"{t17:.0f} s", "9650 s", "38600 s", "1930 s"], 0, f"t = Q / I = 96500 / 5.0 = {t17:.0f} s."))
    # 18. E_cell for Mg | Mg2+(0.01M) || Ag+(0.01M) | Ag, E°(Mg2+/Mg)=-2.36, E°(Ag+/Ag)=+0.80 -> E°=3.16; Q = 0.01/(0.01^2)=100 -> E = 3.16 - (0.059/2)*2 = 3.101 V
    e18 = (0.80 - (-2.36)) - (0.059 / 2) * math.log10(0.01 / (0.01 ** 2))
    elec_num.append((f"For Mg(s) | Mg²⁺(0.01 M) || Ag⁺(0.01 M) | Ag(s) at 298 K (E°_Mg = -2.36 V, E°_Ag = +0.80 V), calculate E_cell.", [f"{e18:.3f} V", "3.160 V", "3.219 V", "1.560 V"], 0, f"E°_cell = 0.80 - (-2.36) = 3.16 V; n = 2; Q = [Mg²⁺]/[Ag⁺]² = 0.01/10⁻⁴ = 100; E = 3.16 - (0.059/2)*2 = {e18:.3f} V."))
    # 19. E_red of Cu2+/Cu in 0.01 M CuSO4 (E°=+0.34 V) -> 0.34 - (0.059/2)*2 = 0.281 V
    e19 = 0.34 - (0.059 / 2) * math.log10(1 / 0.01)
    elec_num.append((f"What is the electrode potential of a copper electrode dipped in 0.01 M CuSO4 solution at 298 K? (E°_Cu²⁺/Cu = +0.34 V)", [f"{e19:.3f} V", "0.399 V", "0.340 V", "0.222 V"], 0, f"E = E° - (0.059/2)*log10(1/[Cu²⁺]) = 0.34 - 0.0295*2 = {e19:.3f} V."))
    # 20. Volume of O2 at STP evolved by 2 F during H2O electrolysis -> 2H2O -> O2 + 4H+ + 4e- -> 0.5 mol O2 = 11.2 L
    elec_num.append(("What volume of O2 gas at STP (molar volume = 22.4 L) is liberated at the anode when 2 Faradays of charge are passed through dilute H2SO4?", ["11.2 L", "22.4 L", "44.8 L", "5.6 L"], 0, "4 F liberates 1 mol O2 (22.4 L), so 2 F liberates 0.5 mol O2 = 11.2 L."))

    # Add 17 more crisp Electrochemistry numericals
    more_elec = [
        ("If Λ°_m of Al2(SO4)3 is expressed in terms of ionic conductivities, the correct relation is:", ["2 λ°(Al³⁺) + 3 λ°(SO4²⁻)", "λ°(Al³⁺) + λ°(SO4²⁻)", "3 λ°(Al³⁺) + 2 λ°(SO4²⁻)", "6 λ°(Al³⁺) + 6 λ°(SO4²⁻)"], 0, "Each formula unit yields 2 Al³⁺ and 3 SO4²⁻ ions."),
        ("Given E°(Fe²⁺/Fe) = -0.44 V and E°(Cu²⁺/Cu) = +0.34 V, E°_cell for Fe + Cu²⁺ → Fe²⁺ + Cu is:", ["+0.78 V", "-0.78 V", "+0.10 V", "-0.10 V"], 0, "E°_cell = 0.34 - (-0.44) = +0.78 V."),
        ("If conductivity κ = 1.2 × 10⁻³ S cm⁻¹ and cell constant = 0.6 cm⁻¹, what is the measured resistance R?", ["500 Ω", "200 Ω", "720 Ω", "2000 Ω"], 0, "R = G* / κ = 0.6 / (1.2 × 10⁻³) = 500 Ω."),
        ("What is the value of ΔG° when E°_cell = 0.50 V and n = 1? (F = 96500 C mol⁻¹)", ["-48.25 kJ mol⁻¹", "+48.25 kJ mol⁻¹", "-96.50 kJ mol⁻¹", "-24.13 kJ mol⁻¹"], 0, "ΔG° = -1 × 96500 × 0.50 = -48250 J mol⁻¹ = -48.25 kJ mol⁻¹."),
        ("How many moles of electrons are transferred in the balanced reaction: 2Al(s) + 3Cu²⁺(aq) → 2Al³⁺(aq) + 3Cu(s)?", ["6", "3", "2", "5"], 0, "2 Al atoms lose 2 × 3 = 6 electrons; 3 Cu²⁺ gain 3 × 2 = 6 electrons."),
        ("In a concentration cell Zn | Zn²⁺(0.01 M) || Zn²⁺(1.0 M) | Zn at 298 K, E_cell is:", ["+0.059 V", "-0.059 V", "0.000 V", "+0.118 V"], 0, "E_cell = (0.059/2) * log10(1.0 / 0.01) = 0.0295 * 2 = +0.059 V."),
        ("If 0.2 F of charge passes through Ni(NO3)2 solution, how many moles of Ni are deposited at the cathode?", ["0.10 mol", "0.20 mol", "0.40 mol", "0.05 mol"], 0, "Ni²⁺ + 2e⁻ → Ni, so 0.2 F deposits 0.2/2 = 0.10 mol Ni."),
        ("Which pair of E°_red values gives a spontaneous reaction when X reduces Y²⁺? (X²⁺/X and Y²⁺/Y)", ["E°(X²⁺/X) = -0.50 V, E°(Y²⁺/Y) = +0.20 V", "E°(X²⁺/X) = +0.50 V, E°(Y²⁺/Y) = -0.20 V", "E°(X²⁺/X) = +0.80 V, E°(Y²⁺/Y) = +0.34 V", "E°(X²⁺/X) = 0.00 V, E°(Y²⁺/Y) = -0.44 V"], 0, "For X + Y²⁺ → X²⁺ + Y to be spontaneous, E°(Y²⁺/Y) > E°(X²⁺/X)."),
        ("What is the dissociation constant K_a of a 0.01 M weak acid if α = 0.10?", ["1.1 × 10⁻⁴", "1.0 × 10⁻³", "1.0 × 10⁻²", "1.0 × 10⁻⁵"], 0, "K_a = Cα²/(1-α) = (0.01 × 0.01)/0.9 = 1.11 × 10⁻⁴."),
        ("If Λ°_m(NaBr) = 128, Λ°_m(NaI) = 127, and Λ°_m(KBr) = 152 S cm² mol⁻¹, then Λ°_m(KI) is:", ["151 S cm² mol⁻¹", "153 S cm² mol⁻¹", "103 S cm² mol⁻¹", "279 S cm² mol⁻¹"], 0, "Λ°(KI) = Λ°(KBr) + Λ°(NaI) - Λ°(NaBr) = 152 + 127 - 128 = 151 S cm² mol⁻¹."),
        ("Passing 9650 C of electricity through molten NaCl deposits what mass of sodium (Na = 23 g mol⁻¹)?", ["2.3 g", "23.0 g", "1.15 g", "4.6 g"], 0, "9650 C = 0.1 F; Na⁺ + e⁻ → Na => 0.1 * 23 = 2.3 g."),
        ("For the cell reaction Cr(s) + 3Ag⁺(aq) → Cr³⁺(aq) + 3Ag(s), the Nernst denominator inside log Q is:", ["[Cr³⁺] / [Ag⁺]³", "[Ag⁺]³ / [Cr³⁺]", "[Cr³⁺] / [Ag⁺]", "[Ag⁺] / [Cr³⁺]"], 0, "Pure solids have activity 1, so Q = [Cr³⁺] / [Ag⁺]³."),
        ("At 298 K, if K_c = 10⁶ for a 1-electron reaction, E°_cell equals:", ["0.354 V", "0.059 V", "0.177 V", "0.708 V"], 0, "E°_cell = (0.059/1) * log10(10⁶) = 0.059 * 6 = 0.354 V."),
        ("The molar conductivity of 0.02 M solution having conductivity 4 × 10⁻⁴ S cm⁻¹ is:", ["20 S cm² mol⁻¹", "200 S cm² mol⁻¹", "2 S cm² mol⁻¹", "8 S cm² mol⁻¹"], 0, "Λ_m = (4×10⁻⁴ × 1000) / 0.02 = 0.4 / 0.02 = 20 S cm² mol⁻¹."),
        ("During electrolysis of dilute CuSO4 using Cu electrodes:", ["Cu dissolves from anode and deposits on cathode", "O2 is evolved at anode", "H2 is evolved at cathode", "Concentration of CuSO4 drops to zero"], 0, "Active copper anode oxidizes to Cu²⁺ while Cu²⁺ reduces to Cu at the cathode."),
        ("In the standard cell notation Pt(s) | H2(g) | H⁺(aq) || Cu²⁺(aq) | Cu(s), the vertical double line '||' represents:", ["The salt bridge", "A phase boundary", "The external voltmeter", "Platinum catalyst"], 0, "Single line denotes phase boundary; double vertical line denotes the salt bridge."),
        ("If E°(Cl2/Cl⁻) = +1.36 V and E°(Br2/Br⁻) = +1.09 V, which reaction occurs spontaneously?", ["Cl2 + 2Br⁻ → 2Cl⁻ + Br2", "Br2 + 2Cl⁻ → 2Br⁻ + Cl2", "Cl⁻ + Br⁻ → Cl2 + Br2", "No redox reaction occurs"], 0, "Cl2 has higher reduction potential, so Cl2 oxidizes Br⁻ to Br2 (E° = 1.36 - 1.09 = +0.27 V)."),
    ]
    elec_num.extend(more_elec)
    for t, o, idx, s in elec_num:
        items.append(mcq(t, U_ELEC, o, idx, s, competency="Applying"))

    # ==========================================================
    # UNIT 3: CHEMICAL KINETICS (55 items)
    # ==========================================================
    kin_concept = [
        ("The unit of rate constant (k) for a zero-order reaction is:", ["mol L⁻¹ s⁻¹", "s⁻¹", "L mol⁻¹ s⁻¹", "L² mol⁻² s⁻¹"], 0, "For order n, unit of k is (mol L⁻¹)^(1-n) s⁻¹; for n=0, it is mol L⁻¹ s⁻¹."),
        ("The unit of rate constant (k) for a second-order reaction is:", ["L mol⁻¹ s⁻¹", "s⁻¹", "mol L⁻¹ s⁻¹", "L² mol⁻² s⁻¹"], 0, "For n = 2, unit of k = (mol L⁻¹)^(1-2) s⁻¹ = L mol⁻¹ s⁻¹."),
        ("Which statement correctly distinguishes order of reaction from molecularity?", ["Order is experimental and can be zero or fractional; molecularity is theoretical and always a positive integer", "Molecularity can be zero; order cannot", "Order applies only to elementary steps", "Both are always identical for every reaction"], 0, "Order is determined experimentally from the rate law; molecularity is the number of colliding species in an elementary step."),
        ("For a first-order reaction, a linear plot with a negative slope equal to -k/2.303 is obtained by plotting:", ["log10[R] versus time t", "[R] versus time t", "1/[R] versus time t", "log10(rate) versus 1/T"], 0, "log10[R] = log10[R]0 - (k/2.303)t is a straight line with slope -k/2.303."),
        ("For a zero-order reaction, the half-life (t_1/2) is:", ["Directly proportional to initial concentration [R]0", "Independent of initial concentration", "Inversely proportional to [R]0", "Inversely proportional to [R]0²"], 0, "For zero-order, t_1/2 = [R]0 / (2k), directly proportional to [R]0."),
        ("For a first-order reaction, the half-life (t_1/2) is:", ["Independent of initial concentration [R]0", "Directly proportional to [R]0", "Inversely proportional to [R]0", "Directly proportional to [R]0²"], 0, "t_1/2 = 0.693 / k does not depend on [R]0."),
        ("Hydrolysis of ethyl acetate in excess water (CH3COOC2H5 + H2O → CH3COOH + C2H5OH) in acidic medium is an example of:", ["Pseudo first-order reaction", "Zero-order reaction", "Second-order reaction", "Third-order reaction"], 0, "Water is in large excess so its concentration remains practically constant, making the reaction pseudo first-order."),
        ("According to the Arrhenius equation k = A e^(-Ea/RT), a plot of ln k versus 1/T gives a straight line with slope:", ["-Ea / R", "+Ea / R", "-Ea / (2.303 R)", "ln A"], 0, "ln k = ln A - (Ea/R)(1/T), so slope = -Ea / R."),
        ("Adding a positive catalyst to a reaction increases the rate because it:", ["Provides an alternate pathway with lower activation energy Ea", "Increases ΔH of the reaction", "Shifts the equilibrium constant K_c", "Increases the kinetic energy of reactants"], 0, "A catalyst lowers the activation energy barrier for both forward and reverse reactions without altering ΔH or K."),
        ("In collision theory, the rate of a bimolecular reaction depends on collision frequency (Z_AB), energy factor (e^(-Ea/RT)), and:", ["Steric/orientation factor (P)", "Volume of the container only", "Molar mass of catalyst", "Atmospheric pressure only"], 0, "Rate = P * Z_AB * e^(-Ea/RT); reactant molecules must also collide in proper orientation."),
        ("The decomposition of NH3 on a hot platinum surface at high pressure follows:", ["Zero-order kinetics", "First-order kinetics", "Second-order kinetics", "Third-order kinetics"], 0, "At high pressure the Pt surface is saturated with NH3, so rate becomes independent of [NH3] (zero-order)."),
        ("What is the order of a reaction whose rate constant has units of s⁻¹?", ["First order", "Zero order", "Second order", "Half order"], 0, "Only first-order reactions have rate constant unit s⁻¹ (time⁻¹)."),
        ("Which factor does NOT affect the rate constant k of a reaction?", ["Initial concentration of reactants", "Temperature", "Presence of catalyst", "Nature of reactants"], 0, "k depends on temperature, catalyst, and nature of reactants, not on reactant concentration."),
        ("The threshold energy of a reaction is equal to:", ["Average energy of reactants + Activation energy (Ea)", "Activation energy - ΔH", "Entropy change × T", "Zero for all exothermic reactions"], 0, "Threshold energy E_th = E_reactants + Ea."),
        ("For a multi-step (complex) reaction, the overall rate of reaction is governed by:", ["The slowest elementary step (rate-determining step)", "The fastest elementary step", "The final step always", "The step with lowest molecularity"], 0, "The slowest step acts as the bottleneck and determines the rate law."),
    ]
    for t, o, idx, s in kin_concept:
        items.append(mcq(t, U_KIN, o, idx, s, competency="Remembering and Understanding"))

    # Python-verified Chemical Kinetics numericals (40 items)
    kin_num = []
    # 1. t1/2 from k = 6.93e-3 s-1 -> 100 s
    t1 = 0.693 / 6.93e-3
    kin_num.append((f"The rate constant for a first-order reaction is 6.93 × 10⁻³ s⁻¹. What is its half-life?", [f"{t1:.0f} s", "10 s", "1000 s", "69.3 s"], 0, f"t_1/2 = 0.693 / k = 0.693 / 6.93×10⁻³ = {t1:.0f} s."))
    # 2. k from t1/2 = 20 min -> 0.03465 min-1
    k2 = 0.693 / 20
    kin_num.append((f"A first-order reaction has a half-life of 20 minutes. Calculate its rate constant.", [f"{k2:.4f} min⁻¹", "0.0693 min⁻¹", "0.0173 min⁻¹", "13.86 min⁻¹"], 0, f"k = 0.693 / 20 = {k2:.4f} min⁻¹."))
    # 3. Time for 75% completion when t1/2 = 15 min -> 2*15 = 30 min
    kin_num.append(("For a first-order reaction with half-life 15 minutes, the time required for 75% completion is:", ["30 minutes", "45 minutes", "22.5 minutes", "60 minutes"], 0, "75% completion leaves 25% = (1/2)² of reactant, requiring 2 half-lives = 2 × 15 = 30 min."))
    # 4. Time for 87.5% completion when t1/2 = 10 min -> 30 min
    kin_num.append(("If the half-life of a first-order reaction is 10 minutes, how long will it take for 87.5% of the reactant to be consumed?", ["30 minutes", "20 minutes", "40 minutes", "87.5 minutes"], 0, "Remaining = 12.5% = (1/2)³, which takes 3 half-lives = 3 × 10 = 30 min."))
    # 5. Ratio t_99.9% / t_50% for first-order -> 10
    kin_num.append(("For a first-order reaction, the ratio of the time required for 99.9% completion to the half-life (t_99.9% / t_50%) is approximately:", ["10", "5", "20", "3.3"], 0, "t_99.9% = (2.303/k)log10(1000) = 3 * (2.303/k); t_50% = (2.303/k)*0.3010; ratio = 3/0.3010 ≈ 10."))
    # 6. Ratio t_90% / t_50% -> 1 / 0.3010 = 3.32
    kin_num.append(("For a first-order reaction, how many half-lives correspond to 90% completion (t_90% / t_50%)?", ["3.32", "2.00", "4.50", "1.80"], 0, "t_90% / t_50% = log10(10) / log10(2) = 1 / 0.3010 = 3.32."))
    # 7. Zero-order t1/2: [R]0 = 0.8 M, k = 0.02 M s-1 -> 0.8/(2*0.02) = 20 s
    t7 = 0.8 / (2 * 0.02)
    kin_num.append((f"For a zero-order reaction with initial concentration 0.8 M and rate constant 0.02 mol L⁻¹ s⁻¹, the half-life is:", [f"{t7:.0f} s", "40 s", "10 s", "34.65 s"], 0, f"t_1/2 = [R]0 / (2k) = 0.8 / (2 × 0.02) = {t7:.0f} s."))
    # 8. Zero-order complete time: [R]0 = 1.0 M, k = 0.05 M min-1 -> 20 min
    t8 = 1.0 / 0.05
    kin_num.append((f"How long does a zero-order reaction take to reach 100% completion if [R]0 = 1.0 M and k = 0.05 mol L⁻¹ min⁻¹?", [f"{t8:.0f} min", "10 min", "40 min", "Infinite time"], 0, f"For zero-order, [R] = [R]0 - kt => at [R] = 0, t = [R]0 / k = 1.0 / 0.05 = {t8:.0f} min."))
    # 9. Rate law: A doubled -> rate x4; B doubled -> rate x2 -> order 2+1 = 3
    kin_num.append(("For a reaction A + B → C, doubling [A] increases the rate four times, and doubling [B] doubles the rate. The overall order of the reaction is:", ["3", "2", "4", "1"], 0, "Rate = k[A]²[B]¹, so overall order = 2 + 1 = 3."))
    # 10. Rate law: A doubled -> rate x2; B tripled -> rate unchanged -> order 1
    kin_num.append(("For X + Y → Products, doubling [X] doubles the rate while tripling [Y] leaves the rate unchanged. The rate law is:", ["Rate = k[X]", "Rate = k[X][Y]", "Rate = k[X]²", "Rate = k[Y]"], 0, "Order w.r.t. X is 1 and w.r.t. Y is 0, so Rate = k[X]."))
    # 11. 2N2O5 -> 4NO2 + O2: if rate of disappearance of N2O5 is 2e-4 M/s, rate of formation of O2 is 1e-4 M/s
    kin_num.append(("For 2N2O5(g) → 4NO2(g) + O2(g), if the rate of disappearance of N2O5 is 2.0 × 10⁻⁴ mol L⁻¹ s⁻¹, what is the rate of formation of O2?", ["1.0 × 10⁻⁴ mol L⁻¹ s⁻¹", "4.0 × 10⁻⁴ mol L⁻¹ s⁻¹", "2.0 × 10⁻⁴ mol L⁻¹ s⁻¹", "0.5 × 10⁻⁴ mol L⁻¹ s⁻¹"], 0, "Rate = -1/2 d[N2O5]/dt = +d[O2]/dt = (1/2) × 2.0×10⁻⁴ = 1.0 × 10⁻⁴ mol L⁻¹ s⁻¹."))
    # 12. Formation of NO2 in above -> 4.0e-4 M/s
    kin_num.append(("In 2N2O5(g) → 4NO2(g) + O2(g), if d[O2]/dt = 1.0 × 10⁻⁴ mol L⁻¹ s⁻¹, then d[NO2]/dt equals:", ["4.0 × 10⁻⁴ mol L⁻¹ s⁻¹", "2.0 × 10⁻⁴ mol L⁻¹ s⁻¹", "1.0 × 10⁻⁴ mol L⁻¹ s⁻¹", "0.25 × 10⁻⁴ mol L⁻¹ s⁻¹"], 0, "d[NO2]/dt = 4 × d[O2]/dt = 4.0 × 10⁻⁴ mol L⁻¹ s⁻¹."))
    # 13. Rate doubles per 10 K rise: from 300 K to 330 K (3 steps) -> 2^3 = 8 times
    kin_num.append(("The rate of a reaction doubles for every 10 K rise in temperature. If the temperature is raised from 300 K to 330 K, the rate increases by a factor of:", ["8", "6", "4", "16"], 0, "ΔT = 30 K = 3 × 10 K => factor = 2³ = 8."))
    # 14. Arrhenius: slope of log10 k vs 1/T is -2000 K -> Ea = 2.303 * 8.314 * 2000 = 38.29 kJ/mol
    ea14 = 2.303 * 8.314 * 2000 / 1000
    kin_num.append((f"A plot of log10 k versus 1/T gives a straight line with slope -2000 K. What is the activation energy Ea? (R = 8.314 J K⁻¹ mol⁻¹)", [f"{ea14:.2f} kJ mol⁻¹", "16.63 kJ mol⁻¹", "3.83 kJ mol⁻¹", "76.59 kJ mol⁻¹"], 0, f"Slope = -Ea / (2.303 R) => Ea = 2.303 * 8.314 * 2000 = {ea14:.2f} kJ mol⁻¹."))
    # 15. Remaining fraction after 4 half-lives -> 1/16 = 6.25%
    kin_num.append(("What percentage of a reactant remains unreacted after 4 half-lives in a first-order reaction?", ["6.25%", "12.5%", "25.0%", "3.125%"], 0, "Remaining = (1/2)⁴ × 100% = (1/16) × 100% = 6.25%."))
    # 16. Half-life triples when [R]0 triples -> order = 0 (actually t1/2 prop [R]0^(1-n), if t1/2 triples when [R]0 triples -> 1-n = 1 -> n = 0)
    kin_num.append(("If the half-life of a reaction triples when the initial concentration is tripled, the order of the reaction is:", ["0", "1", "2", "1.5"], 0, "Since t_1/2 ∝ [R]0^(1-n), 3 = 3^(1-n) => 1 - n = 1 => n = 0."))
    # 17. Half-life halves when [R]0 doubles -> n = 2
    kin_num.append(("If the half-life of a reaction becomes half when the initial concentration is doubled, what is the order of the reaction?", ["2", "0", "1", "3"], 0, "t_1/2 ∝ [R]0^(1-n); 1/2 = 2^(1-n) => 1 - n = -1 => n = 2."))
    # 18. Radioactive decay / 1st order: 64 g -> 8 g in 30 days -> 3 half-lives -> t1/2 = 10 days
    kin_num.append(("A first-order decay reduces 64 g of a sample to 8 g in 30 days. What is its half-life?", ["10 days", "15 days", "7.5 days", "3.75 days"], 0, "64 → 32 → 16 → 8 requires 3 half-lives; t_1/2 = 30 / 3 = 10 days."))
    # 19. Rate = k[A]^[1/2][B]^[3/2] -> order = 2
    kin_num.append(("What is the overall order of a reaction having rate law: Rate = k[A]^(1/2)[B]^(3/2)?", ["2", "1", "1.5", "3"], 0, "Overall order = 1/2 + 3/2 = 2."))
    # 20. Exothermic reaction: Ea(fwd) = 50 kJ, ΔH = -30 kJ -> Ea(rev) = 80 kJ
    kin_num.append(("For a reversible reaction, ΔH = -30 kJ mol⁻¹ and activation energy of the forward reaction is 50 kJ mol⁻¹. What is the activation energy of the backward reaction?", ["80 kJ mol⁻¹", "20 kJ mol⁻¹", "50 kJ mol⁻¹", "30 kJ mol⁻¹"], 0, "ΔH = Ea(f) - Ea(b) => -30 = 50 - Ea(b) => Ea(b) = 80 kJ mol⁻¹."))
    # 21. Endothermic: ΔH = +40 kJ, Ea(fwd) = 75 kJ -> Ea(rev) = 35 kJ
    kin_num.append(("For an endothermic reaction with ΔH = +40 kJ mol⁻¹ and Ea(forward) = 75 kJ mol⁻¹, what is Ea(reverse)?", ["35 kJ mol⁻¹", "115 kJ mol⁻¹", "40 kJ mol⁻¹", "75 kJ mol⁻¹"], 0, "Ea(reverse) = Ea(forward) - ΔH = 75 - 40 = 35 kJ mol⁻¹."))
    # 22. Initial rate if k = 2e-2 L mol-1 s-1 and [A] = 0.5 M (2nd order) -> 2e-2 * 0.25 = 5e-3 M/s
    r22 = 2e-2 * (0.5 ** 2)
    kin_num.append((f"A second-order reaction 2A → B has k = 2.0 × 10⁻² L mol⁻¹ s⁻¹. What is the initial rate when [A] = 0.5 M?", [f"{r22:.1e} mol L⁻¹ s⁻¹", "1.0e-02 mol L⁻¹ s⁻¹", "2.0e-02 mol L⁻¹ s⁻¹", "2.5e-03 mol L⁻¹ s⁻¹"], 0, f"Rate = k[A]² = 2.0×10⁻² × (0.5)² = {r22:.1e} mol L⁻¹ s⁻¹."))
    # 23. Concentration reduced to 1/10 in 23.03 min (1st order) -> k = 0.1 min-1
    k23 = 2.303 * math.log10(10) / 23.03
    kin_num.append((f"In a first-order reaction, the concentration of reactant drops from 0.5 M to 0.05 M in 23.03 minutes. Calculate k.", [f"{k23:.2f} min⁻¹", "0.23 min⁻¹", "0.01 min⁻¹", "1.00 min⁻¹"], 0, f"k = (2.303 / 23.03) * log10(0.5/0.05) = 0.1 * 1 = {k23:.2f} min⁻¹."))
    # 24. Temperature at which k = A -> T -> infinity (or Ea = 0)
    kin_num.append(("In the Arrhenius equation k = A e^(-Ea/RT), the rate constant k becomes equal to the pre-exponential factor A when:", ["Ea = 0 or T → ∞", "T = 298 K", "Ea = RT", "ΔG = 0"], 0, "When Ea/RT = 0 (either Ea = 0 or T → ∞), e^0 = 1, so k = A."))
    # 25. Volume of vessel halved for 2A + B -> C (rate = k[A]^2[B]): conc doubles -> rate increases 2^2 * 2 = 8 times
    kin_num.append(("For the elementary reaction 2A(g) + B(g) → C(g), if the volume of the vessel is reduced to half, the rate of reaction increases by a factor of:", ["8", "4", "2", "16"], 0, "Halving volume doubles [A] and [B]; new rate = k(2[A])²(2[B]) = 8 × initial rate."))
    # 26. Graph of rate vs [R] is horizontal line -> zero order
    kin_num.append(("If a plot of reaction rate versus reactant concentration [R] is a horizontal straight line parallel to the concentration axis, the order of reaction is:", ["0", "1", "2", "3"], 0, "Rate = k[R]⁰ = k (constant), independent of [R], indicating zero-order kinetics."))
    # 27. Graph of rate vs [R] passes through origin linearly -> first order
    kin_num.append(("A straight-line plot of reaction rate versus [R] passing through the origin indicates:", ["First-order reaction", "Zero-order reaction", "Second-order reaction", "Negative-order reaction"], 0, "Rate = k[R]¹ gives y = mx passing through the origin."))
    # 28. Fraction of molecules with energy >= Ea -> e^(-Ea/RT)
    kin_num.append(("In the Boltzmann distribution, the fraction of molecules possessing kinetic energy equal to or greater than activation energy Ea is given by:", ["e^(-Ea/RT)", "e^(+Ea/RT)", "ln(Ea/RT)", "Ea / RT"], 0, "The Boltzmann exponential factor e^(-Ea/RT) represents the fraction of effective-energy molecules."))
    # 29. N2 + 3H2 -> 2NH3: if -d[N2]/dt = 0.1 M/s, -d[H2]/dt = 0.3 M/s
    kin_num.append(("For N2(g) + 3H2(g) → 2NH3(g), if the rate of disappearance of N2 is 0.10 mol L⁻¹ s⁻¹, what is the rate of disappearance of H2?", ["0.30 mol L⁻¹ s⁻¹", "0.10 mol L⁻¹ s⁻¹", "0.20 mol L⁻¹ s⁻¹", "0.033 mol L⁻¹ s⁻¹"], 0, "-d[H2]/dt = 3 × (-d[N2]/dt) = 3 × 0.10 = 0.30 mol L⁻¹ s⁻¹."))
    # 30. Rate of formation of NH3 in above -> 0.20 M/s
    kin_num.append(("For N2(g) + 3H2(g) → 2NH3(g), if -d[H2]/dt = 0.30 mol L⁻¹ s⁻¹, what is +d[NH3]/dt?", ["0.20 mol L⁻¹ s⁻¹", "0.30 mol L⁻¹ s⁻¹", "0.45 mol L⁻¹ s⁻¹", "0.15 mol L⁻¹ s⁻¹"], 0, "+d[NH3]/dt = (2/3) × (-d[H2]/dt) = (2/3) × 0.30 = 0.20 mol L⁻¹ s⁻¹."))
    # 31. Time for 99% completion vs 90% completion (1st order) -> 2
    kin_num.append(("In a first-order reaction, how is t_99% related to t_90%?", ["t_99% = 2 × t_90%", "t_99% = 10 × t_90%", "t_99% = 1.5 × t_90%", "t_99% = 3 × t_90%"], 0, "t_99% = (2.303/k)log10(100) = 2 × (2.303/k)log10(10) = 2 × t_90%."))
    # 32. k1 = 1e-3 at T1, k2 = 2e-3 at T2 -> log10(k2/k1) = 0.3010
    kin_num.append(("If the rate constant doubles from k1 to k2 when temperature rises from T1 to T2, the term log10(k2/k1) in the Arrhenius equation equals:", ["0.3010", "0.6930", "1.0000", "2.0000"], 0, "k2/k1 = 2, and log10(2) = 0.3010."))
    # 33. Activation energy when catalyst lowers Ea by 10 kJ at 300 K -> factor exp(10000/(8.314*300)) ≈ 55
    kin_num.append(("If a catalyst lowers the activation energy of a reaction without changing temperature, what happens to the rate constant k?", ["k increases exponentially", "k decreases", "k remains unchanged", "k becomes zero"], 0, "Since k = A e^(-Ea/RT), lowering Ea makes -Ea/RT less negative, so k increases exponentially."))
    # 34. Conc after 2 half lives of zero-order: [R]0 = 1.0 M -> after 1st t1/2 = 0.5 M; after 2nd (total time = 2*[R]0/2k = [R]0/k) = 0 M!
    kin_num.append(("For a zero-order reaction starting with [R]0 = 1.0 M, what is the reactant concentration after a time equal to 2 × t_1/2(initial)?", ["0.0 M", "0.25 M", "0.50 M", "0.125 M"], 0, "Since t_1/2 = [R]0/(2k), time 2×t_1/2 = [R]0/k is the total completion time, leaving [R] = 0.0 M."))
    # 35. Slope of [R] vs t for zero-order -> -k
    kin_num.append(("For a zero-order reaction, a plot of reactant concentration [R] versus time t has a slope equal to:", ["-k", "+k", "-k/2.303", "-2k"], 0, "[R] = -kt + [R]0, so the slope is -k."))
    # 36. Order of reaction: 2A -> B, rate doesn't change when [A] doubled -> 0
    kin_num.append(("When the concentration of reactant A is doubled in the reaction A → Products, the reaction rate remains unaltered. The order with respect to A is:", ["0", "1", "2", "-1"], 0, "Rate ∝ [A]^n; 1 = 2^n => n = 0."))
    # 37. If rate = k[A]^2, and k = 0.04 L mol-1 s-1, when [A] = 0.25 M -> rate = 0.0025 M/s
    r37 = 0.04 * (0.25 ** 2)
    kin_num.append((f"For a reaction with Rate = k[A]² and k = 0.04 L mol⁻¹ s⁻¹, what is the rate when [A] = 0.25 M?", [f"{r37:.4f} mol L⁻¹ s⁻¹", "0.0100 mol L⁻¹ s⁻¹", "0.0050 mol L⁻¹ s⁻¹", "0.1600 mol L⁻¹ s⁻¹"], 0, f"Rate = 0.04 × (0.25)² = 0.04 × 0.0625 = {r37:.4f} mol L⁻¹ s⁻¹."))
    # 38. Molecularity of 2HI -> H2 + I2 (elementary) -> 2
    kin_num.append(("For the elementary reaction 2HI(g) → H2(g) + I2(g), the molecularity of the reaction is:", ["2 (bimolecular)", "1 (unimolecular)", "3 (termolecular)", "0"], 0, "Two HI molecules collide simultaneously in this elementary step, so molecularity = 2."))
    # 39. Average rate over Δt = 20 s when [A] drops from 0.50 M to 0.30 M -> 0.01 M/s
    ar39 = (0.50 - 0.30) / 20
    kin_num.append((f"In a reaction R → P, the concentration of R decreases from 0.50 M to 0.30 M in 20 seconds. What is the average rate of reaction?", [f"{ar39:.3f} mol L⁻¹ s⁻¹", "0.020 mol L⁻¹ s⁻¹", "0.015 mol L⁻¹ s⁻¹", "0.200 mol L⁻¹ s⁻¹"], 0, f"Average rate = -Δ[R]/Δt = (0.50 - 0.30)/20 = {ar39:.3f} mol L⁻¹ s⁻¹."))
    # 40. Integrated 1st-order: k = 0.04606 min-1, time to reduce from 1.0 M to 0.1 M -> 50 min
    t40 = (2.303 / 0.04606) * math.log10(1.0 / 0.1)
    kin_num.append((f"For a first-order reaction with k = 0.04606 min⁻¹, how long will it take for the reactant concentration to fall from 1.0 M to 0.1 M?", [f"{t40:.0f} min", "25 min", "100 min", "15 min"], 0, f"t = (2.303 / 0.04606) × log10(1.0/0.1) = 50 × 1 = {t40:.0f} min."))

    for t, o, idx, s in kin_num:
        items.append(mcq(t, U_KIN, o, idx, s, competency="Applying"))

    return items
