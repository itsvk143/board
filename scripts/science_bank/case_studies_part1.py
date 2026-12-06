from science_bank.sci_helpers import case_q

def get_case_studies_part1():
    items = []

    # Chemistry Ch 1: Chemical Reactions and Equations (7)
    items.append(case_q(
        "Limestone Kiln & Whitewashing", "Chemical Reactions and Equations",
        "A builder heats limestone ($CaCO_3$) in a kiln to obtain quicklime ($CaO$), which is then mixed with water in a drum to prepare slaked lime for whitewashing walls.",
        "Write the balanced equation for heating limestone and name the reaction type.", r"$CaCO_3 \xrightarrow{\Delta} CaO + CO_2$; Thermal decomposition",
        r"Endothermic thermal decomposition splits $CaCO_3$ into $CaO$ and $CO_2$.",
        "Is mixing quicklime with water exothermic or endothermic?", r"Exothermic combination reaction",
        r"$CaO + H_2O \rightarrow Ca(OH)_2 + \text{heat}$.",
        "Why do whitewashed walls turn shiny after 2–3 days? Write the balanced chemical equation.", r"Reaction with atmospheric $CO_2$ forms shiny $CaCO_3$.",
        r"$Ca(OH)_2(aq) + CO_2(g) \rightarrow CaCO_3(s) + H_2O(l)$.",
        "Combination and Decomposition", "Easy"
    ))
    items.append(case_q(
        "Photography Silver Salts", "Chemical Reactions and Equations",
        "A chemistry teacher places $2\text{ g}$ of white silver chloride ($AgCl$) in a china dish near a sunny window. After 15 minutes, the powder turns grey.",
        "What colour change is observed when $AgCl$ is exposed to sunlight?", r"White to grey",
        r"Metallic silver ($Ag$) formed is grey in colour.",
        "Name the type of reaction taking place.", r"Photolytic decomposition (photochemical decomposition)",
        r"Sunlight supplies energy to decompose $AgCl$.",
        "Write the balanced equation for $AgCl$ in sunlight and name another silver halide used in black-and-white photography.", r"$2AgCl \xrightarrow{\text{sunlight}} 2Ag + Cl_2$; Silver bromide ($AgBr$)",
        r"$2AgCl \xrightarrow{\text{sunlight}} 2Ag + Cl_2$; $AgBr$ undergoes the same reaction.",
        "Decomposition Reactions", "Easy"
    ))
    items.append(case_q(
        "Iron Nail in Copper Sulphate", "Chemical Reactions and Equations",
        "Rohan dips a clean iron nail into a beaker containing blue copper(II) sulphate solution and leaves it undisturbed for half an hour.",
        "What change occurs in the colour of the solution?", r"Blue turns pale green",
        r"Formation of ferrous sulphate ($FeSO_4$) turns the solution pale green.",
        "What deposits on the surface of the iron nail?", r"Reddish-brown copper ($Cu$)",
        r"Displaced copper coats the iron nail.",
        "Write the balanced chemical equation and explain why a copper strip placed in $FeSO_4$ shows no change.", r"$Fe + CuSO_4 \rightarrow FeSO_4 + Cu$; Cu is less reactive than Fe",
        r"Iron is above copper in the reactivity series, so Cu cannot displace Fe.",
        "Displacement Reactions", "Easy"
    ))
    items.append(case_q(
        "Lead Nitrate Heating Experiment", "Chemical Reactions and Equations",
        "During a lab demonstration, a student heats dry lead(II) nitrate crystals in a hard-glass boiling tube over a Bunsen burner.",
        "What is the colour of the fumes evolved?", r"Reddish-brown fumes ($NO_2$)",
        r"Nitrogen dioxide ($NO_2$) gas is reddish-brown.",
        "What is the colour of the solid residue left in the tube?", r"Yellow ($PbO$)",
        r"Lead(II) oxide ($PbO$) is yellow.",
        "Write the balanced chemical equation for this reaction and name the colourless gas that also evolves.", r"$2Pb(NO_3)_2 \xrightarrow{\Delta} 2PbO + 4NO_2 + O_2$; Oxygen ($O_2$)",
        r"Oxygen relights a glowing splinter.",
        "Decomposition Reactions", "Medium"
    ))
    items.append(case_q(
        "Redox Copper Oxide Reduction", "Chemical Reactions and Equations",
        "A student heats copper powder in a china dish until its surface turns black. She then passes dry hydrogen gas over the heated black powder, restoring the shiny brown copper.",
        "Name the black substance formed on heating copper in air.", r"Copper(II) oxide ($CuO$)",
        r"$2Cu + O_2 \xrightarrow{\Delta} 2CuO$.",
        "In the second step ($CuO + H_2 \rightarrow Cu + H_2O$), identify the substance reduced.", r"$CuO$",
        r"$CuO$ loses oxygen to form $Cu$, so it is reduced.",
        "Write the balanced equation for the second step and name the oxidising and reducing agents.", r"$CuO + H_2 \xrightarrow{\Delta} Cu + H_2O$; Oxidising agent: $CuO$, Reducing agent: $H_2$",
        r"$H_2$ gains oxygen (oxidised) and reduces $CuO$.",
        "Oxidation and Reduction", "Easy"
    ))
    items.append(case_q(
        "Barium Sulphate Precipitation", "Chemical Reactions and Equations",
        "In a qualitative analysis test, $5\text{ mL}$ of sodium sulphate solution is poured into a test tube containing $5\text{ mL}$ of barium chloride solution.",
        "What is observed immediately on mixing the two clear solutions?", r"An insoluble white precipitate forms",
        r"Barium sulphate ($BaSO_4$) precipitates out immediately.",
        "Classify this chemical reaction.", r"Double displacement / Precipitation reaction",
        r"Mutual exchange of $Ba^{2+}$ and $Na^+$ ions occurs.",
        "Write the balanced chemical equation with state symbols and name the ions exchanged.", r"$Na_2SO_4(aq) + BaCl_2(aq) \rightarrow BaSO_4(s) + 2NaCl(aq)$; $Ba^{2+}$ and $SO_4^{2-}$ combine",
        r"White precipitate is $BaSO_4(s)$.",
        "Double Displacement Reactions", "Easy"
    ))
    items.append(case_q(
        "Food Packaging & Corrosion", "Chemical Reactions and Equations",
        "A snack manufacturer flushes chip packets with nitrogen gas, while a bridge engineer coats steel girders with zinc and paint.",
        "Why is nitrogen gas flushed into chip packets?", r"To prevent oxidation of oils/fats (rancidity)",
        r"Nitrogen creates an inert atmosphere, preventing rancidity.",
        "What is the chemical name of rust formed on unprotected steel?", r"Hydrated iron(III) oxide ($Fe_2O_3\cdot xH_2O$)",
        r"Iron reacts with oxygen and moisture.",
        "State two other methods to prevent rancidity in food and explain how zinc protects steel from rusting.", r"Refrigeration and antioxidants; Zinc forms a barrier and acts as a sacrificial anode",
        r"Zinc is more reactive than iron and oxidises preferentially.",
        "Corrosion and Rancidity", "Easy"
    ))

    # Chemistry Ch 2: Acids, Bases and Salts (7)
    items.append(case_q(
        "Testing Unknown pH Solutions", "Acids, Bases and Salts",
        "A lab technician tests four samples with universal indicator: Lemon juice (pH $2.2$), Pure water (pH $7.0$), Baking soda solution (pH $8.5$), and Drain cleaner (pH $13.5$).",
        "Which sample has the highest concentration of $H^+(aq)$ ions?", r"Lemon juice (pH $2.2$)",
        r"Lower pH corresponds to higher $[H^+]$ concentration.",
        "Which sample will turn phenolphthalein deep pink?", r"Drain cleaner (pH $13.5$) and baking soda (pH $8.5$) — strongest in drain cleaner",
        r"Phenolphthalein turns pink in basic solutions ($\text{pH} > 7$).",
        "If a farmer's soil has $\text{pH } 4.5$, which chemical should be added to neutralise it, and why?", r"Quicklime ($CaO$) or slaked lime ($Ca(OH)_2$); they are basic and neutralise excess soil acid",
        r"Restores neutral soil pH for healthy crop growth.",
        "pH Scale", "Easy"
    ))
    items.append(case_q(
        "Chlor-Alkali Brine Electrolysis", "Acids, Bases and Salts",
        "An industrial plant passes direct electric current through concentrated aqueous sodium chloride (brine) in a diaphragm cell.",
        "Name the gases liberated at the anode and cathode.", r"Anode: Chlorine ($Cl_2$); Cathode: Hydrogen ($H_2$)",
        r"$Cl_2$ evolves at $+$, $H_2$ at $-$.",
        "Name the alkali formed near the cathode.", r"Sodium hydroxide ($NaOH$)",
        r"Called the chlor-alkali process for chlorine and alkali ($NaOH$).",
        "Write the balanced chemical equation and state one use each of $Cl_2$ and $H_2$.", r"$2NaCl + 2H_2O \rightarrow 2NaOH + Cl_2 + H_2$; $Cl_2$: water disinfection, $H_2$: ammonia/fuels",
        r"All three products have major industrial uses.",
        "Common Salts", "Easy"
    ))
    items.append(case_q(
        "Hospital Orthopaedic Cast", "Acids, Bases and Salts",
        "An orthopaedic surgeon mixes a white powder with water to form a smooth paste that sets into a rigid cast around a patient's fractured arm within 15 minutes.",
        "Name the white powder and write its chemical formula.", r"Plaster of Paris ($CaSO_4\cdot\frac{1}{2}H_2O$)",
        r"Calcium sulphate hemihydrate.",
        "Name the hard solid mass formed after setting with water.", r"Gypsum ($CaSO_4\cdot 2H_2O$)",
        r"Hydration converts hemihydrate to dihydrate.",
        "Write the balanced equation for its preparation from gypsum at $373\text{ K}$ and explain what happens if heated above $373\text{ K}$.", r"$CaSO_4\cdot 2H_2O \xrightarrow{373\text{ K}} CaSO_4\cdot\frac{1}{2}H_2O + 1\frac{1}{2}H_2O$; overheating forms anhydrous dead-burnt plaster ($CaSO_4$)",
        r"Dead-burnt plaster loses its setting property.",
        "Plaster of Paris", "Medium"
    ))
    items.append(case_q(
        "Tooth Decay and Antacids", "Acids, Bases and Salts",
        "After eating sugary sweets at night without brushing, a student wakes up with a toothache. Later, after a spicy meal, she also experiences acidity in her stomach.",
        "Below what pH does tooth enamel begin to corrode?", r"Below $\text{pH } 5.5$",
        r"Mouth bacteria ferment sugars into acids, lowering pH below $5.5$.",
        "What chemical substance makes up tooth enamel?", r"Calcium hydroxyapatite (a crystalline form of calcium phosphate)",
        r"Hardest substance in the body, yet corrodes in acid.",
        "How do toothpastes prevent tooth decay, and what mild base is used in antacids to relieve stomach acidity?", r"Basic toothpaste neutralises mouth acids; Milk of magnesia ($Mg(OH)_2$) or baking soda ($NaHCO_3$) neutralises excess gastric $HCl$",
        r"Both rely on neutralisation.",
        "Importance of pH", "Easy"
    ))
    items.append(case_q(
        "Bakery Baking Powder", "Acids, Bases and Salts",
        "A baker accidentally adds pure baking soda instead of baking powder to a cake batter, making the baked cake taste slightly bitter and soapy.",
        "Write the chemical formula of baking soda.", r"$NaHCO_3$",
        r"Sodium hydrogencarbonate.",
        "Why did the cake rise when heated?", r"Thermal decomposition released $CO_2$ gas bubbles",
        r"$2NaHCO_3 \xrightarrow{\Delta} Na_2CO_3 + H_2O + CO_2\uparrow$.",
        "Why did pure baking soda taste bitter, and how does baking powder prevent this?", r"Bitter $Na_2CO_3$ forms on heating; baking powder contains tartaric acid which neutralises $Na_2CO_3$",
        r"Acid-base neutralisation removes bitterness.",
        "Common Salts", "Easy"
    ))
    items.append(case_q(
        "Copper Sulphate Hydration", "Acids, Bases and Salts",
        "A student heats blue crystals of copper(II) sulphate in a dry test tube. Water droplets condense near the mouth of the tube and the crystals turn white.",
        "Write the chemical formula of the blue crystals.", r"$CuSO_4\cdot 5H_2O$",
        r"Contains $5$ molecules of water of crystallisation.",
        "What is the white residue left behind?", r"Anhydrous copper(II) sulphate ($CuSO_4$)",
        r"Loses water of crystallisation on heating.",
        "What happens if a few drops of water are added to the cooled white powder? Write the reversible equation.", r"Blue colour is restored; $CuSO_4\cdot 5H_2O \rightleftharpoons CuSO_4 + 5H_2O$",
        r"Rehydration restores blue $CuSO_4\cdot 5H_2O$.",
        "Water of Crystallisation", "Easy"
    ))
    items.append(case_q(
        "Zinc with Acid and Alkali", "Acids, Bases and Salts",
        "A student puts zinc granules into Test Tube 1 containing dilute $HCl$, and into Test Tube 2 containing warm $NaOH$ solution. Gas bubbles evolve in both tubes.",
        "Name the gas evolved in both test tubes.", r"Hydrogen ($H_2$)",
        r"Both reactions liberate $H_2$ gas.",
        "How can the student confirm the identity of this gas?", r"Bring a burning splinter near the gas; it burns with a 'pop' sound",
        r"Pop test confirms hydrogen.",
        "Write the balanced chemical equations for both Test Tube 1 and Test Tube 2.", r"$Zn + 2HCl \rightarrow ZnCl_2 + H_2$; $Zn + 2NaOH \rightarrow Na_2ZnO_2 + H_2$",
        r"Zinc forms zinc chloride with acid and sodium zincate with strong alkali.",
        "Reactions of Acids and Bases", "Medium"
    ))

    # Chemistry Ch 3: Metals and Non-metals (7)
    items.append(case_q(
        "Extracting Zinc from Its Ores", "Metals and Non-metals",
        "A metallurgist receives two zinc ores: zinc blende ($ZnS$) and calamine ($ZnCO_3$). She converts both into zinc oxide before extracting pure zinc.",
        "Name the thermal process used to convert $ZnS$ into $ZnO$.", r"Roasting (heating in excess air)",
        r"$2ZnS + 3O_2 \xrightarrow{\Delta} 2ZnO + 2SO_2$.",
        "Name the thermal process used to convert $ZnCO_3$ into $ZnO$.", r"Calcination (heating in limited air)",
        r"$ZnCO_3 \xrightarrow{\Delta} ZnO + CO_2$.",
        "Write the balanced equation for reducing $ZnO$ to metallic zinc using carbon, and explain why $Na_2O$ cannot be reduced this way.", r"$ZnO + C \xrightarrow{\Delta} Zn + CO$; Sodium has higher affinity for oxygen than carbon",
        r"Highly reactive metals require electrolytic reduction.",
        "Extraction of Metals", "Medium"
    ))
    items.append(case_q(
        "Ionic Bonding in Magnesium Oxide", "Metals and Non-metals",
        "Magnesium ($Z=12$) burns in oxygen ($Z=8$) to form a white ionic solid, magnesium oxide ($MgO$), which has a melting point above $2800^\circ\text{C}$.",
        "Write the electronic configurations of $Mg$ and $O$ atoms.", r"$Mg: 2, 8, 2$; $O: 2, 6$",
        r"$12$ electrons ($2,8,2$) and $8$ electrons ($2,6$).",
        "How many electrons are transferred from each $Mg$ atom to an $O$ atom?", r"$2$ electrons",
        r"Forms $Mg^{2+}$ and $O^{2-}$ ions.",
        "Explain why $MgO$ has a very high melting point and why it conducts electricity only in the molten state.", r"Strong electrostatic attraction between $Mg^{2+}$ and $O^{2-}$ ions; ions are mobile only when molten",
        r"Rigid crystal lattice locks ions in the solid state.",
        "Ionic Compounds", "Easy"
    ))
    items.append(case_q(
        "Electrolytic Copper Refining", "Metals and Non-metals",
        "Raw blister copper obtained by smelting is $98\%$ pure and must be refined to $99.99\%$ purity for electrical wiring using electrolysis.",
        "Which electrode is made of the impure copper block?", r"Anode ($+$)",
        r"Impure metal is connected as the anode; pure thin strip is cathode ($-$).",
        "Name the electrolyte used in this tank.", r"Acidified aqueous copper(II) sulphate ($CuSO_4$) solution",
        r"Provides $Cu^{2+}$ ions for smooth deposition.",
        "What happens to soluble and insoluble impurities during refining, and what are the insoluble impurities below the anode called?", r"Soluble impurities stay in solution; insoluble noble impurities settle as anode mud",
        r"Anode mud often contains recoverable silver and gold.",
        "Extraction of Metals", "Medium"
    ))
    items.append(case_q(
        "Thermite Railway Welding", "Metals and Non-metals",
        "Railway engineers repair a cracked steel rail joint on-site by igniting a mixture of iron(III) oxide ($Fe_2O_3$) and aluminium powder.",
        "Name the reducing agent in this reaction.", r"Aluminium ($Al$)",
        r"Aluminium reduces $Fe_2O_3$ to molten iron.",
        "In what physical state is the iron produced, and why?", r"Molten (liquid) state, because the reaction is highly exothermic",
        r"Heat released melts the iron so it flows into the crack.",
        "Write the balanced chemical equation for this thermite reaction.", r"$Fe_2O_3(s) + 2Al(s) \xrightarrow{\Delta} 2Fe(l) + Al_2O_3(s) + \text{heat}$",
        r"Classic exothermic displacement reaction.",
        "Extraction of Metals", "Easy"
    ))
    items.append(case_q(
        "Reactivity of Metals with Water", "Metals and Non-metals",
        "A student drops small pieces of four metals — Potassium ($K$), Calcium ($Ca$), Iron ($Fe$), and Copper ($Cu$) — into separate beakers of cold water.",
        "Which metal catches fire immediately on cold water?", r"Potassium ($K$)",
        r"$2K + 2H_2O \rightarrow 2KOH + H_2 + \text{heat}$ ignites $H_2$.",
        "Which metal reacts steadily with cold water and starts floating?", r"Calcium ($Ca$)",
        r"Hydrogen bubbles adhere to calcium's surface.",
        "Write the balanced equation for iron reacting with steam, and state what happens with copper.", r"$3Fe + 4H_2O(g) \rightarrow Fe_3O_4 + 4H_2$; Copper does not react with water or steam",
        r"Reactivity decreases: $K > Ca > Fe > Cu$.",
        "Reactions with Water", "Easy"
    ))
    items.append(case_q(
        "Amphoteric Aluminium Oxide", "Metals and Non-metals",
        "Aluminium is protected from deep corrosion by a thin oxide coat ($Al_2O_3$). In the lab, $Al_2O_3$ dissolves in both hydrochloric acid and sodium hydroxide.",
        "What term describes oxides like $Al_2O_3$ and $ZnO$?", r"Amphoteric oxides",
        r"They exhibit both acidic and basic properties.",
        "Name the process used to thicken the protective oxide layer on aluminium articles.", r"Anodising",
        r"Electrolytic anodising forms a thick, dyeable $Al_2O_3$ coat.",
        "Write balanced equations for $Al_2O_3$ reacting with $HCl$ and with $NaOH$.", r"$Al_2O_3 + 6HCl \rightarrow 2AlCl_3 + 3H_2O$; $Al_2O_3 + 2NaOH \rightarrow 2NaAlO_2 + H_2O$",
        r"Produces aluminium chloride and sodium aluminate respectively.",
        "Chemical Properties of Metals", "Medium"
    ))
    items.append(case_q(
        "Alloys in Daily Engineering", "Metals and Non-metals",
        "Pure iron is too soft for construction and rusts easily, while pure 24-carat gold bends easily. Engineers therefore mix metals with other elements to create alloys.",
        "What is added to pure iron to make rust-resistant stainless steel?", r"Nickel ($Ni$) and Chromium ($Cr$) (with a little Carbon)",
        r"Fe + Ni + Cr forms stainless steel.",
        "Why is solder ($Pb + Sn$) preferred over pure lead or copper for joining electrical wires?", r"Solder has a low melting point",
        r"Melts easily with a soldering iron.",
        "State the composition of Brass and Bronze, and explain why pure 24-carat gold is alloyed to 22-carat for jewellery.", r"Brass: Cu + Zn; Bronze: Cu + Sn; 24-carat gold is too soft so Cu/Ag is added for strength",
        r"22-carat gold has 22 parts gold + 2 parts Cu/Ag.",
        "Alloys", "Easy"
    ))

    # Chemistry Ch 4: Carbon and Its Compounds (7)
    items.append(case_q(
        "Ethanol Reactions in the Lab", "Carbon and Its Compounds",
        "A chemistry student warms ethanol ($C_2H_5OH$) in three separate tests: (1) with a small piece of sodium, (2) with excess conc. $H_2SO_4$ at $443\text{ K}$, and (3) with alkaline $KMnO_4$.",
        "Name the gas evolved when sodium is added to ethanol.", r"Hydrogen ($H_2$)",
        r"$2C_2H_5OH + 2Na \rightarrow 2C_2H_5ONa + H_2\uparrow$.",
        "Name the unsaturated gas formed in Test (2) at $443\text{ K}$.", r"Ethene ($C_2H_4$)",
        r"Conc. $H_2SO_4$ dehydrates ethanol to ethene.",
        "Write the balanced equation for Test (2) and name the product formed in Test (3).", r"$C_2H_5OH \xrightarrow{\text{conc. } H_2SO_4, 443\text{ K}} C_2H_4 + H_2O$; Test (3) forms Ethanoic acid ($CH_3COOH$)",
        r"Alkaline $KMnO_4$ oxidises ethanol to ethanoic acid.",
        "Ethanol", "Easy"
    ))
    items.append(case_q(
        "Perfume Esterification & Soap", "Carbon and Its Compounds",
        "Warming ethanoic acid with ethanol in the presence of concentrated $H_2SO_4$ produces a pleasant fruity-smelling liquid 'E'. Boiling 'E' with $NaOH$ regenerates ethanol and a sodium salt.",
        "Identify the fruity-smelling liquid 'E' and name the first reaction.", r"Ethyl ethanoate ($CH_3COOC_2H_5$); Esterification",
        r"Esters are sweet-smelling compounds used in perfumes.",
        "What is the alkaline hydrolysis of 'E' with $NaOH$ called?", r"Saponification",
        r"Used in making soaps from fats/oils.",
        "Write balanced chemical equations for both esterification and saponification.", r"$CH_3COOH + C_2H_5OH \xrightarrow{H^+} CH_3COOC_2H_5 + H_2O$; $CH_3COOC_2H_5 + NaOH \rightarrow CH_3COONa + C_2H_5OH$",
        r"Reverses ester formation to yield sodium ethanoate and ethanol.",
        "Ethanoic Acid", "Medium"
    ))
    items.append(case_q(
        "Soap Micelles vs Hard Water", "Carbon and Its Compounds",
        "Meera washes two oily shirts: Shirt A in soft rainwater using soap, and Shirt B in borehole hard water using the same soap. Shirt B forms a curdy white deposit instead of rich lather.",
        "Name the two ends of a soap molecule and state which end dissolves in oil.", r"Hydrophilic ionic head and hydrophobic hydrocarbon tail; tail dissolves in oil",
        r"Like dissolves like: non-polar tail enters oily dirt.",
        "What is the spherical cluster formed by soap molecules around dirt called?", r"Micelle",
        r"Micelles suspend oil in water as an emulsion.",
        "Why did Shirt B form a white scum, and how does using a synthetic detergent solve this?", r"Hard water $Ca^{2+}/Mg^{2+}$ form insoluble precipitates (scum) with soap; detergents form soluble Ca/Mg salts",
        r"Detergents remain effective in hard water.",
        "Soaps and Detergents", "Easy"
    ))
    items.append(case_q(
        "Homologous Series of Alcohols", "Carbon and Its Compounds",
        "A table lists the first four alcohols: $CH_3OH$, $C_2H_5OH$, $C_3H_7OH$, and $C_4H_9OH$, showing a steady rise in boiling point from $338\text{ K}$ to $391\text{ K}$.",
        "By what atomic group and molecular mass do successive members differ?", r"$-CH_2-$ group and $14\text{ u}$",
        r"$12 + 2(1) = 14\text{ u}$.",
        "Write the general formula of this alcohol homologous series.", r"$C_nH_{2n+1}OH$ (or $C_nH_{2n+2}O$)",
        r"For $n = 1, 2, 3, \dots$.",
        "Why do all four alcohols show similar chemical properties, while their boiling points increase down the series?", r"Same $-OH$ functional group gives similar chemistry; increasing molecular mass strengthens intermolecular forces, raising b.p.",
        r"Functional group vs molecular size.",
        "Homologous Series", "Easy"
    ))
    items.append(case_q(
        "Hydrogenation of Vegetable Oils", "Carbon and Its Compounds",
        "Liquid vegetable oils contain long unsaturated carbon chains, whereas solid cooking fats (vanaspati ghee) contain saturated carbon chains. Manufacturers bubble hydrogen through warm oil with a metal catalyst.",
        "Name the type of reaction occurring during hydrogenation.", r"Addition reaction",
        r"Hydrogen adds across $C=C$ double bonds.",
        "Name the catalyst used in industrial hydrogenation of oils.", r"Nickel ($Ni$) or Palladium ($Pd$)",
        r"Finely divided Ni catalyses $H_2$ addition.",
        "Why are unsaturated vegetable oils considered healthier than saturated animal fats, and how can you test unsaturation in the lab?", r"Unsaturated oils are healthier (less cholesterol clogging); bromine water is decolourised by unsaturated oils",
        r"Bromine water test distinguishes $C=C$ from $C-C$.",
        "Addition Reactions", "Easy"
    ))
    items.append(case_q(
        "Gas Stove Flame & Soot", "Carbon and Its Compounds",
        "A household gas stove burns LPG (mainly butane) with a clean blue flame, but after months of use, clogged burner air holes cause a yellow flame that blackens cooking pots.",
        "Why does a clean stove produce a blue flame?", r"Complete combustion of saturated hydrocarbons in excess oxygen",
        r"Forms $CO_2$ and $H_2O$ cleanly.",
        "What is the black deposit formed on the bottom of pots?", r"Unburnt carbon particles (soot)",
        r"Insufficient oxygen causes incomplete combustion.",
        "Explain why clogged air holes cause soot and name the toxic gas also formed during incomplete combustion.", r"Blocked air holes restrict $O_2$ supply, causing incomplete combustion to soot and toxic carbon monoxide ($CO$)",
        r"$CO$ binds haemoglobin irreversibly.",
        "Combustion", "Easy"
    ))
    items.append(case_q(
        "Isomers and Nomenclature", "Carbon and Its Compounds",
        "Two organic compounds have the same molecular formula $C_4H_{10}$ but different boiling points: one is a straight chain and the other is branched.",
        "What is the term for compounds with the same molecular formula but different structures?", r"Structural isomers",
        r"Differ in carbon-chain branching.",
        "Write the IUPAC name of the branched isomer of $C_4H_{10}$.", r"2-methylpropane",
        r"Longest chain has $3$ carbons with a methyl group at C-2.",
        "Write the IUPAC names of $CH_3-CH_2-CHO$ and $CH_3-CO-CH_3$, and state why methane ($CH_4$) has no structural isomers.", r"Propanal and Propanone; methane has only 1 C atom so no branching is possible",
        r"At least 4 carbons are required for alkane chain isomerism.",
        "Nomenclature", "Medium"
    ))

    # Biology Ch 5: Life Processes (7)
    items.append(case_q(
        "Human Heart Double Circulation", "Life Processes",
        "A cardiologist explains that blood passes through the human heart twice during each complete circuit: once to the lungs for oxygenation and once to the rest of the body.",
        "Which blood vessel carries deoxygenated blood from the right ventricle to the lungs?", r"Pulmonary artery",
        r"Only artery carrying deoxygenated blood.",
        "Which chamber of the heart pumps oxygenated blood into the aorta for systemic circulation?", r"Left ventricle",
        r"Left ventricle has the thickest muscular wall.",
        "Why is complete separation of oxygenated and deoxygenated blood essential in humans, unlike in fishes or amphibians?", r"Humans are warm-blooded and need high continuous $O_2$ supply to generate energy for constant body temperature",
        r"Fish have 2-chambered hearts; amphibians/reptiles have 3-chambered hearts.",
        "Transportation in Humans", "Easy"
    ))
    items.append(case_q(
        "Kidney Filtration & Dialysis", "Life Processes",
        "A patient with kidney failure undergoes haemodialysis, where blood is passed through coiled semi-permeable tubes immersed in a dialysing fluid tank.",
        "Name the natural microscopic filtration unit of a healthy human kidney.", r"Nephron",
        r"Each kidney has over a million nephrons.",
        "Name two useful substances reabsorbed from the glomerular filtrate in a healthy nephron.", r"Glucose and amino acids (plus needed water and salts)",
        r"Selective reabsorption occurs along the renal tubule.",
        "Explain how nitrogenous wastes (urea) are removed during haemodialysis without losing useful blood solutes.", r"Dialysing fluid has the same osmotic concentration of glucose/salts as blood but lacks urea, so only wastes diffuse out down the concentration gradient",
        r"Passive diffusion across semi-permeable membrane.",
        "Excretion", "Medium"
    ))
    items.append(case_q(
        "Photosynthesis & Stomata", "Life Processes",
        "A student keeps a potted plant with variegated (green and white) leaves in a dark room for 3 days, then places it in bright sunlight for 6 hours before testing a leaf with iodine.",
        "Why was the plant kept in darkness for 3 days before the experiment?", r"To destarch the leaves (use up previously stored starch)",
        r"Ensures any starch found later was made during sunlight exposure.",
        "Which parts of the variegated leaf turn blue-black with iodine?", r"Only the originally green patches (containing chlorophyll)",
        r"Iodine turns blue-black in presence of starch.",
        "Explain how guard cells regulate stomatal opening during the day and name the gas absorbed through stomata for photosynthesis.", r"Water flows into guard cells making them swell and curve open; Carbon dioxide ($CO_2$) enters through stomata",
        r"Stomata close when guard cells lose water and shrink.",
        "Photosynthesis", "Easy"
    ))
    items.append(case_q(
        "Human Digestive Enzymes", "Life Processes",
        "During a biology practical, a student studies how carbohydrates, proteins, and fats are broken down sequentially from the mouth to the small intestine.",
        "Name the enzyme in saliva that begins starch digestion.", r"Salivary amylase",
        r"Converts starch to maltose.",
        "What is the role of hydrochloric acid ($HCl$) in the stomach?", r"Creates acidic medium for pepsin to act and kills harmful bacteria",
        r"Pepsin requires acidic pH.",
        "Explain the role of bile salts and villi in the small intestine.", r"Bile salts emulsify large fat globules into small droplets for lipase; villi vastly increase surface area for nutrient absorption",
        r"Villi contain rich blood capillaries.",
        "Human Digestive System", "Easy"
    ))
    items.append(case_q(
        "Cellular Respiration Pathways", "Life Processes",
        "An athlete sprints $400\text{ m}$ at full speed and experiences painful calf muscle cramps, while a baker uses yeast in dough to make bread rise.",
        "What is the common 3-carbon molecule formed in the cytoplasm during the first step of all respiration pathways?", r"Pyruvate",
        r"6-carbon glucose breaks down into 3-carbon pyruvate.",
        "Why did the athlete get muscle cramps?", r"Accumulation of lactic acid from anaerobic respiration in muscle cells due to $O_2$ shortage",
        r"Pyruvate $\rightarrow$ Lactic acid + 2 ATP.",
        "Compare the end products and energy yield of yeast fermentation vs aerobic respiration in mitochondria.", r"Yeast produces ethanol + $CO_2$ (makes dough rise) + 2 ATP; mitochondria produce $CO_2 + H_2O$ + ~38 ATP",
        r"Complete oxidation yields far more ATP.",
        "Respiration", "Easy"
    ))
    items.append(case_q(
        "Plant Vascular Transport", "Life Processes",
        "A tall eucalyptus tree lifts water over $50\text{ m}$ from soil to crown during a sunny afternoon while simultaneously sending sugars from leaves to growing roots.",
        "Which vascular tissue transports water and minerals upwards?", r"Xylem",
        r"Xylem vessels and tracheids.",
        "Which physical process creates the suction pull for daytime water ascent?", r"Transpiration (evaporation of water vapour from stomata)",
        r"Transpiration pull lifts continuous water columns.",
        "Name the tissue that transports sugars and explain why this process (translocation) requires ATP energy.", r"Phloem; ATP is needed to actively load sucrose into sieve tubes, raising osmotic pressure to drive sap to sinks",
        r"Phloem translocation is bidirectional.",
        "Transportation in Plants", "Medium"
    ))
    items.append(case_q(
        "Alveoli & Gas Exchange", "Life Processes",
        "Inside human lungs, the respiratory bronchioles terminate in millions of tiny balloon-like sacs surrounded by dense blood capillaries.",
        "Name these tiny balloon-like sacs.", r"Alveoli",
        r"Primary site of $O_2/CO_2$ exchange.",
        "What prevents the trachea (windpipe) from collapsing when air pressure drops?", r"C-shaped rings of cartilage",
        r"Cartilage rings keep the airway open.",
        "Explain how oxygen and carbon dioxide are transported between alveoli and body tissues.", r"Haemoglobin in RBCs binds $O_2$ to carry it to tissues; $CO_2$ is more soluble in water and travels mostly dissolved in blood plasma",
        r"Diffusion occurs across thin alveolar-capillary walls.",
        "Respiration", "Easy"
    ))

    # Biology Ch 6: Control and Coordination (7)
    items.append(case_q(
        "Reflex Arc & Spinal Cord", "Control and Coordination",
        "While cooking, Amit accidentally touches a hot frying pan and jerks his hand back instantly before even feeling the pain consciously.",
        "What is such an automatic, rapid protective response called?", r"Reflex action",
        r"Involuntary rapid response to a stimulus.",
        "Which organ of the central nervous system coordinates this reflex arc?", r"Spinal cord",
        r"Bypasses slow conscious thinking in the cerebrum.",
        "Trace the 5-step pathway of the reflex arc from heat detection to hand withdrawal.", r"Thermoreceptor (skin) $\rightarrow$ Sensory neuron $\rightarrow$ Spinal cord (relay neuron) $\rightarrow$ Motor neuron $\rightarrow$ Effector (arm muscle contracts)",
        r"Brain is informed afterwards.",
        "Reflex Action", "Easy"
    ))
    items.append(case_q(
        "Plant Phototropism & Auxin", "Control and Coordination",
        "A potted seedling is placed inside a cardboard box open only on one side facing a sunny window. After 3 days, the stem bends distinctly towards the window.",
        "Name this directional growth movement.", r"Positive phototropism",
        r"Shoot grows towards light stimulus.",
        "Name the plant hormone responsible for this bending.", r"Auxin",
        r"Synthesised at the shoot tip.",
        "Explain the mechanism by which auxin causes the stem to bend towards light, and name one plant hormone that inhibits growth.", r"Auxin diffuses to the shaded side and stimulates faster cell elongation there, bending the stem towards light; Growth inhibitor: Abscisic acid",
        r"Differential cell elongation produces curvature.",
        "Plant Hormones", "Easy"
    ))
    items.append(case_q(
        "Endocrine Glands & Diabetes", "Control and Coordination",
        "A patient experiences frequent urination and fatigue, and blood tests show elevated glucose levels. The doctor prescribes insulin injections and dietary control.",
        "Name the endocrine gland whose insufficient hormone secretion caused this condition.", r"Pancreas",
        r"Pancreatic islet cells secrete insulin.",
        "Name the condition diagnosed by the doctor.", r"Diabetes",
        r"Caused by insulin deficiency.",
        "Explain how feedback mechanisms regulate insulin secretion in a healthy person, and name the hormone that prepares the body for emergencies.", r"Rising blood sugar triggers pancreas to secrete more insulin; falling sugar reduces secretion. Emergency hormone: Adrenaline (from adrenal glands)",
        r"Homeostatic feedback maintains blood glucose.",
        "Animal Hormones", "Easy"
    ))
    items.append(case_q(
        "Human Brain Regions", "Control and Coordination",
        "A traffic accident survivor can still breathe and maintain a steady heartbeat, but struggles to balance while walking and cannot recall recent memories.",
        "Which part of the brain controls involuntary breathing and heartbeat?", r"Medulla (hindbrain)",
        r"Medulla regulates vital involuntary functions.",
        "Which part of the hindbrain is likely affected if balance and posture are impaired?", r"Cerebellum",
        r"Cerebellum coordinates posture and precision of voluntary movements.",
        "Which part of the brain handles memory, thinking, and voluntary actions, and how is the brain protected mechanically?", r"Cerebrum (forebrain); protected by the bony cranium (skull) and shock-absorbing cerebrospinal fluid",
        r"Cranium + fluid cushion.",
        "Human Brain", "Easy"
    ))
    items.append(case_q(
        "Synaptic Nerve Transmission", "Control and Coordination",
        "Nerve impulses travel rapidly along a neuron as electrical signals, yet a chemical step is needed at the junction between two consecutive neurons.",
        "What is the junction between two adjacent neurons called?", r"Synapse",
        r"Microscopic gap between axon terminal and next dendrite.",
        "Which part of a neuron receives the incoming signal first?", r"Dendrite",
        r"Dendrites acquire information from receptors or previous neurons.",
        "Explain what happens at the synapse when an electrical impulse reaches the axon terminal.", r"The electrical impulse triggers release of chemical neurotransmitters that diffuse across the synaptic gap and initiate a fresh electrical impulse in the next neuron's dendrite",
        r"Ensures unidirectional signal transmission.",
        "Neurons", "Easy"
    ))
    items.append(case_q(
        "Thyroid & Iodised Salt", "Control and Coordination",
        "Health authorities promote iodised table salt in hilly regions where soil and water are naturally low in iodine, noting a high incidence of neck swelling among residents.",
        "Name the neck-swelling disorder caused by iodine deficiency.", r"Goitre",
        r"Enlargement of the thyroid gland.",
        "Name the hormone whose synthesis requires iodine.", r"Thyroxine",
        r"Secreted by the thyroid gland.",
        "State the main metabolic function of thyroxine and name the gland that secretes growth hormone.", r"Thyroxine regulates carbohydrate, protein, and fat metabolism for balanced growth; Growth hormone is secreted by the pituitary gland",
        r"Deficiency of growth hormone in childhood causes dwarfism.",
        "Animal Hormones", "Easy"
    ))
    items.append(case_q(
        "Mimosa vs Pea Tendril", "Control and Coordination",
        "When touched, the leaflets of a Mimosa pudica plant fold up within a second, whereas a pea plant tendril slowly coils around a wooden stick over several hours.",
        "Is the folding of Mimosa leaves dependent on growth?", r"No, it is a growth-independent (nastic) movement",
        r"Caused by rapid water movement (turgor change) in cells.",
        "What type of tropism is shown by the pea tendril coiling around a stick?", r"Thigmotropism (directional growth in response to touch)",
        r"Growth-dependent directional response.",
        "Explain how the pea tendril coils around the stick and state one example of chemotropism in plants.", r"The side of the tendril away from the stick grows faster (due to auxin) than the touching side, causing coiling; Chemotropism: growth of pollen tube towards the ovule",
        r"Differential growth vs turgor change.",
        "Coordination in Plants", "Medium"
    ))

    # Biology Ch 7: How Do Organisms Reproduce? (7)
    items.append(case_q(
        "Asexual Modes in Organisms", "How Do Organisms Reproduce?",
        "A biology lab examines four slides: (1) Amoeba splitting in two, (2) Yeast with small side buds, (3) Spirogyra filaments breaking into pieces, and (4) Rhizopus releasing dark spores.",
        "Name the asexual reproduction mode in Yeast and in Spirogyra.", r"Yeast: Budding; Spirogyra: Fragmentation",
        r"Yeast forms buds; Spirogyra fragments.",
        "Why do Rhizopus spores survive dry conditions until they reach moist bread?", r"They are covered by thick protective walls",
        r"Thick walls protect spores until favourable moisture arrives.",
        "How does binary fission in Leishmania differ from Amoeba, and how does Plasmodium divide during malaria?", r"Leishmania divides along a definite longitudinal plane (due to its flagellum) while Amoeba divides in any plane; Plasmodium divides by multiple fission into many daughter cells",
        r"Distinct asexual fission patterns.",
        "Asexual Reproduction", "Easy"
    ))
    items.append(case_q(
        "Vegetative Propagation & Tissue Culture", "How Do Organisms Reproduce?",
        "A nursery grows rose plants from stem cuttings, Bryophyllum from notched leaves, and orchids using sterile nutrient agar in flasks.",
        "Where do new plantlets arise on a Bryophyllum leaf?", r"From buds in the notches along the leaf margins",
        r"Adventitious buds drop onto moist soil and grow.",
        "What is the laboratory technique used to grow orchids from a small group of cells called?", r"Tissue culture (micropropagation)",
        r"Cells form a callus before differentiating into plantlets.",
        "State two advantages of vegetative propagation for fruit farmers growing bananas or oranges.", r"(1) Seedless varieties can be propagated; (2) Plants bear flowers and fruits earlier and retain exact parent traits",
        r"Genetically identical clones.",
        "Vegetative Propagation", "Easy"
    ))
    items.append(case_q(
        "Flower Pollination & Fertilisation", "How Do Organisms Reproduce?",
        "Bees visit a hibiscus flower, transferring yellow dust from the anthers to the sticky stigma of another hibiscus plant.",
        "Name this process of pollen transfer between two different plants of the same species.", r"Cross-pollination",
        r"Aided by biotic agents like bees.",
        "Which structure grows down the style to carry the male germ cell to the ovule?", r"Pollen tube",
        r"Guided chemotropically into the ovule.",
        "State what happens to the zygote, ovule, and ovary after fertilisation.", r"Zygote develops into embryo; ovule develops a tough coat and becomes the seed; ovary ripens into the fruit",
        r"Post-fertilisation transformation.",
        "Reproduction in Flowering Plants", "Easy"
    ))
    items.append(case_q(
        "Human Pregnancy & Placenta", "How Do Organisms Reproduce?",
        "After fertilisation in the oviduct, the dividing embryo travels to the uterus, implants in its thick lining, and connects to the mother via a disc-like organ.",
        "Name the site where fertilisation normally occurs in human females.", r"Oviduct (Fallopian tube)",
        r"Sperm meets egg in the oviduct.",
        "Name the disc-like organ that connects the developing embryo to the uterine wall.", r"Placenta",
        r"Contains villi on embryo side and maternal blood spaces.",
        "State two functions of the placenta and explain what happens to the uterine lining if fertilisation does not occur.", r"Placenta supplies glucose/$O_2$ and removes embryo wastes; if unfertilised, the thick lining breaks down and exits as menstruation",
        r"Monthly menstrual cycle.",
        "Human Reproductive System", "Easy"
    ))
    items.append(case_q(
        "Contraception & Reproductive Health", "How Do Organisms Reproduce?",
        "A community health clinic counsels couples on family planning options: condoms, oral pills, Copper-T, vasectomy, and tubectomy.",
        "Which contraceptive method also protects against sexually transmitted diseases like HIV-AIDS?", r"Condom (barrier method)",
        r"Prevents exchange of body fluids.",
        "Where is Copper-T placed, and how does it prevent pregnancy?", r"Inside the uterus; prevents implantation of the embryo",
        r"Intra-uterine contraceptive device.",
        "Differentiate between vasectomy and tubectomy, and explain how oral contraceptive pills prevent pregnancy.", r"Vasectomy blocks vas deferens in males; tubectomy blocks Fallopian tubes in females. Oral pills alter hormone balance to stop ovulation (egg release)",
        r"Surgical vs hormonal contraception.",
        "Reproductive Health", "Easy"
    ))
    items.append(case_q(
        "Male Reproductive System", "How Do Organisms Reproduce?",
        "During puberty, boys develop secondary sexual characteristics and begin producing male gametes in paired glands located inside the scrotum.",
        "Name the hormone secreted by the testes at puberty.", r"Testosterone",
        r"Regulates sperm production and male secondary sexual traits.",
        "Why are testes located outside the abdominal cavity in the scrotum?", r"Sperm formation requires a temperature $2\text{--}3^\circ\text{C}$ lower than normal body temperature",
        r"Lower temperature is vital for viable sperm production.",
        "State the roles of the vas deferens, seminal vesicles, and prostate gland.", r"Vas deferens transports sperms to urethra; seminal vesicles and prostate add fluid secretions for nutrition and easier transport",
        r"Forms semen.",
        "Human Reproductive System", "Easy"
    ))
    items.append(case_q(
        "DNA Copying & Variation", "How Do Organisms Reproduce?",
        "A population of bacteria lives in temperate water ($25^\circ\text{C}$). When global warming raises the water temperature to $40^\circ\text{C}$, most bacteria die, but a few heat-resistant variants survive and multiply.",
        "Why are the offspring of a single bacterium almost identical but not $100\%$ exact copies?", r"Biochemical DNA copying is not completely error-free, introducing minor variations",
        r"Small copying variations occur naturally.",
        "Which mode of reproduction — asexual or sexual — generates much greater variation?", r"Sexual reproduction",
        r"Combines DNA from two distinct individuals.",
        "Explain why variation is beneficial to the species even though it may not benefit an individual in a stable environment.", r"When environmental conditions change drastically, some variant individuals possess traits that allow survival, preventing species extinction",
        r"Basis of species resilience.",
        "Significance of Variation", "Medium"
    ))

    # Biology Ch 8: Heredity (7) [STRICTLY NO EVOLUTION]
    items.append(case_q(
        "Mendel's Tall & Dwarf Peas", "Heredity",
        "Mendel crossed a pure-breeding tall pea plant ($TT$) with a pure-breeding dwarf pea plant ($tt$), obtaining $F_1$ plants, and then self-pollinated $F_1$ to get $400$ $F_2$ plants.",
        "What was the phenotype and genotype of all $F_1$ plants?", r"Tall; $Tt$",
        r"Tallness ($T$) is dominant over dwarfness ($t$).",
        "Write the $F_2$ phenotypic and genotypic ratios.", r"Phenotypic: $3:1$; Genotypic: $1:2:1$",
        r"$TT : Tt : tt = 1 : 2 : 1$.",
        "Out of $400$ $F_2$ plants, how many are expected to be dwarf ($tt$), and how many heterozygous tall ($Tt$)?", r"$100$ dwarf ($tt$) and $200$ heterozygous tall ($Tt$)",
        r"$\frac{1}{4} \times 400 = 100$ and $\frac{2}{4} \times 400 = 200$.",
        "Monohybrid Cross", "Easy"
    ))
    items.append(case_q(
        "Dihybrid Pea Seed Inheritance", "Heredity",
        "Mendel crossed pea plants having round-yellow seeds ($RRYY$) with plants having wrinkled-green seeds ($rryy$). Selfing the $F_1$ hybrids produced $1600$ seeds in $F_2$.",
        "What were the genotype and phenotype of the $F_1$ generation?", r"$RrYy$; Round and Yellow",
        r"Round ($R$) and Yellow ($Y$) are dominant.",
        "State the $F_2$ phenotypic ratio.", r"$9 : 3 : 3 : 1$",
        r"$9$ Round-Yellow : $3$ Round-Green : $3$ Wrinkled-Yellow : $1$ Wrinkled-Green.",
        "Calculate the expected number of wrinkled-yellow seeds out of $1600$, and state what the appearance of new combinations proves.", r"$300$ wrinkled-yellow seeds; proves traits assort independently",
        r"$\frac{3}{16} \times 1600 = 300$; Law of Independent Assortment.",
        "Dihybrid Cross", "Medium"
    ))
    items.append(case_q(
        "Human Sex Determination", "Heredity",
        "A couple has three daughters and is expecting a fourth child. A relative blames the mother, claiming she only produces 'girl genes', so a doctor explains human genetics to them.",
        "What sex chromosomes are present in all human ova (eggs)?", r"Only $X$ chromosomes ($22 + X$)",
        r"Females are homogametic ($XX$).",
        "What two types of sperms are produced by human males?", r"$50\%\,X$-bearing and $50\%\,Y$-bearing sperms",
        r"Males are heterogametic ($XY$).",
        "Explain with a cross why there is a $50\%$ chance of a boy or a girl in the fourth pregnancy too, and why blaming the mother is scientifically wrong.", r"$XX \times XY \rightarrow 50\%\,XX\text{ (girl)}, 50\%\,XY\text{ (boy)}$; father's sperm determines sex, and each pregnancy is an independent $50:50$ event",
        r"Mother always contributes $X$.",
        "Sex Determination", "Easy"
    ))
    items.append(case_q(
        "Genes, Enzymes & Traits", "Heredity",
        "A biology student learns that a gene is a section of DNA providing instructions for a protein, such as an enzyme that synthesises plant growth hormone.",
        "What happens to plant height if the gene produces a highly efficient enzyme?", r"More growth hormone is made, so the plant grows tall",
        r"Normal functional enzyme gives dominant tall trait.",
        "What happens if an altered gene produces a less efficient enzyme?", r"Less hormone is produced, resulting in a dwarf plant",
        r"Recessive trait results from reduced enzyme activity.",
        "Why do sexually reproducing organisms have two copies of each gene, and how is chromosome number kept constant across generations?", r"One copy comes from each parent; meiosis halves chromosomes to $n$ in gametes and fertilisation restores $2n$ in zygote",
        r"Prevents chromosome doubling.",
        "Heredity", "Medium"
    ))
    items.append(case_q(
        "Test Cross in Garden Peas", "Heredity",
        "A farmer has a tall pea plant with purple flowers, but does not know whether its tallness genotype is $TT$ or $Tt$. She crosses it with a dwarf plant ($tt$) and gets $48$ tall and $52$ dwarf offspring.",
        "What is the genotype of the unknown tall parent?", r"$Tt$ (heterozygous tall)",
        r"Presence of dwarf ($tt$) offspring proves the tall parent carried a $t$ allele.",
        "Why did the farmer cross it with a dwarf ($tt$) plant instead of another tall plant?", r"A homozygous recessive ($tt$) tester reveals the hidden recessive allele in a single generation",
        r"Standard test cross.",
        "Show the Punnett square for $Tt \times tt$ and state the theoretical phenotypic and genotypic ratios.", r"$Tt \times tt \rightarrow Tt, Tt, tt, tt$; both ratios are $1 : 1$",
        r"$50\%$ tall, $50\%$ dwarf.",
        "Monohybrid Cross", "Medium"
    ))
    items.append(case_q(
        "Non-Genetic Sex Determination", "Heredity",
        "While studying animal reproduction, students learn that not all animals determine sex via $X$ and $Y$ chromosomes like humans.",
        "How is sex determined in certain reptiles like turtles and crocodiles?", r"By the temperature at which fertilised eggs are incubated",
        r"Environmental temperature cues sex development.",
        "What unusual sex-determination feature is observed in snails?", r"Snails can change their sex during their lifetime",
        r"Shows sex is not always genetically fixed.",
        "Contrast this with human sex determination, stating how many total pairs of chromosomes humans have.", r"Humans have $23$ pairs ($22$ autosomes + $1$ sex pair $XX/XY$) where sex is genetically fixed at fertilisation",
        r"Genetic vs environmental sex determination.",
        "Sex Determination", "Easy"
    ))
    items.append(case_q(
        "Earlobe Attachment Inheritance", "Heredity",
        "Free earlobes ($F$) are dominant over attached earlobes ($f$) in humans. Two parents with free earlobes ($Ff$ and $Ff$) have a child with attached earlobes.",
        "What is the genotype of the child with attached earlobes?", r"$ff$",
        r"Recessive trait expresses only in homozygous $ff$ condition.",
        "What is the probability that their next child will have free earlobes?", r"$\frac{3}{4}$ ($75\%$)",
        r"$Ff \times Ff \rightarrow 1\,FF : 2\,Ff : 1\,ff$.",
        "Why is earlobe attachment an inherited trait, whereas knowing how to ride a bicycle is an acquired trait?", r"Earlobe type is coded in germ-cell DNA passed to offspring, whereas cycling alters only somatic/brain connections and not germ-cell DNA",
        r"Only germ-cell DNA changes are inherited.",
        "Inherited Traits", "Easy"
    ))

    # Biology Ch 13: Our Environment (7)
    items.append(case_q(
        "Grassland Energy Pyramid", "Our Environment",
        "In a grassland ecosystem, green grass captures $1\%$ of $200000\text{ J}$ of incident solar energy. A food chain runs: Grass $\rightarrow$ Grasshopper $\rightarrow$ Frog $\rightarrow$ Snake.",
        "How much energy is captured by the grass?", r"$2000\text{ J}$",
        r"$1\%$ of $200000\text{ J} = 2000\text{ J}$.",
        "How much energy reaches the Frog?", r"$20\text{ J}$",
        r"Grasshopper gets $200\text{ J}$; Frog gets $20\text{ J}$ ($10\%$ law).",
        "How much energy reaches the Snake, and why can't this chain easily support two more trophic levels above the Snake?", r"$2\text{ J}$; after 4 levels, usable energy becomes too tiny ($0.2\text{ J}, 0.02\text{ J}$) to sustain a viable population",
        r"$90\%$ energy loss at each trophic step.",
        "Energy Transfer", "Medium"
    ))
    items.append(case_q(
        "Lake Pesticide Biomagnification", "Our Environment",
        "After heavy rains, pesticide runoff from nearby farms enters a freshwater lake. Ecologists measure pesticide concentrations in plankton, small fish, large fish, and fish-eating cranes.",
        "What is this progressive increase in chemical concentration up the food chain called?", r"Biological magnification",
        r"Non-biodegradable toxins accumulate up trophic levels.",
        "Which organism in the lake food chain will have the highest pesticide concentration?", r"Fish-eating cranes",
        r"Top carnivores accumulate maximum toxin levels.",
        "Explain why pesticide levels rise at each trophic level and why humans are also at high risk.", r"Pesticides are neither metabolised nor excreted, so each predator consumes and retains toxins from many prey; humans sit at the top of food chains",
        r"Persistent chemicals concentrate upwards.",
        "Biological Magnification", "Easy"
    ))
    items.append(case_q(
        "Stratospheric Ozone Shield", "Our Environment",
        "Satellite measurements in the 1980s revealed a sharp decline in stratospheric ozone over Antarctica, prompting the 1987 Montreal Protocol.",
        "Write the two-step formation of ozone ($O_3$) from oxygen in the upper atmosphere.", r"$O_2 \xrightarrow{UV} O + O$; $O + O_2 \rightarrow O_3$",
        r"UV splits $O_2$ into free $O$ atoms that combine with $O_2$.",
        "Name the synthetic chemicals mainly responsible for ozone depletion.", r"Chlorofluorocarbons (CFCs)",
        r"Used in older refrigerators, ACs, and aerosols.",
        "State two harmful effects of increased UV radiation reaching Earth and what the 1987 Montreal Protocol achieved.", r"Causes skin cancer and cataracts (and harms crops/plankton); Montreal Protocol froze CFC production at 1986 levels",
        r"Global environmental treaty.",
        "Ozone Layer", "Easy"
    ))
    items.append(case_q(
        "School Zero-Waste Drive", "Our Environment",
        "A school eco-club audits canteen waste and finds banana peels, leftover food, paper napkins, plastic wrappers, and aluminium foil.",
        "Separate the listed items into biodegradable and non-biodegradable wastes.", r"Biodegradable: banana peels, leftover food, paper napkins; Non-biodegradable: plastic wrappers, aluminium foil",
        r"Natural organic matter vs synthetic/metal waste.",
        "Why do microbes break down banana peels in weeks while plastic wrappers persist for centuries?", r"Microbial enzymes are specific and cannot break down synthetic plastic polymers",
        r"Enzyme specificity.",
        "Suggest two eco-friendly ways the school can manage these two waste streams separately.", r"Compost biodegradable wet waste into garden manure; collect clean plastic/foil for recycling and switch to reusable plates/steel bottles",
        r"Segregation + composting + recycling.",
        "Biodegradable and Non-biodegradable", "Easy"
    ))
    items.append(case_q(
        "Forest Food Web Stability", "Our Environment",
        "In a forest, rabbits and deer eat grass; foxes eat rabbits; tigers eat deer and rabbits; snakes eat mice; hawks eat mice and snakes.",
        "Identify one $3$-step food chain and one $4$-step food chain from this forest.", r"3-step: Grass $\rightarrow$ Deer $\rightarrow$ Tiger; 4-step: Grass $\rightarrow$ Mouse $\rightarrow$ Snake $\rightarrow$ Hawk",
        r"Multiple pathways coexist.",
        "What happens to the grass and tiger populations if all deer are hunted out, assuming tigers only ate deer?", r"Grass overgrows unchecked and tigers starve/decline",
        r"Disruption of one trophic link affects adjacent levels.",
        "Why is a food web more stable than a single isolated food chain?", r"In a food web, predators have alternative prey (e.g., tigers can switch to rabbits), preventing complete population collapse",
        r"Redundancy increases ecological stability.",
        "Food Webs", "Easy"
    ))
    items.append(case_q(
        "Aquarium vs Natural Pond", "Our Environment",
        "A student sets up a glass aquarium at home with goldfish, water, and plastic plants, while her school has a natural outdoor pond with algae, fish, snails, and mud.",
        "Classify the aquarium and the natural pond as natural or artificial ecosystems.", r"Aquarium: artificial (man-made); Pond: natural ecosystem",
        r"Human-built vs naturally self-sustaining.",
        "Name two abiotic components common to both ecosystems.", r"Water and dissolved oxygen (or light/temperature)",
        r"Non-living physical factors.",
        "Why must the home aquarium be cleaned every few weeks, whereas the natural pond does not need manual cleaning?", r"The pond has decomposers (bacteria/fungi) in mud that break down fish waste and recycle nutrients, whereas the aquarium lacks sufficient decomposers",
        r"Decomposers are nature's recyclers.",
        "Ecosystems", "Easy"
    ))
    items.append(case_q(
        "Unidirectional Energy & Decomposers", "Our Environment",
        "An ecologist traces energy and nutrient movement in a woodland: sunlight fuels oak trees, caterpillars eat leaves, birds eat caterpillars, and fungi/bacteria decompose dead leaves.",
        "Which trophic level do the oak trees and caterpillars occupy respectively?", r"Oak trees: 1st trophic level (producers); Caterpillars: 2nd trophic level (primary consumers)",
        r"Autotrophs at base, herbivores second.",
        "What is the role of fungi and bacteria in this woodland?", r"Decomposers — break down dead organic matter and return mineral nutrients to the soil",
        r"Nutrients cycle, whereas energy flows one-way.",
        "Explain why nutrients can be recycled endlessly in the woodland, whereas energy flow is strictly unidirectional.", r"Decomposers return mineral atoms to soil for plants to reuse, but energy captured by plants is lost as heat at every trophic step and cannot return to the Sun",
        r"Cyclic nutrient flow vs unidirectional energy flow.",
        "Energy Transfer", "Medium"
    ))

    return items

if __name__ == "__main__":
    cs1 = get_case_studies_part1()
    print("Science Case Studies Part 1 count:", len(cs1))
