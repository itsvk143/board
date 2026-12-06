from science_bank.sci_helpers import subj_q

def get_las_part1():
    items = []

    # Chemistry Ch 1: Chemical Reactions and Equations (12 LAs)
    items.append(subj_q(
        r"(a) Define combination, decomposition, displacement, and double displacement reactions with one balanced equation each. (b) Why is respiration considered an exothermic process?",
        "Chemical Reactions and Equations", r"Four reaction definitions + balanced equations; respiration releases energy from glucose oxidation.",
        r"(a) Combination: $CaO + H_2O \rightarrow Ca(OH)_2$; Decomposition: $CaCO_3 \xrightarrow{\Delta} CaO + CO_2$; Displacement: $Fe + CuSO_4 \rightarrow FeSO_4 + Cu$; Double displacement: $Na_2SO_4 + BaCl_2 \rightarrow BaSO_4\downarrow + 2NaCl$. (b) In cells, glucose reacts with $O_2$ ($C_6H_{12}O_6 + 6O_2 \rightarrow 6CO_2 + 6H_2O + \text{Energy}$), releasing heat/ATP.",
        "4M for four types + equations; 1M for respiration.", "Chemical Reactions", "Easy"
    ))
    items.append(subj_q(
        r"(a) Describe an activity to demonstrate the electrolysis of water, mentioning the role of dilute $H_2SO_4$ and the gas tests at both electrodes. (b) Why is the volume ratio of gases $2:1$? (c) Write the balanced equation.",
        "Chemical Reactions and Equations", r"Dilute $H_2SO_4$ increases conductivity; cathode collects $H_2$ (pop sound), anode collects $O_2$ (relights glowing splinter); ratio $2:1$ from $2H_2O \rightarrow 2H_2 + O_2$.",
        r"(a) Take a plastic mug with two carbon electrodes connected to a $6\text{ V}$ battery, fill with water + few drops of dil. $H_2SO_4$ to make water conducting. Invert water-filled test tubes over electrodes. Test gases: cathode gas burns with pop sound ($H_2$); anode gas makes burning splinter burn brightly ($O_2$). (b) Each $H_2O$ molecule has 2 H atoms per 1 O atom. (c) $2H_2O(l) \xrightarrow{\text{electricity}} 2H_2(g) + O_2(g)$.",
        "3M for activity & tests; 1M for $2:1$ reason; 1M for equation.", "Decomposition Reactions", "Easy"
    ))
    items.append(subj_q(
        r"A metal nitrate 'A' on heating gives a yellow residue 'B', a brown gas 'C', and a colourless gas 'D' that supports combustion. (a) Identify A, B, C, and D. (b) Write the balanced chemical equation. (c) What happens when an aqueous solution of 'A' is mixed with $KI$ solution? Write the equation.",
        "Chemical Reactions and Equations", r"A = $Pb(NO_3)_2$, B = $PbO$, C = $NO_2$, D = $O_2$; yellow precipitate of $PbI_2$ with $KI$.",
        r"(a) $A = Pb(NO_3)_2$, $B = PbO$ (yellow), $C = NO_2$ (brown fumes), $D = O_2$. (b) $2Pb(NO_3)_2(s) \xrightarrow{\Delta} 2PbO(s) + 4NO_2(g) + O_2(g)$. (c) Forms yellow precipitate of lead(II) iodide: $Pb(NO_3)_2(aq) + 2KI(aq) \rightarrow PbI_2(s)\downarrow + 2KNO_3(aq)$.",
        "2M for A, B, C, D; 1.5M for decomposition equation; 1.5M for KI reaction.", "Decomposition Reactions", "Medium"
    ))
    items.append(subj_q(
        r"(a) Define oxidation and reduction in terms of oxygen and hydrogen. (b) Identify the substance oxidised, substance reduced, oxidising agent, and reducing agent in: (i) $CuO + H_2 \rightarrow Cu + H_2O$, (ii) $Fe_2O_3 + 2Al \rightarrow 2Fe + Al_2O_3$.",
        "Chemical Reactions and Equations", r"(i) $H_2$ oxidised, $CuO$ reduced; (ii) $Al$ oxidised, $Fe_2O_3$ reduced.",
        r"(a) Oxidation: gain of $O$ or loss of $H$; Reduction: loss of $O$ or gain of $H$. (b)(i) $H_2$ oxidised (reducing agent), $CuO$ reduced (oxidising agent). (ii) $Al$ oxidised (reducing agent), $Fe_2O_3$ reduced (oxidising agent).",
        "1M for definitions; 2M for (i); 2M for (ii).", "Oxidation and Reduction", "Easy"
    ))
    items.append(subj_q(
        r"(a) What is corrosion? Write the chemical name of rust and explain two methods to prevent rusting of iron. (b) What is rancidity? State three practical methods used in the food industry to prevent rancidity.",
        "Chemical Reactions and Equations", r"Corrosion: slow eating away of metals by air/moisture; Rust = hydrated $Fe_2O_3\cdot xH_2O$; Rancidity: oxidation of fats/oils.",
        r"(a) Corrosion degrades metal surfaces; rust is hydrated iron(III) oxide ($Fe_2O_3\cdot xH_2O$). Prevented by galvanisation (zinc coating) and painting/alloying. (b) Rancidity causes foul smell/taste in fatty foods; prevented by (1) nitrogen flushing in chip packets, (2) adding antioxidants (BHA/BHT), (3) airtight/refrigerated storage.",
        "2.5M for corrosion; 2.5M for rancidity.", "Corrosion and Rancidity", "Easy"
    ))
    items.append(subj_q(
        r"Translate the following statements into balanced chemical equations and classify each reaction: (a) Hydrogen gas combines with nitrogen to form ammonia. (b) Hydrogen sulphide gas burns in air to give water and sulphur dioxide. (c) Barium chloride reacts with aluminium sulphate to give aluminium chloride and a precipitate of barium sulphate. (d) Potassium metal reacts with water to give potassium hydroxide and hydrogen gas.",
        "Chemical Reactions and Equations", r"Four balanced equations with types.",
        r"(a) $3H_2 + N_2 \rightarrow 2NH_3$ (Combination); (b) $2H_2S + 3O_2 \rightarrow 2H_2O + 2SO_2$ (Redox/Combustion); (c) $3BaCl_2 + Al_2(SO_4)_3 \rightarrow 2AlCl_3 + 3BaSO_4\downarrow$ (Double displacement); (d) $2K + 2H_2O \rightarrow 2KOH + H_2$ (Displacement).",
        "1.25M per equation + type.", "Balancing Chemical Equations", "Medium"
    ))
    items.append(subj_q(
        r"(a) Describe what happens when a clean iron nail is immersed in copper sulphate solution for 30 minutes. Write the balanced equation and explain the colour changes. (b) What would happen if a copper strip were placed in ferrous sulphate solution instead? Why?",
        "Chemical Reactions and Equations", r"Blue solution turns pale green ($FeSO_4$) and reddish-brown Cu coats the nail; no reaction with Cu in $FeSO_4$.",
        r"(a) Iron displaces copper: $Fe(s) + CuSO_4(aq) \rightarrow FeSO_4(aq) + Cu(s)$. Blue $CuSO_4$ turns pale green $FeSO_4$, and reddish-brown Cu deposits on the nail. (b) No reaction occurs because Cu is less reactive than Fe and cannot displace Fe from $FeSO_4$.",
        "3M for (a); 2M for (b).", "Displacement Reactions", "Easy"
    ))
    items.append(subj_q(
        r"Explain photolytic decomposition with two balanced chemical equations ($AgCl$ and $AgBr$). State one major practical application of these reactions, and explain why these compounds are stored in dark amber bottles.",
        "Chemical Reactions and Equations", r"$2AgCl \xrightarrow{\text{sunlight}} 2Ag + Cl_2$, $2AgBr \xrightarrow{\text{sunlight}} 2Ag + Br_2$; used in black-and-white photography.",
        r"$2AgCl(s) \xrightarrow{\text{sunlight}} 2Ag(s) + Cl_2(g)$ and $2AgBr(s) \xrightarrow{\text{sunlight}} 2Ag(s) + Br_2(g)$. White $AgCl$ turns grey as metallic silver forms. Used in black-and-white photography. Stored in dark bottles to block sunlight and prevent unwanted decomposition.",
        "2M for equations; 1.5M for application; 1.5M for dark bottles.", "Decomposition Reactions", "Easy"
    ))
    items.append(subj_q(
        r"(a) Distinguish between exothermic and endothermic reactions with two balanced equations for each. (b) A student mixes $Ba(OH)_2$ and $NH_4Cl$ in a test tube and touches the base. What will she feel, and why?",
        "Chemical Reactions and Equations", r"Definitions + 4 equations; test tube feels cold (endothermic).",
        r"(a) Exothermic releases heat: $C + O_2 \rightarrow CO_2 + \text{heat}$; $CaO + H_2O \rightarrow Ca(OH)_2 + \text{heat}$. Endothermic absorbs heat: $CaCO_3 \xrightarrow{\Delta} CaO + CO_2$; $N_2 + O_2 \xrightarrow{\text{heat}} 2NO$. (b) The base feels cold because the reaction absorbs heat from the surroundings (endothermic).",
        "3M for (a); 2M for (b).", "Exothermic and Endothermic Reactions", "Easy"
    ))
    items.append(subj_q(
        r"A silvery-white ribbon 'X' burns in oxygen with a dazzling white flame to form a white ash 'Y'. When 'Y' is dissolved in water, it forms a solution 'Z' that turns red litmus blue. (a) Identify X, Y, Z. (b) Write balanced equations for both steps. (c) Why is X cleaned with sandpaper before burning?",
        "Chemical Reactions and Equations", r"X = $Mg$, Y = $MgO$, Z = $Mg(OH)_2$; basic oxide solution.",
        r"(a) $X = Mg$, $Y = MgO$, $Z = Mg(OH)_2$. (b) $2Mg + O_2 \rightarrow 2MgO$; $MgO + H_2O \rightarrow Mg(OH)_2$. (c) Sandpaper removes the protective layer of magnesium oxide/carbonate so Mg burns readily.",
        "1.5M for X, Y, Z; 2M for equations; 1.5M for cleaning.", "Combination Reactions", "Easy"
    ))
    items.append(subj_q(
        r"(a) Why must a chemical equation be balanced? (b) Balance the following five equations: (i) $Na + H_2O \rightarrow NaOH + H_2$, (ii) $Ca(OH)_2 + CO_2 \rightarrow CaCO_3 + H_2O$, (iii) $Fe_2O_3 + CO \rightarrow Fe + CO_2$, (iv) $Zn + AgNO_3 \rightarrow Zn(NO_3)_2 + Ag$, (v) $Al(OH)_3 \rightarrow Al_2O_3 + H_2O$.",
        "Chemical Reactions and Equations", r"Law of conservation of mass + five balanced equations.",
        r"(a) To satisfy Law of Conservation of Mass. (b)(i) $2Na + 2H_2O \rightarrow 2NaOH + H_2$; (ii) $Ca(OH)_2 + CO_2 \rightarrow CaCO_3 + H_2O$; (iii) $Fe_2O_3 + 3CO \rightarrow 2Fe + 3CO_2$; (iv) $Zn + 2AgNO_3 \rightarrow Zn(NO_3)_2 + 2Ag$; (v) $2Al(OH)_3 \rightarrow Al_2O_3 + 3H_2O$.",
        "1M for (a); 4M for (b) (0.8M each).", "Balancing Chemical Equations", "Medium"
    ))
    items.append(subj_q(
        r"Write balanced chemical equations with state symbols for: (a) Heating copper powder in air, (b) Passing $CO_2$ through lime water, (c) Passing excess $CO_2$ through the milky solution from (b), (d) Reacting zinc granules with dilute $H_2SO_4$, (e) Mixing $AgNO_3(aq)$ with $NaCl(aq)$.",
        "Chemical Reactions and Equations", r"Five balanced equations with $(s), (l), (g), (aq)$ state symbols.",
        r"(a) $2Cu(s) + O_2(g) \xrightarrow{\Delta} 2CuO(s)$; (b) $Ca(OH)_2(aq) + CO_2(g) \rightarrow CaCO_3(s) + H_2O(l)$; (c) $CaCO_3(s) + H_2O(l) + CO_2(g) \rightarrow Ca(HCO_3)_2(aq)$; (d) $Zn(s) + H_2SO_4(aq) \rightarrow ZnSO_4(aq) + H_2(g)$; (e) $AgNO_3(aq) + NaCl(aq) \rightarrow AgCl(s) + NaNO_3(aq)$.",
        "1M for each balanced equation with state symbols.", "Writing Chemical Equations", "Medium"
    ))

    # Chemistry Ch 2: Acids, Bases and Salts (12 LAs)
    items.append(subj_q(
        r"(a) Describe an activity with a labelled setup to show the reaction of zinc granules with dilute sulphuric acid and the test for the gas evolved. (b) Write the balanced equation for this reaction and also for zinc reacting with warm $NaOH$ solution.",
        "Acids, Bases and Salts", r"Hydrogen gas evolves and burns with a pop sound; $Zn + H_2SO_4 \rightarrow ZnSO_4 + H_2$; $Zn + 2NaOH \rightarrow Na_2ZnO_2 + H_2$.",
        r"(a) Place zinc granules in a test tube with dil. $H_2SO_4$; pass evolved gas through soap solution to form gas-filled bubbles. Bring a burning candle near a bubble: it burns with a 'pop' sound, confirming $H_2$. (b) $Zn + H_2SO_4 \rightarrow ZnSO_4 + H_2\uparrow$; $Zn + 2NaOH \rightarrow Na_2ZnO_2 + H_2\uparrow$.",
        "3M for activity & pop test; 2M for both equations.", "Reactions of Acids", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain the chlor-alkali process with a balanced chemical equation, naming the products at cathode, anode, and near cathode. (b) State two industrial uses each of chlorine and sodium hydroxide.",
        "Acids, Bases and Salts", r"$2NaCl + 2H_2O \rightarrow 2NaOH + Cl_2 + H_2$; Anode: $Cl_2$, Cathode: $H_2$, Near cathode: $NaOH$.",
        r"(a) Electrolysis of brine ($NaCl(aq)$): $2NaCl(aq) + 2H_2O(l) \rightarrow 2NaOH(aq) + Cl_2(g) + H_2(g)$. $Cl_2$ forms at anode, $H_2$ at cathode, $NaOH$ near cathode. (b) $Cl_2$: water treatment/disinfectants, PVC/bleaching powder; $NaOH$: soaps/detergents, paper making/degreasing metals.",
        "3M for process & equation; 2M for uses.", "Common Salts", "Easy"
    ))
    items.append(subj_q(
        r"A dry white salt 'X' is used in making crispy pakoras and as an antacid. (a) Identify 'X' and write its chemical formula. (b) Write the equation for preparing 'X' from common salt. (c) What happens when 'X' is heated? (d) How is washing soda prepared from the product of (c)? Write the equation.",
        "Acids, Bases and Salts", r"X = Baking soda ($NaHCO_3$); forms $Na_2CO_3$ on heating, then $Na_2CO_3\cdot 10H_2O$ on recrystallisation.",
        r"(a) Baking soda, sodium hydrogencarbonate ($NaHCO_3$). (b) $NaCl + H_2O + CO_2 + NH_3 \rightarrow NH_4Cl + NaHCO_3$. (c) $2NaHCO_3 \xrightarrow{\Delta} Na_2CO_3 + H_2O + CO_2$. (d) $Na_2CO_3 + 10H_2O \rightarrow Na_2CO_3\cdot 10H_2O$ (washing soda).",
        "1M for (a); 1.5M for (b); 1M for (c); 1.5M for (d).", "Common Salts", "Medium"
    ))
    items.append(subj_q(
        r"(a) What is the pH scale? How does pH vary with $H^+(aq)$ and $OH^-(aq)$ ion concentrations? (b) Explain four roles of pH in everyday life (digestion, tooth decay, soil pH, animal/plant self-defence).",
        "Acids, Bases and Salts", r"Scale $0\text{--}14$ measuring $[H^+]$; four everyday pH applications.",
        r"(a) pH scale ($0\text{--}14$) measures $H^+$ concentration: lower pH = higher $[H^+]$ (acidic), pH $7$ = neutral, higher pH = higher $[OH^-]$ (basic). (b) Digestion: stomach $HCl$ ($\text{pH} \sim 1.5$), antacids neutralise excess; Tooth decay: enamel corrodes below $\text{pH } 5.5$; Soil: acidic soil treated with $CaO/Ca(OH)_2$; Self-defence: bee/nettle sting injects methanoic acid neutralised by baking soda/dock leaf.",
        "1M for pH scale; 4M for four applications.", "Importance of pH", "Easy"
    ))
    items.append(subj_q(
        r"(a) What is Plaster of Paris? Write its chemical name, formula, and the balanced equation for its preparation from gypsum. (b) Write the equation for its setting with water and explain why it must be stored in moisture-proof containers. (c) State two uses of Plaster of Paris.",
        "Acids, Bases and Salts", r"$CaSO_4\cdot\frac{1}{2}H_2O$ prepared at $373\text{ K}$; sets to gypsum with water.",
        r"(a) Calcium sulphate hemihydrate ($CaSO_4\cdot\frac{1}{2}H_2O$); $CaSO_4\cdot 2H_2O \xrightarrow{373\text{ K}} CaSO_4\cdot\frac{1}{2}H_2O + 1\frac{1}{2}H_2O$. (b) $CaSO_4\cdot\frac{1}{2}H_2O + 1\frac{1}{2}H_2O \rightarrow CaSO_4\cdot 2H_2O$; moisture causes premature setting into hard gypsum. (c) Supporting fractured bones in casts; making toys/decorative ceilings.",
        "2M for (a); 2M for (b); 1M for (c).", "Plaster of Paris", "Easy"
    ))
    items.append(subj_q(
        r"Identify the acid and base from which each of the following salts is obtained, and predict whether its aqueous solution has $\text{pH} < 7$, $\text{pH} = 7$, or $\text{pH} > 7$: (a) $Na_2SO_4$, (b) $NH_4Cl$, (c) $CH_3COONa$, (d) $CuSO_4$, (e) $Na_2CO_3$.",
        "Acids, Bases and Salts", r"(a) $7$; (b) $<7$; (c) $>7$; (d) $<7$; (e) $>7$.",
        r"(a) $H_2SO_4 + NaOH \rightarrow$ Neutral ($\text{pH} = 7$); (b) $HCl + NH_4OH \rightarrow$ Acidic ($\text{pH} < 7$); (c) $CH_3COOH + NaOH \rightarrow$ Basic ($\text{pH} > 7$); (d) $H_2SO_4 + Cu(OH)_2 \rightarrow$ Acidic ($\text{pH} < 7$); (e) $H_2CO_3 + NaOH \rightarrow$ Basic ($\text{pH} > 7$).",
        "1M for each salt (parent acid/base + pH).", "pH of Salts", "Medium"
    ))
    items.append(subj_q(
        r"(a) Define water of crystallisation with two examples ($CuSO_4\cdot 5H_2O$ and $FeSO_4\cdot 7H_2O$), stating their colours before and after gentle heating. (b) Explain how bleaching powder is manufactured and write its balanced equation and two uses.",
        "Acids, Bases and Salts", r"Hydrated crystals lose water and colour on heating; $Ca(OH)_2 + Cl_2 \rightarrow CaOCl_2 + H_2O$.",
        r"(a) Fixed number of water molecules in one formula unit: blue $CuSO_4\cdot 5H_2O \xrightarrow{\Delta}$ white $CuSO_4 + 5H_2O$; green $FeSO_4\cdot 7H_2O \xrightarrow{\Delta}$ dirty white $FeSO_4 + 7H_2O$. (b) $Ca(OH)_2 + Cl_2 \rightarrow CaOCl_2 + H_2O$; used as oxidising agent and for disinfecting drinking water / bleaching cotton.",
        "2.5M for (a); 2.5M for (b).", "Water of Crystallisation", "Medium"
    ))
    items.append(subj_q(
        r"(a) What happens when dilute $HCl$ is added to: (i) copper oxide, (ii) sodium carbonate, (iii) sodium hydroxide? Write balanced equations for all three. (b) Why do acidic solutions conduct electricity while dry $HCl$ gas does not turn dry blue litmus red?",
        "Acids, Bases and Salts", r"Three balanced equations + ionisation in water explanation.",
        r"(a)(i) $CuO + 2HCl \rightarrow CuCl_2 + H_2O$; (ii) $Na_2CO_3 + 2HCl \rightarrow 2NaCl + H_2O + CO_2$; (iii) $NaOH + HCl \rightarrow NaCl + H_2O$. (b) Acids dissociate into mobile $H^+(aq)$ ions only in water; dry $HCl$ has no free $H^+$ ions.",
        "3M for equations; 2M for (b).", "Properties of Acids", "Easy"
    ))
    items.append(subj_q(
        r"A yellow-white powder 'A' smells strongly of chlorine and is used to disinfect drinking water. (a) Identify 'A' and write its chemical formula. (b) Write the chemical equation for its preparation. (c) What happens when 'A' reacts with dilute $H_2SO_4$? Write the equation. (d) State two other uses of 'A'.",
        "Acids, Bases and Salts", r"A = Bleaching powder ($CaOCl_2$); releases $Cl_2$ with dilute acid.",
        r"(a) Bleaching powder, calcium oxychloride ($CaOCl_2$). (b) $Ca(OH)_2 + Cl_2 \rightarrow CaOCl_2 + H_2O$. (c) $CaOCl_2 + H_2SO_4 \rightarrow CaSO_4 + H_2O + Cl_2\uparrow$. (d) Bleaching cotton/linen in textile industry and wood pulp in paper factories.",
        "1M for (a); 1.5M for (b); 1.5M for (c); 1M for (d).", "Bleaching Powder", "Medium"
    ))
    items.append(subj_q(
        r"(a) Explain why adding water to concentrated $H_2SO_4$ is dangerous, and state the safe procedure for diluting a concentrated acid. (b) How does the concentration of hydronium ions ($H_3O^+$) change when a solution of an acid is diluted? (c) Distinguish between a strong acid and a weak acid with one example each.",
        "Acids, Bases and Salts", r"Dilution is exothermic; $[H_3O^+]$ per unit volume decreases; strong ($HCl$) vs weak ($CH_3COOH$).",
        r"(a) Mixing acid and water is strongly exothermic; adding water to acid generates local steam that splashes corrosive acid. Always add acid slowly to water with stirring. (b) Concentration of $H_3O^+$ per unit volume decreases. (c) Strong acid ($HCl$) ionises completely; weak acid ($CH_3COOH$) ionises partially.",
        "2M for (a); 1M for (b); 2M for (c).", "Properties of Acids", "Easy"
    ))

    # Chemistry Ch 3: Metals and Non-metals (12 LAs)
    items.append(subj_q(
        r"(a) Explain the extraction of metals of (i) low reactivity (Hg from $HgS$), (ii) medium reactivity (Zn from $ZnS$ and $ZnCO_3$), and (iii) high reactivity (Na from $NaCl$), writing balanced chemical equations for each.",
        "Metals and Non-metals", r"Roasting/heating for Hg; roasting/calcination + C reduction for Zn; electrolysis of molten $NaCl$ for Na.",
        r"(i) $2HgS + 3O_2 \xrightarrow{\Delta} 2HgO + 2SO_2$, $2HgO \xrightarrow{\Delta} 2Hg + O_2$. (ii) Roasting: $2ZnS + 3O_2 \rightarrow 2ZnO + 2SO_2$; Calcination: $ZnCO_3 \rightarrow ZnO + CO_2$; Reduction: $ZnO + C \rightarrow Zn + CO$. (iii) Electrolysis of molten $NaCl$: Cathode $Na^+ + e^- \rightarrow Na$; Anode $2Cl^- \rightarrow Cl_2 + 2e^-$.",
        "1.5M for low; 2M for medium; 1.5M for high reactivity.", "Extraction of Metals", "Medium"
    ))
    items.append(subj_q(
        r"(a) Show the formation of $NaCl$ and $MgO$ by electron transfer ($Na=11, Cl=17, Mg=12, O=8$). (b) List three characteristic properties of ionic compounds and explain the reason for any two.",
        "Metals and Non-metals", r"Electron transfer diagrams + high m.p., water solubility, molten/aqueous conductivity.",
        r"(a) $Na(2,8,1) \rightarrow Na^+ + e^-$, $Cl(2,8,7) + e^- \rightarrow Cl^-$ forming $NaCl$. $Mg(2,8,2)$ transfers $2e^-$ to $O(2,6)$ forming $Mg^{2+}O^{2-}$. (b) Properties: (1) Crystalline, hard, brittle solids; (2) High m.p./b.p. due to strong electrostatic forces between ions; (3) Conduct electricity when molten/aqueous due to mobile ions (insoluble in kerosene).",
        "2M for electron transfer; 3M for properties & reasons.", "Ionic Compounds", "Easy"
    ))
    items.append(subj_q(
        r"(a) Describe the electrolytic refining of impure copper with a clear explanation of anode, cathode, electrolyte, and anode mud. (b) Write the electrode reactions. (c) Why is thermite reaction used to weld railway tracks? Write its equation.",
        "Metals and Non-metals", r"Anode: impure Cu, Cathode: pure Cu, Electrolyte: acidified $CuSO_4$; thermite: $Fe_2O_3 + 2Al \rightarrow 2Fe + Al_2O_3 + \text{heat}$.",
        r"(a) Impure Cu block = anode; thin pure Cu strip = cathode; acidified $CuSO_4(aq)$ = electrolyte. Current dissolves Cu from anode and deposits pure Cu at cathode; insoluble noble impurities settle as anode mud. (b) Anode: $Cu \rightarrow Cu^{2+} + 2e^-$; Cathode: $Cu^{2+} + 2e^- \rightarrow Cu$. (c) $Fe_2O_3 + 2Al \rightarrow 2Fe(l) + Al_2O_3 + \text{heat}$ produces molten iron to fill rail cracks.",
        "2.5M for refining; 1M for electrode equations; 1.5M for thermite.", "Extraction of Metals", "Medium"
    ))
    items.append(subj_q(
        r"(a) Write balanced equations for the reaction of: (i) Aluminium with oxygen, (ii) Aluminium oxide with $HCl$, (iii) Aluminium oxide with $NaOH$, (iv) Iron with steam, (v) Calcium with cold water.",
        "Metals and Non-metals", r"Five balanced equations.",
        r"(i) $4Al + 3O_2 \rightarrow 2Al_2O_3$; (ii) $Al_2O_3 + 6HCl \rightarrow 2AlCl_3 + 3H_2O$; (iii) $Al_2O_3 + 2NaOH \rightarrow 2NaAlO_2 + H_2O$; (iv) $3Fe + 4H_2O(g) \rightarrow Fe_3O_4 + 4H_2$; (v) $Ca + 2H_2O \rightarrow Ca(OH)_2 + H_2$.",
        "1M for each balanced equation.", "Chemical Properties of Metals", "Medium"
    ))
    items.append(subj_q(
        r"(a) Define corrosion and describe an experiment proving that both air and moisture are required for iron to rust. (b) Explain three methods of preventing rusting of iron, including galvanisation and alloying.",
        "Metals and Non-metals", r"3-test-tube rusting experiment + painting/oiling, galvanisation, alloying (stainless steel).",
        r"(a) Test tube A (water + air) rusts; B (boiled water + oil layer, no air) does not rust; C (anhydrous $CaCl_2$, dry air) does not rust. Proves both $O_2$ and $H_2O$ are needed. (b) Painting/greasing blocks air & water; galvanisation coats with Zn (sacrificial protection); alloying iron with Cr and Ni makes rust-proof stainless steel.",
        "2.5M for experiment; 2.5M for three prevention methods.", "Corrosion and Prevention", "Easy"
    ))
    items.append(subj_q(
        r"Four metals A, B, C, and D were tested with $FeSO_4$, $CuSO_4$, $ZnSO_4$, and $AgNO_3$: A displaces Fe; B displaces Cu and Ag but not Fe; C displaces only Ag; D cannot displace any. (a) Arrange A, B, C, D in decreasing order of reactivity. (b) Which metal is most reactive and which is least reactive? (c) What happens if B is placed in $AgNO_3$ solution?",
        "Metals and Non-metals", r"(a) $A > B > C > D$; (b) Most: A, Least: D; (c) B displaces silver.",
        r"(a) Since A > Fe > B > Cu > C > Ag > D, decreasing order is $A > B > C > D$. (b) Most reactive: A; Least reactive: D. (c) B will displace Ag from $AgNO_3$, depositing silvery-grey silver and forming B nitrate.",
        "2M for order; 1.5M for most/least; 1.5M for (c).", "Reactivity Series", "Easy"
    ))
    items.append(subj_q(
        r"(a) Differentiate between metals and non-metals on the basis of five chemical properties (oxide nature, reaction with water, reaction with acids, electron behaviour, and displacement). (b) Name an oxide of a non-metal that is neutral.",
        "Metals and Non-metals", r"Five chemical contrasts + neutral non-metal oxide ($CO$ or $H_2O$ or $N_2O$).",
        r"(a) Metals: basic/amphoteric oxides, displace $H_2$ from water/steam, displace $H_2$ from dil. acids, form cations by losing $e^-$, act as reducing agents. Non-metals: acidic/neutral oxides, do not displace $H_2$ from water or dil. acids, form anions by gaining $e^-$, act as oxidising agents. (b) $CO$ or $H_2O$.",
        "4M for five chemical points; 1M for neutral oxide.", "Chemical Properties of Metals", "Easy"
    ))
    items.append(subj_q(
        r"(a) Define an alloy. Why are alloys made instead of using pure metals? (b) Give the constituents and one major use of: (i) Brass, (ii) Bronze, (iii) Solder, and (iv) Stainless steel.",
        "Metals and Non-metals", r"Definition + advantages + 4 alloy compositions & uses.",
        r"(a) Homogeneous mixture of two or more metals (or metal + non-metal); improves hardness, strength, and corrosion resistance. (b)(i) Brass (Cu + Zn): fittings/instruments; (ii) Bronze (Cu + Sn): statues/medals; (iii) Solder (Pb + Sn): welding electrical wires; (iv) Stainless steel (Fe + Cr + Ni): surgical tools/utensils.",
        "1M for (a); 4M for 4 alloys.", "Alloys", "Easy"
    ))
    items.append(subj_q(
        r"Give scientific reasons for the following: (a) Sodium is kept immersed in kerosene oil. (b) Carbonate and sulphide ores are converted into oxides before reduction. (c) Copper develops a green coating in moist air. (d) Pure 24-carat gold is not used for making ornaments. (e) Graphite conducts electricity while diamond does not.",
        "Metals and Non-metals", r"Five concise scientific explanations.",
        r"(a) Na reacts violently with air/moisture and catches fire. (b) Metal oxides are much easier to reduce than sulphides/carbonates. (c) Cu reacts with moist $CO_2$ to form basic copper carbonate. (d) 24-carat gold is too soft; alloyed with Cu/Ag to 22-carat for hardness. (e) Graphite has 1 free delocalised electron per C atom; diamond has all 4 electrons locked in covalent bonds.",
        "1M for each reason.", "Metals and Non-metals", "Easy"
    ))

    # Chemistry Ch 4: Carbon and Its Compounds (12 LAs)
    items.append(subj_q(
        r"(a) Why does carbon form only covalent compounds and an enormous number of them? (b) Draw electron-dot structures for: (i) Ethane ($C_2H_6$), (ii) Ethene ($C_2H_4$), and (iii) Carbon dioxide ($CO_2$).",
        "Carbon and Its Compounds", r"Energetics of $C^{4+}/C^{4-}$ + catenation/tetravalency + three electron-dot structures.",
        r"(a) Losing/gaining $4e^-$ is energetically unfavourable, so C shares $4e^-$; catenation and tetravalency create vast chains/rings. (b)(i) Single $C-C$ and six $C-H$ shared pairs; (ii) Double $C=C$ (2 shared pairs) and four $C-H$ pairs; (iii) $O=C=O$ with 2 shared pairs per $C=O$ bond and 2 lone pairs on each O.",
        "2M for (a); 3M for 3 structures.", "Covalent Bonding", "Easy"
    ))
    items.append(subj_q(
        r"(a) Write the chemical equations for: (i) Esterification of ethanoic acid with ethanol, (ii) Saponification of ethyl ethanoate, (iii) Dehydration of ethanol, (iv) Oxidation of ethanol with alkaline $KMnO_4$, (v) Reaction of ethanoic acid with $NaHCO_3$.",
        "Carbon and Its Compounds", r"Five balanced organic equations.",
        r"(i) $CH_3COOH + C_2H_5OH \xrightarrow{H^+} CH_3COOC_2H_5 + H_2O$; (ii) $CH_3COOC_2H_5 + NaOH \rightarrow CH_3COONa + C_2H_5OH$; (iii) $C_2H_5OH \xrightarrow{\text{conc. } H_2SO_4, 443\text{ K}} C_2H_4 + H_2O$; (iv) $C_2H_5OH \xrightarrow{\text{alk. } KMnO_4} CH_3COOH$; (v) $CH_3COOH + NaHCO_3 \rightarrow CH_3COONa + H_2O + CO_2$.",
        "1M for each balanced equation.", "Ethanol and Ethanoic Acid", "Medium"
    ))
    items.append(subj_q(
        r"(a) Explain the structure of a soap molecule and how it forms micelles in water to remove oily dirt from clothes. (b) Why does agitation (beating/scrubbing) help clean clothes? (c) Why are detergents preferred over soaps in hard water?",
        "Carbon and Its Compounds", r"Amphiphilic soap structure + micelle emulsion + hard water $Ca^{2+}/Mg^{2+}$ explanation.",
        r"(a) Soap has a hydrophilic ionic head ($-COO^-Na^+$) and hydrophobic hydrocarbon tail. Tails dissolve in oil droplets while heads face water, forming spherical micelles that suspend grease in water. (b) Agitation helps dislodge and emulsify dirt micelles into water. (c) Detergents do not form insoluble scum with $Ca^{2+}$ and $Mg^{2+}$ ions.",
        "2.5M for (a); 1M for (b); 1.5M for (c).", "Soaps and Detergents", "Easy"
    ))
    items.append(subj_q(
        r"(a) What is a homologous series? Write the general formula, first member, and second member of: (i) Alkanes, (ii) Alkenes, (iii) Alkynes, and (iv) Alcohols. (b) State two properties that remain similar and two that show gradation in a homologous series.",
        "Carbon and Its Compounds", r"Definition + 4 series tables + properties.",
        r"(a) Series with same functional group differing by $-CH_2-$: Alkanes ($C_nH_{2n+2}$: $CH_4, C_2H_6$); Alkenes ($C_nH_{2n}$: $C_2H_4, C_3H_6$); Alkynes ($C_nH_{2n-2}$: $C_2H_2, C_3H_4$); Alcohols ($C_nH_{2n+1}OH$: $CH_3OH, C_2H_5OH$). (b) Similar: chemical properties, functional group; Gradation: melting/boiling points and molecular mass increase.",
        "3M for (a); 2M for (b).", "Homologous Series", "Easy"
    ))
    items.append(subj_q(
        r"An organic compound 'X' of formula $C_2H_4O_2$ reacts with sodium metal to evolve a gas 'Y' that burns with a pop sound. 'X' also reacts with $NaHCO_3$ to give brisk effervescence of gas 'Z' that turns lime water milky. When 'X' is warmed with ethanol in presence of conc. $H_2SO_4$, a fruity-smelling liquid 'W' forms. Identify X, Y, Z, W and write all three balanced equations.",
        "Carbon and Its Compounds", r"X = $CH_3COOH$, Y = $H_2$, Z = $CO_2$, W = $CH_3COOC_2H_5$.",
        r"X = Ethanoic acid ($CH_3COOH$), Y = $H_2$, Z = $CO_2$, W = Ethyl ethanoate ($CH_3COOC_2H_5$). Equations: (1) $2CH_3COOH + 2Na \rightarrow 2CH_3COONa + H_2$; (2) $CH_3COOH + NaHCO_3 \rightarrow CH_3COONa + H_2O + CO_2$; (3) $CH_3COOH + C_2H_5OH \xrightarrow{H_2SO_4} CH_3COOC_2H_5 + H_2O$.",
        "2M for identifying X, Y, Z, W; 3M for 3 equations.", "Ethanoic Acid", "Medium"
    ))
    items.append(subj_q(
        r"(a) Distinguish between addition and substitution reactions of hydrocarbons with one balanced equation each. (b) Explain why vegetable oils are hydrogenated industrially, naming the catalyst used. (c) Which of $C_2H_6, C_3H_6, C_3H_4, C_4H_{10}$ undergo addition reactions?",
        "Carbon and Its Compounds", r"Definitions + equations + Ni hydrogenation + $C_3H_6, C_3H_4$ undergo addition.",
        r"(a) Addition adds atoms across $C=C/C\equiv C$ ($C_2H_4 + H_2 \xrightarrow{Ni} C_2H_6$); Substitution replaces H in saturated alkanes ($CH_4 + Cl_2 \xrightarrow{h\nu} CH_3Cl + HCl$). (b) Converts liquid unsaturated vegetable oils to solid saturated fats (Ni catalyst). (c) $C_3H_6$ and $C_3H_4$ (unsaturated).",
        "2M for (a); 2M for (b); 1M for (c).", "Addition Reactions", "Easy"
    ))
    items.append(subj_q(
        r"(a) Draw the structural formulas and IUPAC names of all functional groups taught in Class 10 (Halo, Alcohol, Aldehyde, Ketone, Carboxylic acid) using a 3-carbon chain. (b) What are structural isomers? Draw the two isomers of butane ($C_4H_{10}$).",
        "Carbon and Its Compounds", r"5 functional group structures + 2 isomers of butane.",
        r"(a) Chloropropane ($CH_3CH_2CH_2Cl$), Propan-1-ol ($CH_3CH_2CH_2OH$), Propanal ($CH_3CH_2CHO$), Propanone ($CH_3COCH_3$), Propanoic acid ($CH_3CH_2COOH$). (b) Compounds with same molecular formula but different structures: n-butane ($CH_3CH_2CH_2CH_3$) and 2-methylpropane ($CH_3CH(CH_3)CH_3$).",
        "3M for 5 structures; 2M for isomers.", "Nomenclature", "Medium"
    ))
    items.append(subj_q(
        r"(a) Compare the combustion behaviour of saturated vs unsaturated hydrocarbons. Why do gas stoves have air holes, and why do cooking vessels turn black when air holes get clogged? (b) State two harmful effects of consuming adulterated/denatured alcohol (containing methanol).",
        "Carbon and Its Compounds", r"Clean blue vs yellow sooty flame; air holes ensure complete combustion; methanol causes optic nerve damage/blindness and death.",
        r"(a) Saturated hydrocarbons burn with a clean blue flame; unsaturated burn with a yellow sooty flame. Air holes supply sufficient $O_2$ for complete combustion; clogged holes cause incomplete combustion, depositing black carbon soot. (b) Methanol is oxidised to methanal in the liver, coagulating protoplasm and damaging the optic nerve (blindness/death).",
        "3M for (a); 2M for (b).", "Combustion", "Easy"
    ))

    # Biology Ch 5: Life Processes (16 LAs)
    items.append(subj_q(
        r"(a) Describe the human digestive system from mouth to small intestine, explaining the role of: (i) salivary amylase, (ii) gastric HCl and pepsin, (iii) bile juice, (iv) pancreatic trypsin and lipase, and (v) intestinal villi.",
        "Life Processes", r"Complete enzymatic digestion + emulsification + villi absorption.",
        r"(i) Mouth: salivary amylase breaks starch to maltose. (ii) Stomach: $HCl$ creates acidic medium & kills germs; pepsin digests proteins. (iii) Liver's bile alkalises chyme and emulsifies fats. (iv) Pancreatic trypsin digests proteins; lipase digests emulsified fats. (v) Small intestine completes digestion; finger-like villi absorb nutrients into blood.",
        "1M for each of the 5 roles.", "Human Digestive System", "Easy"
    ))
    items.append(subj_q(
        r"(a) Trace the flow of blood through the four chambers of the human heart during one complete cycle of double circulation. (b) Why do arteries have thick elastic walls while veins have valves? (c) What is the role of platelets?",
        "Life Processes", r"Double circulation pathway + arterial pressure/venous valves + blood clotting.",
        r"(a) Deoxygenated blood from body (vena cava) $\rightarrow$ right atrium $\rightarrow$ right ventricle $\rightarrow$ pulmonary artery $\rightarrow$ lungs (oxygenated) $\rightarrow$ pulmonary vein $\rightarrow$ left atrium $\rightarrow$ left ventricle $\rightarrow$ aorta $\rightarrow$ body. (b) Arteries withstand high pumping pressure; veins prevent backward flow at low pressure. (c) Platelets clot blood at injury sites to stop bleeding.",
        "3M for double circulation; 1M for arteries/veins; 1M for platelets.", "Transportation in Humans", "Easy"
    ))
    items.append(subj_q(
        r"(a) Describe the structure and working of a nephron in the human kidney. (b) How is the amount of urine produced regulated? (c) Briefly explain the principle of haemodialysis (artificial kidney).",
        "Life Processes", r"Bowman's capsule + glomerulus + tubular reabsorption + dialysis diffusion.",
        r"(a) Blood enters glomerulus under pressure; water, glucose, amino acids, salts, urea filter into Bowman's capsule. As filtrate moves through the renal tubule, glucose, amino acids, salts, and needed water are selectively reabsorbed into capillaries; urine passes to collecting duct. (b) Regulated by body's water level and dissolved waste load. (c) Patient's blood passes through semi-permeable tubes in dialysing fluid (lacking urea), allowing wastes to diffuse out.",
        "2.5M for nephron; 1M for regulation; 1.5M for dialysis.", "Excretion", "Medium"
    ))
    items.append(subj_q(
        r"(a) Write the balanced chemical equation for photosynthesis and explain the three major events of photosynthesis. (b) How do desert plants perform photosynthesis without losing excess water during the day? (c) Explain how guard cells open and close stomata.",
        "Life Processes", r"Equation + 3 events + nocturnal $CO_2$ uptake in desert plants + guard cell turgor.",
        r"(a) $6CO_2 + 6H_2O \xrightarrow{\text{sunlight, chlorophyll}} C_6H_{12}O_6 + 6O_2$. Events: light absorption by chlorophyll, conversion to chemical energy & water splitting, reduction of $CO_2$ to carbohydrates. (b) Desert plants take $CO_2$ at night as an intermediate and process it during the day with stomata closed. (c) Water entry swells guard cells (curving open); water loss shrinks them (closing pore).",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Photosynthesis", "Easy"
    ))
    items.append(subj_q(
        r"(a) Compare aerobic and anaerobic respiration across four points (oxygen need, site in cell, end products, ATP yield). (b) Why does a sprinter often get muscle cramps after a sudden $100\text{ m}$ race? (c) Why is breathing rate higher in fishes than in humans?",
        "Life Processes", r"4-point comparison + lactic acid in muscles + low dissolved $O_2$ in water.",
        r"(a) Aerobic: $O_2$ needed, cytoplasm + mitochondria, $CO_2 + H_2O$, high energy (~38 ATP). Anaerobic: no $O_2$, cytoplasm only, ethanol/$CO_2$ or lactic acid, low energy (2 ATP). (b) Oxygen shortage in muscles converts pyruvate to lactic acid, causing cramps. (c) Dissolved $O_2$ in water is much lower than $O_2$ in air.",
        "2.5M for (a); 1.5M for (b); 1M for (c).", "Respiration", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain the transport of water and minerals in tall trees via xylem, distinguishing between root pressure and transpiration pull. (b) Explain how food is translocated in phloem, and why phloem transport requires ATP.",
        "Life Processes", r"Root pressure + transpiration suction pull + active phloem translocation.",
        r"(a) Roots actively absorb mineral ions; water follows by osmosis creating root pressure (pushes water short heights, especially at night). During day, evaporation from leaf stomata creates transpiration pull, drawing continuous xylem water columns upwards. (b) Sucrose is actively loaded into phloem sieve tubes using ATP, raising osmotic pressure so water enters and drives sap to sinks (roots, fruits, buds).",
        "2.5M for xylem; 2.5M for phloem.", "Transportation in Plants", "Medium"
    ))
    items.append(subj_q(
        r"(a) Explain the human respiratory system pathway from nostrils to alveoli, highlighting the role of nasal hairs/mucus, cartilage rings, diaphragm, and alveoli. (b) How are $O_2$ and $CO_2$ transported in human blood?",
        "Life Processes", r"Airway pathway + diaphragm mechanics + haemoglobin ($O_2$) & plasma ($CO_2$).",
        r"(a) Air enters nostrils (filtered by hair/mucus) $\rightarrow$ pharynx $\rightarrow$ larynx $\rightarrow$ trachea (supported by C-shaped cartilage rings so it doesn't collapse) $\rightarrow$ bronchi $\rightarrow$ bronchioles $\rightarrow$ alveoli (thin-walled capillary-rich sacs for gas exchange). Diaphragm flattens during inhalation. (b) $O_2$ binds to haemoglobin in RBCs; $CO_2$ travels mostly dissolved in plasma.",
        "3.5M for (a); 1.5M for (b).", "Respiration", "Easy"
    ))
    items.append(subj_q(
        r"(a) Distinguish between autotrophic, parasitic, saprotrophic, and holozoic nutrition with one example each. (b) Describe the steps of holozoic nutrition in Amoeba.",
        "Life Processes", r"Four nutritional modes + Amoeba phagocytosis steps.",
        r"(a) Autotrophic: make own food (green plants); Parasitic: derive food from living host without killing (Cuscuta/tapeworm); Saprotrophic: digest dead organic matter externally (Rhizopus/mushroom); Holozoic: ingest and digest solid food internally (humans/Amoeba). (b) Ingestion via pseudopodia $\rightarrow$ food vacuole $\rightarrow$ enzymatic digestion $\rightarrow$ absorption/assimilation $\rightarrow$ egestion.",
        "3M for (a); 2M for (b).", "Heterotrophic Nutrition", "Easy"
    ))

    # Biology Ch 6: Control and Coordination (16 LAs)
    items.append(subj_q(
        r"(a) Explain the structure and working of a neuron, including what happens at a synapse. (b) Trace the complete reflex arc when a person accidentally steps on a sharp thorn, and explain why reflex arcs evolved.",
        "Control and Coordination", r"Neuron + synaptic chemical transmission + 5-step reflex arc.",
        r"(a) Dendrite receives stimulus $\rightarrow$ electrical impulse travels through cell body and axon $\rightarrow$ axon terminal releases neurotransmitters across synapse to stimulate next neuron. (b) Pain receptor in foot $\rightarrow$ sensory neuron $\rightarrow$ spinal cord relay neuron $\rightarrow$ motor neuron $\rightarrow$ leg muscle contracts to lift foot. Evolved for ultra-fast protective response before conscious brain delay.",
        "2.5M for (a); 2.5M for (b).", "Neurons and Reflex Action", "Easy"
    ))
    items.append(subj_q(
        r"(a) Name the three main parts of the human brain and list two functions of the forebrain and two of the hindbrain (cerebellum and medulla). (b) How are the brain and spinal cord protected against mechanical shocks?",
        "Control and Coordination", r"Forebrain, midbrain, hindbrain functions + cranium/CSF & vertebral column.",
        r"(a) Forebrain (cerebrum): thinking, memory, sensory interpretation, voluntary actions, hunger centre. Midbrain: involuntary eye/head reflexes. Hindbrain: cerebellum controls posture/balance and precision of voluntary movements; medulla controls involuntary breathing, heartbeat, BP, vomiting. (b) Brain is inside bony cranium cushioned by cerebrospinal fluid; spinal cord is inside bony vertebral column.",
        "3.5M for brain parts/functions; 1.5M for protection.", "Human Brain", "Easy"
    ))
    items.append(subj_q(
        r"(a) Name five human endocrine glands, the hormone each secretes, and one primary function (or deficiency disorder) of each: Pituitary, Thyroid, Pancreas, Adrenal, Testes/Ovaries.",
        "Control and Coordination", r"Five glands + hormones + functions/disorders.",
        r"1. Pituitary: Growth hormone — regulates growth (deficiency: dwarfism). 2. Thyroid: Thyroxine — regulates metabolism (deficiency: goitre). 3. Pancreas: Insulin — lowers blood glucose (deficiency: diabetes). 4. Adrenal: Adrenaline — emergency fight-or-flight response. 5. Testes/Ovaries: Testosterone/Oestrogen — puberty & secondary sexual traits.",
        "1M for each gland-hormone-function row.", "Endocrine Glands", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain five types of tropic movements in plants (phototropism, geotropism, hydrotropism, chemotropism, thigmotropism) with one example each. (b) Explain the role of auxin in phototropism.",
        "Control and Coordination", r"Five tropisms + auxin redistribution mechanism.",
        r"(a) Phototropism: shoot bending towards light; Geotropism: roots growing downwards; Hydrotropism: roots growing towards moisture; Chemotropism: pollen tube growing towards ovule; Thigmotropism: pea tendril coiling around support. (b) Light on one side causes auxin to diffuse to the shaded side, stimulating faster cell elongation there and bending the shoot towards light.",
        "3.5M for 5 tropisms; 1.5M for auxin mechanism.", "Coordination in Plants", "Easy"
    ))
    items.append(subj_q(
        r"(a) Contrast nervous coordination and hormonal (chemical) coordination in animals across four points. (b) Explain how feedback mechanisms regulate hormone secretion, using insulin as an example.",
        "Control and Coordination", r"4-point contrast + insulin feedback loop.",
        r"(a) Nervous: electrical impulses along neurons, very fast, short-lived effect, reaches only nerve-connected cells. Hormonal: chemical messengers via blood, slower, prolonged effect, reaches all target cells. (b) High blood sugar stimulates pancreas to secrete more insulin; as glucose falls to normal, insulin release decreases.",
        "3M for contrast; 2M for feedback mechanism.", "Nervous and Hormonal Coordination", "Medium"
    ))
    items.append(subj_q(
        r"(a) How does the sensitive plant (Mimosa pudica) fold its leaves rapidly when touched without having nervous or muscle tissue? (b) Contrast this movement with the upward growth of a seedling shoot. (c) Name four plant hormones and one role of each.",
        "Control and Coordination", r"Turgor water-shift mechanism + nastic vs tropic contrast + 4 phytohormones.",
        r"(a) Touch triggers electrical-chemical signals causing cells at the leaf base (pulvinus) to lose water and shrink, folding the leaflets. (b) Mimosa movement is fast, non-directional, and growth-independent; shoot growth is slow, directional, and growth-dependent. (c) Auxin (elongation), Gibberellin (stem growth), Cytokinin (cell division), Abscisic acid (growth inhibition/wilting).",
        "1.5M for (a); 1.5M for (b); 2M for (c).", "Plant Hormones", "Medium"
    ))

    return items

if __name__ == "__main__":
    las1 = get_las_part1()
    print("Science LAs Part 1 count:", len(las1))
