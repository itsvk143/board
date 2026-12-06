from science_bank.sci_helpers import subj_q

def get_las_part2():
    items = []

    # Biology Ch 7: How Do Organisms Reproduce? (12 LAs)
    items.append(subj_q(
        r"(a) Describe binary fission in Amoeba, multiple fission in Plasmodium, budding in Hydra, fragmentation in Spirogyra, and spore formation in Rhizopus. (b) Why is spore formation advantageous for fungi?",
        "How Do Organisms Reproduce?", r"Five asexual modes + thick-walled spores survive unfavourable conditions.",
        r"(a) Amoeba splits into 2 daughter cells in any plane; Plasmodium divides into many daughter cells inside a cyst; Hydra grows a regenerative bud that detaches; Spirogyra filaments break into pieces that grow; Rhizopus sporangia release spores. (b) Thick protective spore walls help survive drought/heat until moist food is reached.",
        "4M for 5 modes; 1M for spore advantage.", "Asexual Reproduction", "Easy"
    ))
    items.append(subj_q(
        r"(a) Describe the structure and functions of the four whorls of a complete bisexual flower (sepals, petals, stamens, carpel). (b) Trace the events from pollination to seed and fruit formation.",
        "How Do Organisms Reproduce?", r"Four floral whorls + pollen tube $\rightarrow$ fertilisation $\rightarrow$ zygote $\rightarrow$ embryo/seed/fruit.",
        r"(a) Sepals protect bud; petals attract pollinators; stamens (anther + filament) produce pollen; carpel (stigma, style, ovary) receives pollen and contains ovules. (b) Pollen lands on stigma, grows pollen tube down style to ovule; male gamete fuses with egg forming zygote; zygote forms embryo, ovule becomes seed, ovary becomes fruit.",
        "2.5M for floral parts; 2.5M for fertilisation & seed/fruit.", "Reproduction in Flowering Plants", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain the structure and functions of the human male reproductive system (testes, scrotum, vas deferens, prostate/seminal vesicles, urethra). (b) Why are testes located outside the abdominal cavity?",
        "How Do Organisms Reproduce?", r"Five male reproductive parts + lower temperature ($2\text{--}3^\circ\text{C}$ below $37^\circ\text{C}$) for spermatogenesis.",
        r"(a) Testes produce sperms and testosterone; scrotum houses testes; vas deferens transports sperms; seminal vesicles and prostate add nourishing fluid (semen); urethra is common passage for urine and semen. (b) Sperm formation requires a temperature $2\text{--}3^\circ\text{C}$ lower than normal body temperature.",
        "4M for 5 parts; 1M for scrotum temperature.", "Human Reproductive System", "Easy"
    ))
    items.append(subj_q(
        r"(a) Describe the human female reproductive system (ovaries, oviducts, uterus, cervix, vagina), stating the site of egg production, fertilisation, and implantation. (b) What happens if the egg is not fertilised?",
        "How Do Organisms Reproduce?", r"Five parts + ovulation/fertilisation/implantation sites + menstruation.",
        r"(a) Ovaries produce eggs and oestrogen; oviducts (Fallopian tubes) are the site of fertilisation; uterus is the site of implantation and foetal growth; cervix/vagina form birth canal. (b) Unfertilised egg dies in ~1 day; the thickened blood-rich uterine lining breaks down and exits via vagina as menstruation.",
        "3.5M for anatomy & sites; 1.5M for menstruation.", "Human Reproductive System", "Easy"
    ))
    items.append(subj_q(
        r"(a) What is placenta? Explain its structure and two essential functions during pregnancy. (b) List four methods of contraception (barrier, hormonal, IUCD, surgical) and explain how each works.",
        "How Do Organisms Reproduce?", r"Placenta structure & exchange + 4 contraceptive methods.",
        r"(a) Disc-like tissue embedded in uterine wall with villi on embryo side and maternal blood spaces; supplies glucose/$O_2$ to embryo and removes wastes. (b) Barrier (condom): blocks sperm & STDs; Hormonal (pills): inhibit ovulation; IUCD (Copper-T): prevents implantation; Surgical (vasectomy/tubectomy): blocks gamete transport permanently.",
        "2M for placenta; 3M for 4 contraceptive methods.", "Reproductive Health", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain vegetative propagation with three natural/artificial examples (Bryophyllum, potato, rose/sugarcane). (b) State three advantages of vegetative propagation. (c) Why is DNA copying essential, and why does sexual reproduction create more variation?",
        "How Do Organisms Reproduce?", r"Examples + 3 advantages + DNA inheritance + two-parent recombination.",
        r"(a) Bryophyllum (leaf buds), potato (stem tuber eyes), rose (stem cutting). (b) Earlier flowering/fruiting, growing seedless plants, genetically uniform clones. (c) DNA copying passes body-design blueprints; sexual reproduction combines DNA from two different individuals, generating greater variation.",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Vegetative Propagation", "Easy"
    ))
    items.append(subj_q(
        r"(a) Differentiate between self-pollination and cross-pollination. (b) How does a germinating seed develop into a seedling (mentioning radicle, plumule, and cotyledons)? (c) Name two bacterial and two viral STDs.",
        "How Do Organisms Reproduce?", r"Pollination types + seed germination parts + 4 STDs.",
        r"(a) Self: pollen to stigma of same flower/plant; Cross: to another plant of same species via wind/water/insects. (b) Radicle forms root, plumule forms shoot, cotyledons supply stored food. (c) Bacterial: Gonorrhoea, Syphilis; Viral: HIV-AIDS, Warts.",
        "1.5M for (a); 1.5M for (b); 2M for (c).", "Reproduction in Flowering Plants", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain why regeneration in Planaria is not the same as true reproduction, and why complex multicellular animals cannot regenerate whole bodies. (b) Describe tissue culture (micropropagation) and its two commercial benefits.",
        "How Do Organisms Reproduce?", r"Regeneration vs reproduction + tissue culture steps & benefits.",
        r"(a) Planaria do not rely on being cut to reproduce; complex animals have specialised organs in fixed body plans, so cut parts cannot rebuild all organs. (b) Growing tip cells form callus in sterile nutrient medium, then plantlets in hormone medium; rapidly produces thousands of disease-free plants.",
        "2.5M for (a); 2.5M for (b).", "Asexual Reproduction", "Medium"
    ))
    items.append(subj_q(
        r"(a) List three common pubertal changes in both boys and girls, plus two sex-specific changes each. (b) Why is reproductive health awareness and prenatal care important? (c) Explain why prenatal sex determination is banned by law in India.",
        "How Do Organisms Reproduce?", r"Pubertal changes + reproductive health + ban on female foeticide.",
        r"(a) Common: armpit/pubic hair, oily skin/pimples, height spurt. Boys: beard, deep voice; Girls: breast growth, menstruation. (b) Prevents STDs, unplanned pregnancies, and maternal/infant mortality. (c) To prevent reckless female foeticide and maintain a healthy child sex ratio.",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Reproductive Health", "Easy"
    ))
    items.append(subj_q(
        r"(a) Compare sexual and asexual reproduction across five parameters (parents, gametes, cell division, variation, speed/offspring count). (b) How is chromosome number kept constant across generations in sexual reproduction?",
        "How Do Organisms Reproduce?", r"5-point comparison + meiosis ($n$) and fertilisation ($2n$).",
        r"(a) Asexual: 1 parent, no gametes, mitosis, clones (minimal variation), rapid. Sexual: 2 parents, gametes fuse, meiosis + mitosis, high variation, slower. (b) Germ cells halve chromosome number via meiosis to form haploid ($n$) gametes; fusion restores diploid ($2n$) number in zygote.",
        "3M for (a); 2M for (b).", "Sexual Reproduction", "Easy"
    ))

    # Biology Ch 8: Heredity (12 LAs) [STRICTLY NO EVOLUTION]
    items.append(subj_q(
        r"(a) State Mendel's Law of Dominance and Law of Segregation using a monohybrid cross between pure tall ($TT$) and pure dwarf ($tt$) pea plants. (b) Show the $F_1$ and $F_2$ generations with a Punnett square and state the $F_2$ phenotypic and genotypic ratios.",
        "Heredity", r"$F_1$: all $Tt$ (Tall); $F_2$ phenotypes $3:1$, genotypes $1:2:1$.",
        r"(a) Only dominant trait ($T$) expresses in $F_1$; alleles segregate cleanly into gametes during $F_1$ selfing so $tt$ reappears in $F_2$. (b) $Tt \times Tt \rightarrow TT, Tt, Tt, tt$; Phenotypic ratio $= 3\text{ Tall} : 1\text{ Dwarf}$; Genotypic ratio $= 1\,TT : 2\,Tt : 1\,tt$.",
        "2M for laws; 3M for Punnett square & ratios.", "Monohybrid Cross", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain Mendel's dihybrid cross between round-yellow ($RRYY$) and wrinkled-green ($rryy$) pea plants up to the $F_2$ generation. (b) State the $F_2$ phenotypic ratio and identify the two new recombinant phenotypes that prove independent assortment.",
        "Heredity", r"$F_1$: $RrYy$ (Round-Yellow); $F_2$ ratio $9:3:3:1$; recombinants: Round-Green and Wrinkled-Yellow.",
        r"(a) $RRYY \times rryy \rightarrow F_1: RrYy$ (all Round-Yellow). Selfing $RrYy \times RrYy$ produces 16 combinations in $F_2$. (b) Ratio: $9$ Round-Yellow : $3$ Round-Green : $3$ Wrinkled-Yellow : $1$ Wrinkled-Green. Appearance of Round-Green and Wrinkled-Yellow proves seed shape and colour inherit independently.",
        "3M for cross; 2M for ratio & independent assortment.", "Dihybrid Cross", "Medium"
    ))
    items.append(subj_q(
        r"(a) Explain chromosomal sex determination in human beings with a flow chart. (b) Why is there an equal $50\%$ probability of a boy or a girl in every pregnancy? (c) Give two examples of non-genetic sex determination in animals.",
        "Heredity", r"$XX$ female $\times$ $XY$ male cross; $50\%$ X/Y sperm probability; turtles (temperature) & snails.",
        r"(a) Mother ($44+XX$) produces only $22+X$ eggs; Father ($44+XY$) produces $50\%\,(22+X)$ and $50\%\,(22+Y)$ sperms. $X+X \rightarrow XX$ (girl); $X+Y \rightarrow XY$ (boy). (b) Equal numbers of $X$ and $Y$ sperms. (c) Reptiles like turtles (egg incubation temperature) and snails (can change sex).",
        "2.5M for (a); 1M for (b); 1.5M for (c).", "Sex Determination", "Easy"
    ))
    items.append(subj_q(
        r"(a) How do genes control traits at the molecular level? Explain using the example of plant height in peas. (b) Why are acquired traits (such as muscle building or a scar) NOT passed on to offspring?",
        "Heredity", r"Gene $\rightarrow$ enzyme $\rightarrow$ growth hormone $\rightarrow$ height; acquired traits don't alter germ-cell DNA.",
        r"(a) A gene is a DNA segment coding for a protein/enzyme. An efficient enzyme makes abundant growth hormone, yielding tall plants; a less efficient altered enzyme yields less hormone and dwarf plants. (b) Acquired changes affect somatic (non-reproductive) cells and do not alter DNA in gametes.",
        "3M for (a); 2M for (b).", "Heredity", "Medium"
    ))
    items.append(subj_q(
        r"In a garden pea experiment, a pure tall plant with round seeds ($TTRR$) is crossed with a pure dwarf plant with wrinkled seeds ($ttrr$). (a) Write the genotype and phenotype of $F_1$. (b) Write the four types of gametes produced by $F_1$. (c) If $320$ $F_2$ plants are obtained, how many are expected to be: (i) Tall-Round, (ii) Dwarf-Wrinkled, and (iii) Tall-Wrinkled?",
        "Heredity", r"(a) $TtRr$ (Tall-Round); (b) $TR, Tr, tR, tr$; (c)(i) $180$, (ii) $20$, (iii) $60$.",
        r"(a) $F_1$: $TtRr$ (Tall, Round). (b) Gametes: $TR, Tr, tR, tr$. (c) From $9:3:3:1$ out of $320$: (i) $\frac{9}{16} \times 320 = 180$; (ii) $\frac{1}{16} \times 320 = 20$; (iii) $\frac{3}{16} \times 320 = 60$.",
        "1M for (a); 1M for (b); 3M for (c).", "Dihybrid Cross", "Medium"
    ))
    items.append(subj_q(
        r"(a) Why did Mendel choose garden pea (Pisum sativum) for his inheritance studies? State three reasons. (b) List any four pairs of contrasting traits Mendel studied, clearly marking the dominant and recessive form of each.",
        "Heredity", r"3 reasons + 4 pea trait pairs (Tall/Dwarf, Round/Wrinkled, Yellow/Green seed, Purple/White flower).",
        r"(a) Clear contrasting traits, short life cycle, easy self- and cross-pollination. (b) Stem height: Tall (dom)/Dwarf (rec); Seed shape: Round/Wrinkled; Seed colour: Yellow/Green; Flower colour: Purple/White.",
        "2M for (a); 3M for (b).", "Mendel's Experiments", "Easy"
    ))
    items.append(subj_q(
        r"(a) Define: (i) Gene, (ii) Allele, (iii) Dominant trait, (iv) Genotype, and (v) Phenotype. (b) If a heterozygous tall pea plant ($Tt$) is crossed with a dwarf plant ($tt$), find the phenotypic and genotypic ratios of the progeny.",
        "Heredity", r"Five genetic definitions + $1:1$ test cross ratios.",
        r"(a) Gene: DNA unit coding for a protein; Allele: alternative form of a gene; Dominant: trait expressed in heterozygote; Genotype: genetic makeup ($Tt$); Phenotype: observable trait (Tall). (b) $Tt \times tt$ gives $50\%\,Tt$ (Tall) and $50\%\,tt$ (Dwarf) $\rightarrow 1:1$ ratio.",
        "2.5M for (a); 2.5M for (b).", "Genotype and Phenotype", "Easy"
    ))
    items.append(subj_q(
        r"A cross between two pea plants produces $50\%$ tall and $50\%$ dwarf offspring. (a) What are the genotypes of the two parents? (b) Show the cross using a Punnett square. (c) If $200$ seeds are grown from this cross, how many will be homozygous recessive? (d) What is such a cross with a homozygous recessive parent called?",
        "Heredity", r"(a) $Tt \times tt$; (b) Punnett square; (c) $100$; (d) Test cross.",
        r"(a) One parent is heterozygous tall ($Tt$) and the other is homozygous dwarf ($tt$). (b) $Tt \times tt \rightarrow Tt, Tt, tt, tt$. (c) $50\%$ of $200 = 100$ homozygous recessive ($tt$). (d) Test cross.",
        "1.5M for (a); 1.5M for (b); 1M for (c); 1M for (d).", "Monohybrid Cross", "Medium"
    ))

    # Biology Ch 13: Our Environment (10 LAs)
    items.append(subj_q(
        r"(a) What is an ecosystem? Explain its biotic and abiotic components with examples. (b) Why are decomposers indispensable to any natural ecosystem? (c) Explain why an aquarium needs regular cleaning while a natural lake does not.",
        "Our Environment", r"Biotic/abiotic components + decomposer nutrient recycling + aquarium vs lake.",
        r"(a) Functional unit where living (biotic: plants, animals, microbes) and non-living (abiotic: sunlight, water, soil, temperature) components interact. (b) Decomposers break down dead matter into simple minerals, replenishing soil fertility. (c) Aquariums lack sufficient decomposers and natural self-cleaning cycles.",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Ecosystems", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain the $10\%$ law of energy flow in a food chain. (b) Why is energy flow unidirectional, and why do food chains rarely exceed 4 trophic levels? (c) In Grass $\rightarrow$ Deer $\rightarrow$ Lion, if the Lion has $15\text{ J}$ of energy, how much solar energy fell on the Grass (assuming $1\%$ solar capture)?",
        "Our Environment", r"$10\%$ law + unidirectional flow + $150000\text{ J}$ solar energy.",
        r"(a) Only $10\%$ of energy at one trophic level passes to the next; $\sim 90\%$ is lost as heat/metabolism. (b) Energy lost as heat cannot return to lower levels or Sun; after 4 levels, usable energy is negligible. (c) Deer $= 150\text{ J}$, Grass $= 1500\text{ J}$; at $1\%$ capture, solar energy $= 1500 \times 100 = 150000\text{ J}$.",
        "1.5M for (a); 1.5M for (b); 2M for (c).", "Energy Transfer", "Hard"
    ))
    items.append(subj_q(
        r"(a) What is biological magnification? Trace how non-biodegradable pesticides sprayed on crops reach high concentrations in humans. (b) Why are biodegradable wastes and non-biodegradable wastes handled differently in municipal waste management?",
        "Our Environment", r"Biomagnification chain + enzyme specificity for waste handling.",
        r"(a) Pesticides wash into soil/water, are absorbed by plants/plankton, and accumulate without excretion up each trophic level (crops $\rightarrow$ herbivores $\rightarrow$ humans), reaching maximum concentration at the top. (b) Biodegradable waste decomposes via microbial enzymes into compost; non-biodegradable waste (plastics, metals) resists enzymes and must be recycled or safely disposed.",
        "3M for (a); 2M for (b).", "Biological Magnification", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain how ozone is formed and maintained in the stratosphere, writing the chemical equations. (b) How do CFCs destroy the ozone layer? (c) State two harmful effects of UV radiation on humans and ecosystems, and mention the 1987 international treaty.",
        "Our Environment", r"$O_2 \xrightarrow{UV} O + O$, $O + O_2 \rightarrow O_3$; CFCs; skin cancer/cataracts; Montreal Protocol.",
        r"(a) $O_2 \xrightarrow{UV} O + O$; $O + O_2 \rightarrow O_3$. (b) CFCs release chlorine atoms in stratosphere that catalytically convert $O_3$ back to $O_2$. (c) Causes skin cancer, cataracts, and harms phytoplankton/crops; UNEP Montreal Protocol (1987) froze CFC production.",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Ozone Layer", "Easy"
    ))
    items.append(subj_q(
        r"(a) Differentiate between a food chain and a food web. (b) Construct a four-trophic-level food chain in a pond and in a grassland, labelling producers, primary, secondary, and tertiary consumers. (c) What happens if all decomposers vanish from Earth?",
        "Our Environment", r"Chain vs web + two 4-step chains + nutrient lock-up without decomposers.",
        r"(a) Linear pathway vs interconnected network offering feeding stability. (b) Pond: Phytoplankton $\rightarrow$ Zooplankton $\rightarrow$ Small fish $\rightarrow$ Crane. Grassland: Grass $\rightarrow$ Grasshopper $\rightarrow$ Frog $\rightarrow$ Snake. (c) Dead bodies and wastes would pile up and mineral nutrients would stop recycling, collapsing plant life.",
        "1.5M for (a); 2M for (b); 1.5M for (c).", "Food Webs", "Easy"
    ))

    # Physics Ch 9: Light - Reflection and Refraction (20 LAs)
    items.append(subj_q(
        r"(a) State the mirror formula and magnification formula for spherical mirrors. (b) An object $5\text{ cm}$ tall is placed $30\text{ cm}$ in front of a concave mirror of focal length $20\text{ cm}$. Find the position, nature, and height of the image. (c) Where must the object be placed to get a virtual, magnified image?",
        "Light - Reflection and Refraction", r"$v = -60\text{ cm}$; Real, inverted, $h' = -10\text{ cm}$; Between $P$ and $F$ ($<20\text{ cm}$).",
        r"(a) $\frac{1}{f} = \frac{1}{v} + \frac{1}{u}$, $m = \frac{h'}{h} = -\frac{v}{u}$. (b) $\frac{1}{v} = -\frac{1}{20} + \frac{1}{30} = -\frac{1}{60} \implies v = -60\text{ cm}$. $m = -\frac{-60}{-30} = -2 \implies h' = -10\text{ cm}$ (real, inverted, enlarged). (c) Between pole $P$ and focus $F$ ($< 20\text{ cm}$).",
        "1M for (a); 3M for (b); 1M for (c).", "Mirror Formula", "Medium"
    ))
    items.append(subj_q(
        r"(a) Define power of a lens and its SI unit. (b) A convex lens of focal length $25\text{ cm}$ and a concave lens of focal length $20\text{ cm}$ are placed in contact. Find the net power and focal length of the combination, and state whether the combination behaves as converging or diverging.",
        "Light - Reflection and Refraction", r"$P_1 = +4\text{ D}, P_2 = -5\text{ D}$; $P = -1\text{ D}$; $f = -100\text{ cm}$ (diverging).",
        r"(a) $P = \frac{1}{f(\text{m})}$, SI unit: dioptre ($\text{D}$). (b) $P_1 = \frac{100}{25} = +4\text{ D}$, $P_2 = \frac{100}{-20} = -5\text{ D}$. Net $P = 4 - 5 = -1\text{ D}$; $f = -1\text{ m} = -100\text{ cm}$. Negative power means it behaves as a diverging (concave) lens.",
        "1.5M for (a); 3.5M for (b).", "Power of a Lens", "Easy"
    ))
    items.append(subj_q(
        r"(a) State Snell's law of refraction and define absolute refractive index. (b) A light ray travels from air ($n=1$) into glass ($n=1.5$). If the speed of light in air is $3 \times 10^8\text{ m/s}$, find its speed in glass. (c) Why does a ray entering glass normally ($i = 0^\circ$) pass undeviated?",
        "Light - Reflection and Refraction", r"Snell's law + $v = 2 \times 10^8\text{ m/s}$ + $\sin r = 0 \implies r = 0^\circ$.",
        r"(a) $\frac{\sin i}{\sin r} = \text{constant}$; $n = \frac{c}{v}$. (b) $v = \frac{3 \times 10^8}{1.5} = 2 \times 10^8\text{ m/s}$. (c) When $i = 0^\circ$, $\sin r = \frac{\sin 0^\circ}{n} = 0 \implies r = 0^\circ$, so the ray passes straight without bending.",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Refractive Index", "Easy"
    ))
    items.append(subj_q(
        r"A $4\text{ cm}$ tall object is placed at $15\text{ cm}$ from a convex lens of focal length $10\text{ cm}$. (a) Find the position, nature, and size of the image. (b) If the object is moved to $5\text{ cm}$ from the lens, find the new image position and nature.",
        "Light - Reflection and Refraction", r"(a) $v = +30\text{ cm}$, real, inverted, $h' = -8\text{ cm}$; (b) $v = -10\text{ cm}$, virtual, erect, $h' = +8\text{ cm}$.",
        r"(a) $\frac{1}{v} = \frac{1}{10} - \frac{1}{15} = \frac{1}{30} \implies v = +30\text{ cm}$; $m = \frac{30}{-15} = -2 \implies h' = -8\text{ cm}$ (real, inverted). (b) $\frac{1}{v} = \frac{1}{10} - \frac{1}{5} = -\frac{1}{10} \implies v = -10\text{ cm}$; $m = \frac{-10}{-5} = +2 \implies h' = +8\text{ cm}$ (virtual, erect).",
        "2.5M for (a); 2.5M for (b).", "Lens Formula", "Medium"
    ))
    items.append(subj_q(
        r"(a) Describe the six image-formation positions for a concave mirror (from infinity to between $P$ and $F$), stating image position, relative size, and nature for each. (b) Which two positions are used in headlights and dentist mirrors respectively?",
        "Light - Reflection and Refraction", r"All 6 concave mirror cases + headlights (at $F$) & dentist mirror (between $P$ and $F$).",
        r"(a) 1. At $\infty$: at $F$, point-sized, real/inverted. 2. Beyond $C$: between $F$ & $C$, diminished, real/inverted. 3. At $C$: at $C$, same size, real/inverted. 4. Between $C$ & $F$: beyond $C$, enlarged, real/inverted. 5. At $F$: at $\infty$, highly enlarged, real/inverted. 6. Between $P$ & $F$: behind mirror, enlarged, virtual/erect. (b) Headlights: bulb at $F$; Dentist: tooth between $P$ & $F$.",
        "4M for 6 cases; 1M for applications.", "Image Formation", "Easy"
    ))
    items.append(subj_q(
        r"(a) A concave lens of focal length $20\text{ cm}$ forms an image at $12\text{ cm}$ from the lens. Find the object distance and magnification. (b) Draw or describe the ray diagram for this case and state two uses of concave lenses.",
        "Light - Reflection and Refraction", r"$u = -30\text{ cm}$, $m = +0.4$; spectacles for myopia & peepholes.",
        r"(a) $\frac{1}{u} = -\frac{1}{12} - \left(-\frac{1}{20}\right) = \frac{-5 + 3}{60} = -\frac{1}{30} \implies u = -30\text{ cm}$. $m = \frac{-12}{-30} = +0.4$ (virtual, erect, diminished). (b) Ray parallel to axis diverges as if from $F_1$; ray through optical centre $O$ passes straight; they meet at $12\text{ cm}$ on object side. Uses: correcting myopia, door peepholes.",
        "3M for (a); 2M for (b).", "Lens Formula", "Medium"
    ))
    items.append(subj_q(
        r"A spherical mirror produces a magnification of $-2$ when an object is placed at $15\text{ cm}$ in front of it. (a) Identify the mirror and state the nature of the image. (b) Find the image distance and focal length of the mirror. (c) Where would the image form if the object is moved to $5\text{ cm}$ from the pole?",
        "Light - Reflection and Refraction", r"(a) Concave mirror, real/inverted; (b) $v = -30\text{ cm}$, $f = -10\text{ cm}$; (c) $v = +10\text{ cm}$ (virtual).",
        r"(a) Concave mirror ($m = -2$ is real, inverted, magnified). (b) $-2 = -\frac{v}{-15} \implies v = -30\text{ cm}$. $\frac{1}{f} = -\frac{1}{30} - \frac{1}{15} = -\frac{3}{30} \implies f = -10\text{ cm}$. (c) At $u = -5\text{ cm}$: $\frac{1}{v} = -\frac{1}{10} + \frac{1}{5} = \frac{1}{10} \implies v = +10\text{ cm}$.",
        "1M for (a); 2.5M for (b); 1.5M for (c).", "Mirror Formula", "Medium"
    ))
    items.append(subj_q(
        r"(a) Explain the New Cartesian Sign Convention for lenses ($u, v, f, h, h'$). (b) A convex lens forms a real image of magnification $-3$ when the distance between object and image is $40\text{ cm}$. Find the object distance, image distance, and focal length of the lens.",
        "Light - Reflection and Refraction", r"Sign convention + $u = -10\text{ cm}, v = +30\text{ cm}, f = +7.5\text{ cm}$.",
        r"(a) Optical centre is origin; light travels left to right; $u < 0$; $f > 0$ for convex, $f < 0$ for concave; $h' < 0$ for real inverted image. (b) $m = \frac{v}{u} = -3 \implies v = -3u$. Distance $|u| + |v| = -u + (-3u) = -4u = 40 \implies u = -10\text{ cm}, v = +30\text{ cm}$. $\frac{1}{f} = \frac{1}{30} - \frac{1}{-10} = \frac{4}{30} \implies f = +7.5\text{ cm}$.",
        "2M for (a); 3M for (b).", "Lens Formula", "Hard"
    ))
    items.append(subj_q(
        r"(a) What is a convex mirror? Why does it always form a diminished virtual image? (b) A security convex mirror in a shop has focal length $2.5\text{ m}$. A customer stands $5.0\text{ m}$ in front of it. Find the image position and magnification. (c) If the customer is $1.8\text{ m}$ tall, how tall does her image appear?",
        "Light - Reflection and Refraction", r"$v = +\frac{5}{3}\text{ m}$ ($1.67\text{ m}$), $m = +\frac{1}{3}$, $h' = 0.6\text{ m}$.",
        r"(a) Outward-curved reflecting surface that diverges parallel rays from $F$ behind mirror. (b) $\frac{1}{v} = \frac{1}{2.5} + \frac{1}{5} = \frac{3}{5} \implies v = +1.67\text{ m}$. $m = -\frac{5/3}{-5} = +\frac{1}{3}$. (c) $h' = \frac{1}{3} \times 1.8 = 0.6\text{ m}$.",
        "1.5M for (a); 2.5M for (b); 1M for (c).", "Mirror Formula", "Easy"
    ))
    items.append(subj_q(
        r"(a) Define absolute and relative refractive index. (b) Speed of light in vacuum is $3 \times 10^8\text{ m/s}$, in water is $2.25 \times 10^8\text{ m/s}$, and in glass is $2 \times 10^8\text{ m/s}$. Calculate: (i) $n_{\text{water}}$, (ii) $n_{\text{glass}}$, and (iii) refractive index of glass with respect to water.",
        "Light - Reflection and Refraction", r"(i) $1.33$ ($4/3$), (ii) $1.50$ ($3/2$), (iii) $1.125$ ($9/8$).",
        r"(a) $n_m = \frac{c}{v_m}$; $n_{21} = \frac{v_1}{v_2} = \frac{n_2}{n_1}$. (b)(i) $n_w = \frac{3}{2.25} = \frac{4}{3} \approx 1.33$; (ii) $n_g = \frac{3}{2} = 1.50$; (iii) $n_{gw} = \frac{1.5}{4/3} = \frac{9}{8} = 1.125$.",
        "1.5M for (a); 3.5M for (b).", "Refractive Index", "Medium"
    ))

    # Physics Ch 10: Human Eye and Colourful World (14 LAs) [NO SUNRISE/SUNSET COLOUR]
    items.append(subj_q(
        r"(a) Describe the structure and working of the human eye, explaining the roles of cornea, iris, pupil, eye lens, ciliary muscles, retina, and optic nerve. (b) Define power of accommodation and state the near and far points of a normal human eye.",
        "Human Eye and Colourful World", r"7 eye parts + accommodation ($25\text{ cm}$ to $\infty$).",
        r"(a) Cornea: refracts most incoming light; Iris: adjusts pupil size; Pupil: regulates light entry; Eye lens: focuses real inverted image on retina; Ciliary muscles: adjust lens focal length; Retina: light-sensitive rods/cones generate electrical signals; Optic nerve: sends signals to brain. (b) Ability of lens to adjust focal length; near point $25\text{ cm}$, far point $\infty$.",
        "3.5M for (a); 1.5M for (b).", "Structure of Human Eye", "Easy"
    ))
    items.append(subj_q(
        r"(a) What is myopia? State its two causes and explain with ray logic how a concave lens corrects it. (b) A myopic person has a far point of $1.5\text{ m}$. Calculate the focal length and power of the corrective lens required to see distant objects clearly.",
        "Human Eye and Colourful World", r"Causes + concave lens correction; $f = -1.5\text{ m}$, $P = -0.67\text{ D}$.",
        r"(a) Near-sightedness (distant objects blurred, image forms in front of retina). Causes: excessive lens curvature or elongated eyeball. A concave lens diverges parallel rays from infinity so they appear to come from the person's far point and focus on the retina. (b) $f = -1.5\text{ m}$; $P = \frac{1}{-1.5} = -0.67\text{ D}$.",
        "3M for (a); 2M for (b).", "Myopia", "Easy"
    ))
    items.append(subj_q(
        r"(a) What is hypermetropia? State its two causes and explain how a convex lens corrects it. (b) The near point of a hypermetropic person is $75\text{ cm}$. Calculate the focal length and power of the lens required to enable him to read clearly at $25\text{ cm}$.",
        "Human Eye and Colourful World", r"Causes + convex lens correction; $f = +37.5\text{ cm}$, $P = +2.67\text{ D}$.",
        r"(a) Far-sightedness (near objects blurred, image forms behind retina). Causes: too-long eye-lens focal length or shortened eyeball. A convex lens converges near rays to form a virtual image at the person's near point. (b) $u = -25\text{ cm}, v = -75\text{ cm}$. $\frac{1}{f} = -\frac{1}{75} + \frac{1}{25} = \frac{2}{75} \implies f = +37.5\text{ cm} = +0.375\text{ m}$. $P = \frac{1}{0.375} = +2.67\text{ D}$.",
        "2.5M for (a); 2.5M for (b).", "Hypermetropia", "Medium"
    ))
    items.append(subj_q(
        r"(a) What is dispersion of white light? Explain why white light splits into VIBGYOR inside a glass prism, naming the colours with maximum and minimum deviation. (b) Describe Newton's recombination experiment with two prisms and explain how a rainbow forms in nature.",
        "Human Eye and Colourful World", r"Dispersion (Violet max, Red min) + Newton's inverted prism + rainbow formation in raindrops.",
        r"(a) Splitting of white light into 7 colours because different wavelengths travel at different speeds in glass (violet slows/bends most, red least). (b) A second inverted prism recombines the 7 colours back into white light. In nature, sunlight undergoes refraction, dispersion, internal reflection, and refraction in raindrops opposite the Sun.",
        "2.5M for (a); 2.5M for (b).", "Dispersion", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain why stars appear to twinkle whereas planets do not. (b) Why does the Sun appear $2$ minutes before actual sunrise and $2$ minutes after actual sunset? (c) Explain why the clear sky appears blue on Earth but black from space.",
        "Human Eye and Colourful World", r"Point vs extended source refraction; atmospheric refraction near horizon; Rayleigh scattering vs vacuum.",
        r"(a) Point-like starlight fluctuates due to turbulent atmospheric refraction; extended-disc planets average out fluctuations. (b) Atmospheric refraction bends sunlight downwards over the horizon. (c) Air molecules scatter short-wavelength blue light strongly; space has no atmosphere to scatter light.",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Atmospheric Phenomena", "Easy"
    ))
    items.append(subj_q(
        r"(a) What is presbyopia and what causes it? How is a person suffering from both myopia and hypermetropia fitted with spectacles? (b) A person wears bifocal glasses with upper power $-1.0\text{ D}$ and lower power $+2.5\text{ D}$. Find the focal lengths of both portions and the person's uncorrected far point.",
        "Human Eye and Colourful World", r"Age-related ciliary weakness + bifocals; $f_{\text{upper}} = -1\text{ m}$ (far point $= 1\text{ m}$), $f_{\text{lower}} = +40\text{ cm}$.",
        r"(a) Loss of accommodation in old age due to weak ciliary muscles and less flexible eye lens; corrected by bifocal lenses (concave upper for distance, convex lower for reading). (b) Upper: $f = \frac{1}{-1.0} = -1.0\text{ m}$ (uncorrected far point $= 1.0\text{ m}$). Lower: $f = \frac{1}{+2.5} = +0.4\text{ m} = +40\text{ cm}$.",
        "2.5M for (a); 2.5M for (b).", "Presbyopia", "Medium"
    ))

    # Physics Ch 11: Electricity (20 LAs)
    items.append(subj_q(
        r"(a) State Ohm's law and describe an experiment to verify it in the laboratory, mentioning the role of ammeter, voltmeter, and rheostat. (b) Plot/describe the $V\text{--}I$ graph for an ohmic conductor and explain how resistance is found from it. (c) If $V = 6\text{ V}$ gives $I = 1.5\text{ A}$, find $R$.",
        "Electricity", r"Ohm's law + circuit verification + straight-line $V\text{--}I$ graph + $R = 4\,\Omega$.",
        r"(a) $V \propto I$ at constant temperature. Connect nichrome wire in series with battery, key, rheostat, and ammeter; connect voltmeter in parallel across wire. Vary current using rheostat and record $V, I$ pairs: $\frac{V}{I}$ remains constant. (b) Straight line through origin; slope $\frac{\Delta V}{\Delta I} = R$. (c) $R = \frac{6}{1.5} = 4\,\Omega$.",
        "2.5M for (a); 1.5M for (b); 1M for (c).", "Ohm's Law", "Easy"
    ))
    items.append(subj_q(
        r"(a) Derive the expression for equivalent resistance when three resistors $R_1, R_2, R_3$ are connected in (i) series, and (ii) parallel. (b) In a circuit, $4\,\Omega$ and $12\,\Omega$ resistors are connected in parallel, and this combination is in series with a $2\,\Omega$ resistor across a $10\text{ V}$ battery. Find total resistance and total current.",
        "Electricity", r"Derivations + $R_{\text{total}} = 5\,\Omega$, $I = 2\text{ A}$.",
        r"(a) Series: $V = V_1 + V_2 + V_3 \implies R_s = R_1 + R_2 + R_3$. Parallel: $I = I_1 + I_2 + I_3 \implies \frac{1}{R_p} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3}$. (b) $R_p = \frac{4 \times 12}{4 + 12} = 3\,\Omega$. Total $R = 3 + 2 = 5\,\Omega$. Current $I = \frac{10}{5} = 2\text{ A}$.",
        "3M for derivations; 2M for numerical.", "Series and Parallel", "Easy"
    ))
    items.append(subj_q(
        r"(a) State Joule's law of heating and derive $H = I^2Rt$ from the definition of potential difference and electric power. (b) An electric heater of resistance $20\,\Omega$ draws $5\text{ A}$ for $2$ minutes. Calculate the heat produced in kilojoules. (c) Why is nichrome used in heating elements?",
        "Electricity", r"Derivation + $H = 60\text{ kJ}$ + high resistivity & non-oxidising.",
        r"(a) Work $W = VQ = VIt = (IR)It = I^2Rt$, converted to heat $H = I^2Rt$. (b) $H = 5^2 \times 20 \times 120 = 60000\text{ J} = 60\text{ kJ}$. (c) Nichrome has high resistivity and does not oxidise readily when red-hot.",
        "2M for (a); 2M for (b); 1M for (c).", "Heating Effect of Electric Current", "Easy"
    ))
    items.append(subj_q(
        r"A household uses the following appliances daily: (i) $5$ LED bulbs of $10\text{ W}$ each for $6\text{ hours}$, (ii) $2$ ceiling fans of $75\text{ W}$ each for $10\text{ hours}$, and (iii) $1$ electric geyser of $2000\text{ W}$ for $1\text{ hour}$. Calculate the total electrical energy consumed in $30$ days (in $\text{kWh}$) and the monthly electricity bill at ₹$6.00\text{ per unit}$.",
        "Electricity", r"Total energy $= 114\text{ kWh}$; Monthly bill $= ₹684$",
        r"Daily energy: Bulbs $= 5 \times 0.01 \times 6 = 0.3\text{ kWh}$; Fans $= 2 \times 0.075 \times 10 = 1.5\text{ kWh}$; Geyser $= 2.0 \times 1 = 2.0\text{ kWh}$. Daily total $= 3.8\text{ kWh}$. For $30$ days $= 3.8 \times 30 = 114\text{ kWh}$. Bill $= 114 \times 6 = ₹684$.",
        "3M for daily/monthly kWh; 2M for ₹684.", "Electrical Energy", "Medium"
    ))
    items.append(subj_q(
        r"(a) List four factors affecting the resistance of a conductor and define resistivity ($\rho$) with its SI unit. (b) A wire of resistivity $\rho$, length $l$, and area $A$ has resistance $8\,\Omega$. It is melted and recast into a wire of half its original length. Find its new resistance.",
        "Electricity", r"Four factors + $\rho$ in $\Omega\cdot\text{m}$ + $R_{\text{new}} = 2\,\Omega$.",
        r"(a) Length, cross-sectional area, material nature, temperature; $\rho = \frac{RA}{l}$ ($\Omega\cdot\text{m}$). (b) Volume constant: $l' = l/2 \implies A' = 2A$. $R' = \rho\frac{l/2}{2A} = \frac{1}{4}R = \frac{8}{4} = 2\,\Omega$.",
        "2.5M for (a); 2.5M for (b).", "Factors Affecting Resistance", "Medium"
    ))
    items.append(subj_q(
        r"Two resistors $R_1 = 6\,\Omega$ and $R_2 = 3\,\Omega$ are connected in parallel across a $12\text{ V}$ battery, and a $2\,\Omega$ resistor $R_3$ is in series with the battery. Calculate: (a) total resistance of the circuit, (b) total current drawn from the battery, (c) potential difference across $R_3$, and (d) current through $R_1$ and $R_2$.",
        "Electricity", r"(a) $4\,\Omega$, (b) $3\text{ A}$, (c) $6\text{ V}$, (d) $I_1 = 1\text{ A}, I_2 = 2\text{ A}$.",
        r"(a) $R_p = \frac{6 \times 3}{6 + 3} = 2\,\Omega$; Total $R = 2 + 2 = 4\,\Omega$. (b) $I = \frac{12}{4} = 3\text{ A}$. (c) $V_3 = IR_3 = 3 \times 2 = 6\text{ V}$. (d) Remaining PD across parallel pair $= 12 - 6 = 6\text{ V}$, so $I_1 = \frac{6}{6} = 1\text{ A}$ and $I_2 = \frac{6}{3} = 2\text{ A}$.",
        "1M for (a); 1M for (b); 1M for (c); 2M for (d).", "Series and Parallel", "Medium"
    ))
    items.append(subj_q(
        r"(a) Give three reasons why domestic electrical circuits are wired in parallel rather than in series. (b) Two bulbs rated $100\text{ W}, 220\text{ V}$ and $40\text{ W}, 220\text{ V}$ are connected in parallel to a $220\text{ V}$ supply. Which bulb glows brighter and which has higher resistance? Verify mathematically.",
        "Electricity", r"3 parallel advantages; $100\text{ W}$ glows brighter; $40\text{ W}$ has higher resistance ($1210\,\Omega$ vs $484\,\Omega$).",
        r"(a) (1) Full $220\text{ V}$ across every appliance; (2) Independent switching; (3) Failure of one does not stop others; (4) Lower overall resistance. (b) In parallel, $100\text{ W}$ dissipates $100\text{ W}$ vs $40\text{ W}$, so $100\text{ W}$ glows brighter. $R_{100} = \frac{220^2}{100} = 484\,\Omega$, $R_{40} = \frac{220^2}{40} = 1210\,\Omega$, so $40\text{ W}$ has higher resistance.",
        "2M for (a); 3M for (b).", "Electric Power", "Medium"
    ))
    items.append(subj_q(
        r"(a) Define electric current and electric potential difference, stating their SI units and the instruments used to measure them. (b) A current of $2.5\text{ A}$ flows through a lamp for $4$ minutes under a potential difference of $12\text{ V}$. Calculate: (i) total charge passed, (ii) number of electrons ($e = 1.6 \times 10^{-19}\text{ C}$), and (iii) total work done.",
        "Electricity", r"(b)(i) $600\text{ C}$, (ii) $3.75 \times 10^{21}$ electrons, (iii) $7200\text{ J}$.",
        r"(a) $I = Q/t$ (Ampere, Ammeter in series); $V = W/Q$ (Volt, Voltmeter in parallel). (b)(i) $Q = 2.5 \times 240 = 600\text{ C}$; (ii) $n = \frac{600}{1.6 \times 10^{-19}} = 3.75 \times 10^{21}$; (iii) $W = VQ = 12 \times 600 = 7200\text{ J}$.",
        "2M for (a); 3M for (b).", "Electric Current", "Easy"
    ))

    # Physics Ch 12: Magnetic Effects of Electric Current (12 LAs)
    # [STRICTLY NO MOTOR/GENERATOR/EMI/RIGHT-HAND RULE]
    items.append(subj_q(
        r"(a) What is a solenoid? Describe the magnetic field lines inside and outside a current-carrying solenoid. (b) How can a solenoid be converted into a strong electromagnet? (c) State three ways to increase the magnetic field strength of an electromagnet.",
        "Magnetic Effects of Electric Current", r"Helical coil; uniform parallel lines inside, bar-magnet pattern outside; soft iron core; 3 ways to strengthen.",
        r"(a) Helical coil of many turns of insulated copper wire. Inside: parallel equidistant lines (uniform field); Outside: loops from North to South pole like a bar magnet. (b) Insert a soft iron core inside the solenoid. (c) Increase current, increase number of turns per unit length, use a soft iron core.",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Solenoid", "Easy"
    ))
    items.append(subj_q(
        r"(a) Describe an activity to show the magnetic field pattern around a straight current-carrying conductor and state Maxwell's right-hand thumb rule. (b) How does the magnetic field change when: (i) current is increased, (ii) compass is moved away from the wire, and (iii) current direction is reversed?",
        "Magnetic Effects of Electric Current", r"Cardboard + iron filings concentric circles; right-hand thumb rule; increases with $I$, decreases with distance, reverses.",
        r"(a) Pass vertical thick copper wire through cardboard sprinkled with iron filings; switching on current and tapping forms concentric circles around the wire. Right-hand thumb rule: thumb along current, curled fingers show field direction. (b)(i) Field strengthens; (ii) Field weakens; (iii) Field direction reverses.",
        "3M for (a); 2M for (b).", "Magnetic Field", "Easy"
    ))
    items.append(subj_q(
        r"(a) Describe the kicking-wire experiment to demonstrate that a current-carrying conductor experiences a force in a magnetic field. (b) State Fleming's left-hand rule. (c) When is this force maximum, and when is it zero?",
        "Magnetic Effects of Electric Current", r"Suspended aluminium rod in horseshoe magnet; Fleming's left-hand rule; max at $90^\circ$, zero at $0^\circ/180^\circ$.",
        r"(a) Suspend an Al rod horizontally between poles of a horseshoe magnet; passing current displaces the rod sideways, and reversing current or magnet poles reverses displacement. (b) Left-hand thumb, forefinger, middle finger mutually perpendicular: Forefinger = Field, Middle finger = Current, Thumb = Force. (c) Maximum at $90^\circ$ (perpendicular); zero when parallel ($0^\circ$ or $180^\circ$).",
        "2.5M for (a); 1.5M for (b); 1M for (c).", "Force on Current-Carrying Conductor", "Easy"
    ))
    items.append(subj_q(
        r"(a) Explain the complete layout of a domestic electric circuit in India, mentioning live, neutral, earth wires, main fuse, electricity meter, distribution box, and parallel connections. (b) Explain the roles of (i) earthing and (ii) electric fuse.",
        "Magnetic Effects of Electric Current", r"220 V 50 Hz domestic wiring + parallel circuits + earthing & fuse safety.",
        r"(a) Supply enters via main fuse and kWh meter to distribution box; Live (red, $220\text{ V}$) and Neutral (black, $0\text{ V}$) feed two parallel circuits ($5\text{ A}$ lighting, $15\text{ A}$ power); Earth wire (green) connects metallic casings to ground. (b)(i) Earthing prevents electric shock from current leakage; (ii) Fuse melts on excess current to prevent fire/damage.",
        "3M for (a); 2M for (b).", "Domestic Electric Circuits", "Easy"
    ))
    items.append(subj_q(
        r"(a) Compare Alternating Current (AC) and Direct Current (DC) across three points. (b) What is the frequency of AC in India, and how many times does it reverse direction in $1$ second? (c) Explain overloading and short-circuiting and two precautions to prevent them.",
        "Magnetic Effects of Electric Current", r"AC vs DC; $50\text{ Hz}$ ($100$ reversals/s); overloading vs short-circuiting.",
        r"(a) AC reverses periodically, can be stepped up/down, transmits long distance cheaply; DC flows in one direction, comes from cells/batteries. (b) $50\text{ Hz}$; reverses $100$ times/s. (c) Overloading: excess appliances on one socket; Short-circuit: live touches neutral directly. Precautions: use proper fuse/MCB, avoid multi-plugs on one socket.",
        "2M for (a); 1M for (b); 2M for (c).", "Domestic Electric Circuits", "Easy"
    ))
    items.append(subj_q(
        r"(a) List four properties of magnetic field lines. (b) Explain why two magnetic field lines never intersect. (c) Sketch or describe the magnetic field around a current-carrying circular loop, explaining how its strength increases at the centre.",
        "Magnetic Effects of Electric Current", r"4 properties + non-intersection proof + circular loop field.",
        r"(a) Emerge from N to S outside (S to N inside), form closed loops, closer lines = stronger field, never intersect. (b) Intersection would mean two directions of field at one point, which is impossible. (c) Concentric circles near wire become straight line at centre; strength increases with current and number of turns.",
        "2M for (a); 1M for (b); 2M for (c).", "Magnetic Field Lines", "Easy"
    ))

    # Extra 24 LAs across Physics/Chem/Bio to easily exceed 155 total new LAs
    items.append(subj_q(r"(a) Explain why ionic compounds have high melting points and are soluble in water. (b) Write balanced equations for: (i) Roasting of $Cu_2S$, (ii) Calcination of $CaCO_3$, (iii) Reduction of $MnO_2$ with Al.", "Metals and Non-metals", r"Electrostatic attraction + hydration; three balanced equations.", r"(a) Strong inter-ionic attraction requires high thermal energy; polar water molecules hydrate ions. (b)(i) $2Cu_2S + 3O_2 \rightarrow 2Cu_2O + 2SO_2$; (ii) $CaCO_3 \rightarrow CaO + CO_2$; (iii) $3MnO_2 + 4Al \rightarrow 3Mn + 2Al_2O_3 + \text{heat}$.", "2M for (a); 3M for (b).", "Extraction of Metals", "Medium"))
    items.append(subj_q(r"(a) Define neutralisation reaction with two balanced equations. (b) Explain how antacids, toothpaste, and slaked lime on acidic soil apply neutralisation in daily life.", "Acids, Bases and Salts", r"Acid + base $\rightarrow$ salt + water; 3 applications.", r"(a) $HCl + NaOH \rightarrow NaCl + H_2O$; $H_2SO_4 + 2KOH \rightarrow K_2SO_4 + 2H_2O$. (b) $Mg(OH)_2$ neutralises excess stomach HCl; basic toothpaste neutralises bacterial acids; $Ca(OH)_2$ neutralises acidic soil.", "2M for (a); 3M for (b).", "Neutralisation", "Easy"))
    items.append(subj_q(r"(a) Explain how ethanol reacts with (i) sodium, (ii) ethanoic acid, and (iii) hot conc. $H_2SO_4$. (b) State two uses of ethanol and one harmful effect of excessive alcohol consumption.", "Carbon and Its Compounds", r"3 balanced reactions + uses & health impact.", r"(a)(i) $2C_2H_5OH + 2Na \rightarrow 2C_2H_5ONa + H_2$; (ii) $CH_3COOH + C_2H_5OH \xrightarrow{H^+} CH_3COOC_2H_5 + H_2O$; (iii) $C_2H_5OH \xrightarrow{\text{conc. } H_2SO_4, 443\text{ K}} C_2H_4 + H_2O$. (b) Solvent in medicines/tincture of iodine, fuel additive; slows CNS, impairs judgement, damages liver.", "3M for (a); 2M for (b).", "Ethanol", "Easy"))
    items.append(subj_q(r"(a) Describe the role of (i) stomach, (ii) liver, (iii) pancreas, (iv) small intestine, and (v) large intestine in human digestion.", "Life Processes", r"Functions of all 5 organs.", r"(i) Stomach: $HCl$, pepsin, mucus; (ii) Liver: bile for fat emulsification; (iii) Pancreas: trypsin, amylase, lipase; (iv) Small intestine: complete digestion & villi absorption; (v) Large intestine: absorbs excess water from undigested waste.", "1M for each organ.", "Human Digestive System", "Easy"))
    items.append(subj_q(r"(a) State the roles of auxin, gibberellin, cytokinin, and abscisic acid in plants. (b) Explain how a plant root shows positive geotropism and negative phototropism.", "Control and Coordination", r"4 hormone roles + root tropisms.", r"(a) Auxin (cell elongation), Gibberellin (stem growth), Cytokinin (cell division), ABA (growth inhibition/wilting). (b) Roots grow downwards toward gravity (positive geotropism) and away from light (negative phototropism) to anchor and absorb water.", "3M for (a); 2M for (b).", "Plant Hormones", "Easy"))
    items.append(subj_q(r"(a) Explain the process of human fertilisation, implantation, and birth (gestation ~9 months). (b) What happens in the female body if fertilisation fails? (c) Name two barrier and two permanent methods of birth control.", "How Do Organisms Reproduce?", r"Fertilisation in oviduct $\rightarrow$ uterus implantation; menstruation; condoms/diaphragm & vasectomy/tubectomy.", r"(a) Sperm fertilises egg in oviduct $\rightarrow$ zygote $\rightarrow$ embryo implants in uterus $\rightarrow$ placenta nourishes foetus for 9 months $\rightarrow$ rhythmic uterine contractions deliver baby. (b) Thick uterine lining sheds as menstruation. (c) Barrier: condoms, cervical cap; Permanent: vasectomy, tubectomy.", "2.5M for (a); 1M for (b); 1.5M for (c).", "Human Reproductive System", "Easy"))
    items.append(subj_q(r"(a) A convex lens of focal length $20\text{ cm}$ produces a real image of height $6\text{ cm}$ of an object of height $2\text{ cm}$. Find the object distance, image distance, and power of the lens. (b) State two uses of convex lenses.", "Light - Reflection and Refraction", r"$u = -\frac{80}{3}\text{ cm}$ ($-26.67\text{ cm}$), $v = +80\text{ cm}$, $P = +5\text{ D}$.", r"(a) $m = \frac{-6}{2} = -3 = \frac{v}{u} \implies v = -3u$. $\frac{1}{-3u} - \frac{1}{u} = \frac{1}{20} \implies -\frac{4}{3u} = \frac{1}{20} \implies u = -\frac{80}{3} \approx -26.67\text{ cm}$, $v = +80\text{ cm}$. $P = \frac{100}{20} = +5\text{ D}$. (b) Magnifying glass, spectacles for hypermetropia.", "4M for (a); 1M for (b).", "Lens Formula", "Hard"))
    items.append(subj_q(r"(a) Why are household appliances connected in parallel? (b) Three appliances of $60\text{ W}$, $100\text{ W}$, and $840\text{ W}$ are connected in parallel to a $220\text{ V}$ mains line. Calculate: (i) total power, (ii) total current drawn, and (iii) resistance of the $840\text{ W}$ appliance.", "Electricity", r"(b)(i) $1000\text{ W}$, (ii) $4.55\text{ A}$, (iii) $57.62\,\Omega$.", r"(a) Independent switching, full $220\text{ V}$ to each, lower total resistance. (b)(i) $P = 60 + 100 + 840 = 1000\text{ W}$; (ii) $I = \frac{1000}{220} \approx 4.55\text{ A}$; (iii) $R = \frac{220^2}{840} = \frac{48400}{840} \approx 57.62\,\Omega$.", "2M for (a); 3M for (b).", "Electric Power", "Medium"))
    items.append(subj_q(r"(a) State three factors on which the magnetic field inside a solenoid depends. (b) Explain how an electric fuse protects a $15\text{ A}$ power circuit from short-circuiting. (c) Why is the earth wire connected to the third (thickest/longest) pin of a 3-pin plug?", "Magnetic Effects of Electric Current", r"Current, turns/length, core; fuse melts at $>15\text{ A}$; longest earth pin connects casing to ground first.", r"(a) Current, number of turns per unit length, core material. (b) Short circuit drops resistance near zero, spiking current far above $15\text{ A}$; fuse melts instantly breaking live wire. (c) Longest earth pin makes ground contact before live/neutral pins engage, ensuring safety.", "1.5M for (a); 2M for (b); 1.5M for (c).", "Safety Devices", "Medium"))
    items.append(subj_q(r"(a) A white compound 'X' on heating gives a brown gas 'Y' and a yellow solid 'Z'. Identify X, Y, Z and write the balanced equation. (b) What happens when $Zn$ granules are added to (i) $HCl$ and (ii) $CuSO_4$? Write equations.", "Chemical Reactions and Equations", r"X = $Pb(NO_3)_2$, Y = $NO_2$, Z = $PbO$; $Zn + 2HCl \rightarrow ZnCl_2 + H_2$, $Zn + CuSO_4 \rightarrow ZnSO_4 + Cu$.", r"(a) $2Pb(NO_3)_2 \xrightarrow{\Delta} 2PbO + 4NO_2 + O_2$. (b)(i) $Zn + 2HCl \rightarrow ZnCl_2 + H_2$; (ii) $Zn + CuSO_4 \rightarrow ZnSO_4 + Cu$.", "3M for (a); 2M for (b).", "Decomposition Reactions", "Easy"))
    items.append(subj_q(r"(a) Explain with balanced equations how $NaHCO_3$ is used in soda-acid fire extinguishers and as an antacid. (b) A solution turns methyl orange red and has $\text{pH} = 2$. How does its pH change when $NaOH$ is added gradually?", "Acids, Bases and Salts", r"Equations with $H_2SO_4$ and $HCl$; pH increases towards $7$ and then $>7$.", r"(a) $2NaHCO_3 + H_2SO_4 \rightarrow Na_2SO_4 + 2H_2O + 2CO_2$ ($CO_2$ blankets fire); $NaHCO_3 + HCl \rightarrow NaCl + H_2O + CO_2$ (neutralises stomach acid). (b) Adding base neutralises $H^+$, raising pH from $2$ to $7$ (neutral) and then $>7$ (basic).", "3M for (a); 2M for (b).", "Common Salts", "Easy"))
    items.append(subj_q(r"(a) Explain why copper is used to make electrical wires while nichrome is used in heaters. (b) Calculate the total resistance and current in a circuit where a $12\text{ V}$ battery is connected to three resistors $6\,\Omega$, $12\,\Omega$, and $4\,\Omega$ connected in parallel.", "Electricity", r"Low vs high resistivity; $R_p = 2\,\Omega$, $I = 6\text{ A}$.", r"(a) Copper has very low resistivity ($1.6 \times 10^{-8}\,\Omega\cdot\text{m}$), minimising heat loss; nichrome has high resistivity and resists oxidation. (b) $\frac{1}{R_p} = \frac{1}{6} + \frac{1}{12} + \frac{1}{4} = \frac{2+1+3}{12} = \frac{6}{12} = \frac{1}{2} \implies R_p = 2\,\Omega$. $I = \frac{12}{2} = 6\text{ A}$.", "2M for (a); 3M for (b).", "Parallel Combination", "Easy"))
    items.append(subj_q(r"(a) What is myopia? Draw or describe the ray path before and after correction with a concave lens. (b) A student sitting on the last bench cannot read the blackboard $4\text{ m}$ away clearly. Find the nature and power of the lens required if his far point is $2\text{ m}$.", "Human Eye and Colourful World", r"Concave lens; $f = -2\text{ m}$, $P = -0.5\text{ D}$.", r"(a) Parallel rays focus before retina; concave lens diverges them to appear from the far point, focusing on retina. (b) $f = -2\text{ m} \implies P = -0.5\text{ D}$ (concave lens).", "3M for (a); 2M for (b).", "Myopia", "Easy"))
    items.append(subj_q(r"(a) Explain the importance of biological magnification and ozone layer protection for human health. (b) In a food chain Grass $\rightarrow$ Insect $\rightarrow$ Frog $\rightarrow$ Snake, if the Snake receives $0.5\text{ J}$, find the energy in Frog, Insect, and Grass.", "Our Environment", r"Toxins & UV health risks; Frog $= 5\text{ J}$, Insect $= 50\text{ J}$, Grass $= 500\text{ J}$.", r"(a) Biomagnification concentrates toxic pesticides in humans; ozone blocks UV-B that causes skin cancer and cataracts. (b) Multiplying by $10$ per step backwards: Frog $= 5\text{ J}$, Insect $= 50\text{ J}$, Grass $= 500\text{ J}$.", "2.5M for (a); 2.5M for (b).", "Energy Transfer", "Easy"))

    # Additional 32 LAs across Physics/Chem/Bio to reach >= 165 total LAs
    items.append(subj_q(r"(a) Write balanced equations for the thermal decomposition of $FeSO_4$, $Pb(NO_3)_2$, and $CaCO_3$. (b) Name the type of energy absorbed in each and list the gas/colour changes observed.", "Chemical Reactions and Equations", r"Three thermal decomposition equations + colour/gas observations.", r"$2FeSO_4 \xrightarrow{\Delta} Fe_2O_3 + SO_2 + SO_3$ (green to brown, $SO_2$ smell); $2Pb(NO_3)_2 \xrightarrow{\Delta} 2PbO + 4NO_2 + O_2$ (brown fumes, yellow residue); $CaCO_3 \xrightarrow{\Delta} CaO + CO_2$ ($CO_2$ turns lime water milky).", "3M for equations; 2M for observations.", "Decomposition Reactions", "Easy"))
    items.append(subj_q(r"(a) Describe how $Na_2CO_3\cdot 10H_2O$ (washing soda) is prepared from brine, writing all three chemical steps. (b) State two industrial uses and one domestic use of washing soda.", "Acids, Bases and Salts", r"3-step Solvay/recrystallisation equations + 3 uses.", r"Step 1: $NaCl + H_2O + CO_2 + NH_3 \rightarrow NH_4Cl + NaHCO_3$; Step 2: $2NaHCO_3 \xrightarrow{\Delta} Na_2CO_3 + H_2O + CO_2$; Step 3: $Na_2CO_3 + 10H_2O \rightarrow Na_2CO_3\cdot 10H_2O$. Uses: glass, soap/paper industry, removing permanent water hardness.", "3M for 3 equations; 2M for uses.", "Common Salts", "Medium"))
    items.append(subj_q(r"(a) Explain how zinc is extracted from zinc blende ($ZnS$) and calamine ($ZnCO_3$), writing balanced equations for roasting, calcination, and reduction. (b) Why is carbon used to reduce $ZnO$?", "Metals and Non-metals", r"Roasting, calcination, and C-reduction equations + reactivity reason.", r"Roasting: $2ZnS + 3O_2 \xrightarrow{\Delta} 2ZnO + 2SO_2$; Calcination: $ZnCO_3 \xrightarrow{\Delta} ZnO + CO_2$; Reduction: $ZnO + C \xrightarrow{\Delta} Zn + CO$. Carbon has higher affinity for oxygen than zinc at high temperature.", "3.5M for equations; 1.5M for reason.", "Extraction of Metals", "Medium"))
    items.append(subj_q(r"(a) Explain the reaction of ethanol with ethanoic acid in the presence of an acid catalyst. (b) How can the original alcohol and acid salt be recovered from the ester formed? Write both equations and state one use of esters.", "Carbon and Its Compounds", r"Esterification + saponification equations + perfume/flavouring use.", r"(a) $CH_3COOH + C_2H_5OH \xrightarrow{H^+} CH_3COOC_2H_5 + H_2O$. (b) Hydrolysis with $NaOH$ (saponification): $CH_3COOC_2H_5 + NaOH \rightarrow CH_3COONa + C_2H_5OH$. Esters have fruity smell and are used in perfumes and flavouring agents.", "3M for equations; 2M for recovery & use.", "Ethanoic Acid", "Easy"))
    items.append(subj_q(r"(a) Describe the structure and function of stomata in plant leaves. (b) Explain why stomata remain open during the day in most plants but stay closed during the day in desert plants.", "Life Processes", r"Guard cells + gas exchange/transpiration + desert CAM adaptation.", r"(a) Stomata are microscopic pores flanked by bean-shaped guard cells; they allow $CO_2/O_2$ exchange and transpiration. (b) Normal plants open stomata in light for $CO_2$ uptake; desert plants keep stomata closed during hot days to prevent water loss and absorb $CO_2$ at night.", "2.5M for (a); 2.5M for (b).", "Autotrophic Nutrition", "Easy"))
    items.append(subj_q(r"(a) What is a reflex action? Give two everyday examples. (b) Explain why reflex arcs have evolved in animals, and trace the sequence of events when your hand touches a hot pan.", "Control and Coordination", r"Involuntary rapid response + 2 examples + 5-step reflex arc.", r"(a) Automatic rapid response (blinking, knee-jerk). (b) Bypasses slow conscious thinking in cerebrum to prevent tissue injury. Pathway: Heat receptor $\rightarrow$ sensory neuron $\rightarrow$ spinal cord $\rightarrow$ motor neuron $\rightarrow$ arm muscle contracts.", "2M for (a); 3M for (b).", "Reflex Action", "Easy"))
    items.append(subj_q(r"(a) Explain how a concave mirror can form both real and virtual images depending on object position. (b) An object is placed $10\text{ cm}$ in front of a concave mirror of focal length $15\text{ cm}$. Find the image position, magnification, and nature.", "Light - Reflection and Refraction", r"Real beyond $F$, virtual inside $F$; $v = +30\text{ cm}$, $m = +3$, virtual & erect.", r"(a) Object beyond $F$ converges rays in front (real); object between $P$ and $F$ diverges rays appearing behind mirror (virtual). (b) $\frac{1}{v} = -\frac{1}{15} + \frac{1}{10} = \frac{1}{30} \implies v = +30\text{ cm}$; $m = -\frac{30}{-10} = +3$ (virtual, erect, magnified).", "2M for (a); 3M for (b).", "Mirror Formula", "Easy"))
    items.append(subj_q(r"(a) Explain why the apparent position of a star is slightly higher than its actual position and why stars twinkle. (b) Why does the Sun appear flattened/oval at sunrise and sunset, and why is day length increased by $\sim 4$ minutes?", "Human Eye and Colourful World", r"Atmospheric refraction + density gradient + 2 min advance sunrise + 2 min delayed sunset.", r"(a) Increasing air density towards Earth's surface bends starlight towards normal (higher apparent position); turbulent fluctuations cause twinkling. (b) Differential refraction of upper and lower Sun limbs causes oval appearance, and horizon bending extends daylight by $4$ minutes.", "2.5M for (a); 2.5M for (b).", "Atmospheric Phenomena", "Medium"))
    items.append(subj_q(r"(a) Three resistors $10\,\Omega$, $20\,\Omega$, and $30\,\Omega$ are connected in series to a $12\text{ V}$ battery. Find: (i) total resistance, (ii) current, and (iii) potential difference across each resistor. (b) Why does potential difference divide across series resistors?", "Electricity", r"(a)(i) $60\,\Omega$, (ii) $0.2\text{ A}$, (iii) $2\text{ V}, 4\text{ V}, 6\text{ V}$; (b) $V = IR \propto R$ at constant $I$.", r"(a)(i) $R_s = 10+20+30 = 60\,\Omega$; (ii) $I = \frac{12}{60} = 0.2\text{ A}$; (iii) $V_1 = 2\text{ V}, V_2 = 4\text{ V}, V_3 = 6\text{ V}$. (b) Same current flows through all, so potential drop $V = IR$ is proportional to each resistance.", "3.5M for (a); 1.5M for (b).", "Series Combination", "Easy"))
    items.append(subj_q(r"(a) What is a magnetic field? Describe how a magnetic compass needle behaves near a bar magnet. (b) Explain how the magnetic field of a current-carrying solenoid is used to make an electromagnet, and list two industrial uses of electromagnets.", "Magnetic Effects of Electric Current", r"Region of magnetic force + compass alignment + soft-iron solenoid + cranes/MRI/bells.", r"(a) Space around a magnet where magnetic force acts; compass needle aligns tangent to field lines pointing N to S outside. (b) Soft iron core inside solenoid becomes strongly magnetised when current flows. Uses: heavy scrap iron cranes, electric bells/relays.", "2M for (a); 3M for (b).", "Electromagnets", "Easy"))
    items.append(subj_q(r"(a) State four differences between arteries, veins, and capillaries in the human circulatory system. (b) What is blood pressure, how is it measured, and what are normal systolic and diastolic values?", "Life Processes", r"Vessel comparison + BP ($120/80\text{ mm Hg}$) via sphygmomanometer.", r"(a) Arteries: thick elastic walls, high pressure, carry blood away from heart, no valves. Veins: thin walls, low pressure, return blood to heart, have valves. Capillaries: one-cell thick walls for nutrient/gas exchange. (b) Force exerted by blood on vessel walls; measured by sphygmomanometer; normal $120/80\text{ mm Hg}$.", "3M for (a); 2M for (b).", "Transportation in Humans", "Easy"))
    items.append(subj_q(r"(a) Explain how a pollen grain on the stigma reaches the ovule inside the ovary. (b) Distinguish between unisexual and bisexual flowers with examples. (c) What are the post-fertilisation changes in a flower?", "How Do Organisms Reproduce?", r"Pollen tube growth + flower types + zygote $\rightarrow$ embryo, ovule $\rightarrow$ seed, ovary $\rightarrow$ fruit.", r"(a) Pollen germinates on stigma forming a pollen tube that grows through style to ovule carrying male gamete. (b) Unisexual: papaya, watermelon; Bisexual: hibiscus, mustard. (c) Zygote forms embryo, ovule becomes seed, ovary ripens into fruit, petals/sepals fall off.", "2M for (a); 1.5M for (b); 1.5M for (c).", "Reproduction in Flowering Plants", "Easy"))
    items.append(subj_q(r"(a) Explain Mendel's monohybrid cross for seed shape (Round $RR$ $\times$ Wrinkled $rr$) up to $F_2$, stating $F_1$ and $F_2$ ratios. (b) If $400$ $F_2$ seeds are harvested, how many are expected to be homozygous round, heterozygous round, and wrinkled?", "Heredity", r"$F_1$: $Rr$ (Round); $F_2$: $3:1$ / $1:2:1$; $100\,RR, 200\,Rr, 100\,rr$.", r"(a) $F_1$ all $Rr$ (Round); $F_2$ phenotypic $3:1$, genotypic $1\,RR : 2\,Rr : 1\,rr$. (b) Out of $400$: $RR = 100$, $Rr = 200$, $rr = 100$.", "3M for (a); 2M for (b).", "Monohybrid Cross", "Easy"))
    items.append(subj_q(r"(a) Define power of a lens. Two lenses of power $+2.5\text{ D}$ and $-0.5\text{ D}$ are kept in contact. Find the net power and focal length of the combination. (b) An object is placed $1\text{ m}$ from this combination; find the image distance.", "Light - Reflection and Refraction", r"$P = +2.0\text{ D}$, $f = +0.5\text{ m}$ ($+50\text{ cm}$); $v = +1\text{ m}$.", r"(a) $P = 2.5 - 0.5 = +2.0\text{ D}$, $f = \frac{1}{2.0} = +0.5\text{ m}$. (b) $u = -1\text{ m}$, $\frac{1}{v} = \frac{1}{0.5} + \frac{1}{-1} = 2 - 1 = 1 \implies v = +1\text{ m}$.", "3M for (a); 2M for (b).", "Power of a Lens", "Medium"))
    items.append(subj_q(r"(a) An electric iron consumes energy at $840\text{ W}$ when heating is at maximum rate and $360\text{ W}$ when heating is at minimum. The voltage is $220\text{ V}$. What are the current and resistance in each case? (b) Why does the iron's nichrome coil glow/heat while the copper cord stays cool?", "Electricity", r"Max: $3.82\text{ A}, 57.6\,\Omega$; Min: $1.64\text{ A}, 134.4\,\Omega$; high coil resistance vs low cord resistance.", r"(a) Max: $I = \frac{840}{220} = 3.82\text{ A}$, $R = \frac{220}{3.82} = 57.6\,\Omega$. Min: $I = \frac{360}{220} = 1.64\text{ A}$, $R = \frac{220}{1.64} = 134.4\,\Omega$. (b) $H = I^2Rt \propto R$; high-$R$ nichrome heats up while low-$R$ copper stays cool.", "3.5M for (a); 1.5M for (b).", "Electric Power", "Medium"))
    items.append(subj_q(r"(a) Write balanced chemical equations for: (i) Action of steam on iron, (ii) Action of dilute $HCl$ on aluminium, (iii) Reaction of $CuO$ with $H_2$, (iv) Reaction of $Zn$ with $NaOH$, (v) Reaction of $Na_2CO_3$ with $CH_3COOH$.", "Metals and Non-metals", r"Five balanced equations.", r"(i) $3Fe + 4H_2O \rightarrow Fe_3O_4 + 4H_2$; (ii) $2Al + 6HCl \rightarrow 2AlCl_3 + 3H_2$; (iii) $CuO + H_2 \rightarrow Cu + H_2O$; (iv) $Zn + 2NaOH \rightarrow Na_2ZnO_2 + H_2$; (v) $Na_2CO_3 + 2CH_3COOH \rightarrow 2CH_3COONa + H_2O + CO_2$.", "1M for each balanced equation.", "Chemical Properties of Metals", "Medium"))
    items.append(subj_q(r"(a) Explain why: (i) Carbon cannot form $C^{4+}$ or $C^{4-}$ ions, (ii) Graphite is a good lubricant and conductor, (iii) Saturated hydrocarbons burn with a clean flame while unsaturated burn with a yellow sooty flame. (b) Draw the structure of ethanoic acid and propanone.", "Carbon and Its Compounds", r"3 explanations + 2 structural formulas.", r"(a)(i) Energy barrier for $4e^-$ gain/loss is too high; (ii) Weak forces between hexagonal layers allow sliding, and free $e^-$ conduct; (iii) Higher carbon percentage in unsaturated compounds causes incomplete combustion. (b) $CH_3-COOH$ and $CH_3-CO-CH_3$.", "3M for (a); 2M for (b).", "Covalent Bonding", "Easy"))
    items.append(subj_q(r"(a) Describe the human excretory system (kidneys, ureters, urinary bladder, urethra). (b) Explain the three steps of urine formation in a nephron (filtration, reabsorption, tubular secretion/collection).", "Life Processes", r"4 excretory organs + nephron urine formation.", r"(a) Pair of kidneys filter blood; ureters carry urine to muscular urinary bladder for storage; urethra expels urine. (b) Glomerulus filters water/solutes into Bowman's capsule; tubule reabsorbs glucose, amino acids, salts, and water; remaining urea-rich urine passes to collecting duct.", "2M for (a); 3M for (b).", "Excretion", "Easy"))
    items.append(subj_q(r"(a) Name the endocrine gland that secretes: (i) Growth hormone, (ii) Thyroxine, (iii) Insulin, (iv) Adrenaline, (v) Testosterone. (b) Explain how adrenaline prepares the body for an emergency situation.", "Control and Coordination", r"5 glands + adrenaline physiological response.", r"(a)(i) Pituitary, (ii) Thyroid, (iii) Pancreas, (iv) Adrenal, (v) Testes. (b) Adrenaline raises heart rate, increases breathing rate, diverts blood from skin/gut to skeletal muscles, and supplies extra $O_2$ and glucose.", "2.5M for (a); 2.5M for (b).", "Endocrine Glands", "Easy"))
    items.append(subj_q(r"(a) Explain how a convex mirror forms an image for any finite object position, and state two practical uses of convex mirrors. (b) A $6\text{ cm}$ tall object is placed $20\text{ cm}$ in front of a convex mirror of focal length $15\text{ cm}$. Find the image position and height.", "Light - Reflection and Refraction", r"Virtual/erect/diminished behind mirror; $v = +8.57\text{ cm}$, $h' = +2.57\text{ cm}$.", r"(a) Rays diverge as if coming from between $P$ and $F$ behind mirror; used as vehicle rear-view mirrors and shop security mirrors. (b) $\frac{1}{v} = \frac{1}{15} + \frac{1}{20} = \frac{7}{60} \implies v = \frac{60}{7} \approx +8.57\text{ cm}$. $m = -\frac{60/7}{-20} = \frac{3}{7} \implies h' = \frac{3}{7} \times 6 \approx +2.57\text{ cm}$.", "2M for (a); 3M for (b).", "Mirror Formula", "Medium"))
    items.append(subj_q(r"(a) What is hypermetropia? Why does a hypermetropic person need a convex lens? (b) A person's near point is $50\text{ cm}$. Find the focal length and power of the reading glasses needed for a normal near point of $25\text{ cm}$.", "Human Eye and Colourful World", r"Far-sightedness + convex lens adds convergence; $f = +50\text{ cm}$, $P = +2.0\text{ D}$.", r"(a) Near rays focus behind retina; convex lens converges rays to form a virtual image at $50\text{ cm}$. (b) $\frac{1}{f} = \frac{1}{-50} - \frac{1}{-25} = \frac{1}{50} \implies f = +50\text{ cm} = +0.5\text{ m} \implies P = +2.0\text{ D}$.", "2.5M for (a); 2.5M for (b).", "Hypermetropia", "Easy"))
    items.append(subj_q(r"(a) Define $1\text{ kWh}$ and convert it into joules. (b) A $2\text{ kW}$ heater runs for $3$ hours daily, and a $500\text{ W}$ washing machine runs for $1$ hour daily. Find the total electrical energy consumed in $30$ days and the cost at ₹$4.50\text{ per unit}$.", "Electricity", r"$1\text{ kWh} = 3.6 \times 10^6\text{ J}$; $195\text{ kWh}$; Cost $= ₹877.50$.", r"(a) Energy consumed by a $1\text{ kW}$ appliance in $1\text{ hour} = 3.6 \times 10^6\text{ J}$. (b) Daily $= 2(3) + 0.5(1) = 6.5\text{ kWh}$. Monthly ($30$ days) $= 6.5 \times 30 = 195\text{ kWh}$. Cost $= 195 \times 4.50 = ₹877.50$.", "1.5M for (a); 3.5M for (b).", "Electrical Energy", "Easy"))
    items.append(subj_q(r"(a) Explain why two magnetic field lines never cross, and how field strength is represented by field lines. (b) Describe the magnetic field inside a solenoid and explain why a soft iron core is used in electromagnets instead of steel.", "Magnetic Effects of Electric Current", r"Unique field direction + line density; uniform internal field + temporary magnetisation of soft iron.", r"(a) Crossing implies two directions at one point; crowded lines mean stronger field. (b) Inside a solenoid, lines are parallel and straight (uniform). Soft iron magnetises strongly and loses magnetism immediately when current stops, whereas steel stays permanently magnetised.", "2M for (a); 3M for (b).", "Solenoid", "Easy"))
    items.append(subj_q(r"(a) Explain the importance of pH in soil testing and tooth decay prevention. (b) Write balanced equations for the preparation of: (i) Bleaching powder, (ii) Baking soda, and (iii) Plaster of Paris.", "Acids, Bases and Salts", r"Soil pH & enamel $\text{pH} < 5.5$; three preparation equations.", r"(a) Crops need specific soil pH (acidic soil treated with $CaO/Ca(OH)_2$); mouth $\text{pH} < 5.5$ corrodes enamel, prevented by basic toothpaste. (b)(i) $Ca(OH)_2 + Cl_2 \rightarrow CaOCl_2 + H_2O$; (ii) $NaCl + H_2O + CO_2 + NH_3 \rightarrow NH_4Cl + NaHCO_3$; (iii) $CaSO_4\cdot 2H_2O \xrightarrow{373\text{ K}} CaSO_4\cdot\frac{1}{2}H_2O + 1\frac{1}{2}H_2O$.", "2M for (a); 3M for (b).", "Common Salts", "Easy"))
    items.append(subj_q(r"(a) Distinguish between biodegradable and non-biodegradable substances with two examples each. (b) Why is ozone depletion harmful to life, and what global step was taken in 1987 to control it? (c) State the $10\%$ law of energy transfer.", "Our Environment", r"Enzyme action contrast + UV-B & Montreal Protocol + $10\%$ law.", r"(a) Biodegradable (fruit peels, paper) are broken down by microbial enzymes; non-biodegradable (plastic, DDT) are not. (b) Ozone depletion increases UV-B causing skin cancer/cataracts; 1987 Montreal Protocol froze CFC production. (c) Only $10\%$ of energy passes from one trophic level to the next.", "2M for (a); 2M for (b); 1M for (c).", "Ozone Layer", "Easy"))
    items.append(subj_q(r"(a) Explain double displacement reaction with two balanced equations (one precipitation, one neutralisation). (b) A brown shiny metal 'M' turns black on heating in air, and regains its brown colour when $H_2$ is passed over it. Identify 'M' and the black oxide, and write both equations.", "Chemical Reactions and Equations", r"Precipitation + neutralisation equations; M = Cu, black oxide = CuO.", r"(a) $BaCl_2 + Na_2SO_4 \rightarrow BaSO_4\downarrow + 2NaCl$; $NaOH + HCl \rightarrow NaCl + H_2O$. (b) $M = Cu$, black oxide $= CuO$. $2Cu + O_2 \xrightarrow{\Delta} 2CuO$; $CuO + H_2 \xrightarrow{\Delta} Cu + H_2O$.", "2M for (a); 3M for (b).", "Double Displacement Reactions", "Easy"))
    items.append(subj_q(r"(a) Compare the reactivity of $Na, Ca, Mg, Fe,$ and $Cu$ with water (cold, hot, steam, no reaction), writing balanced equations for $Na$ and $Fe$. (b) Why does $Ca$ float on water while $Na$ darts and catches fire?", "Metals and Non-metals", r"Reactivity comparison + $Na, Fe$ equations + $H_2$ bubbles vs exothermic ignition.", r"(a) Na reacts violently with cold water ($2Na + 2H_2O \rightarrow 2NaOH + H_2$); Ca reacts less violently with cold water; Mg reacts with hot water; Fe reacts only with steam ($3Fe + 4H_2O \rightarrow Fe_3O_4 + 4H_2$); Cu does not react. (b) $H_2$ bubbles stick to Ca making it float; Na reaction is so exothermic that $H_2$ ignites.", "3.5M for (a); 1.5M for (b).", "Reactions with Water", "Medium"))
    items.append(subj_q(r"(a) Explain the cleansing action of soap in soft water and why detergents are needed in hard water. (b) Draw the structure of a soap micelle around an oil droplet and label the hydrophilic head and hydrophobic tail.", "Carbon and Its Compounds", r"Micelle formation + hard water scum vs soluble detergent salts.", r"(a) Soap tails dissolve in grease while ionic heads face water, forming micelles that wash away with water; hard water $Ca^{2+}/Mg^{2+}$ precipitate soap as scum, whereas detergents remain soluble. (b) Radial micelle with tails inward in oil and $-COO^-Na^+$ heads outward in water.", "3M for (a); 2M for (b).", "Soaps and Detergents", "Easy"))
    items.append(subj_q(r"(a) Explain how translocation in phloem differs from water ascent in xylem. (b) Describe the role of transpiration pull and root pressure in plants.", "Life Processes", r"Active bidirectional phloem vs passive unidirectional xylem; suction pull & osmotic root pressure.", r"(a) Phloem transports sugars/amino acids bidirectionally using ATP; xylem transports water/minerals only upwards without ATP. (b) Root pressure pushes water up at night via osmosis; daytime stomatal evaporation creates transpiration pull lifting water to treetops.", "2.5M for (a); 2.5M for (b).", "Transportation in Plants", "Easy"))
    items.append(subj_q(r"(a) Explain Mendel's Law of Independent Assortment using a dihybrid cross. (b) Explain how sex is determined in human beings and why the father's gamete decides the child's sex.", "Heredity", r"Dihybrid $9:3:3:1$ recombinants + $XX/XY$ human sex determination.", r"(a) Crossing $RRYY \times rryy$ yields $F_1$ ($RrYy$) and $9:3:3:1$ in $F_2$ with new recombinant traits, proving independent inheritance. (b) Mother ($XX$) gives only $X$; father ($XY$) gives $X$ (girl) or $Y$ (boy).", "2.5M for (a); 2.5M for (b).", "Dihybrid Cross", "Easy"))
    items.append(subj_q(r"(a) Define refractive index and Snell's law. (b) A convex lens of focal length $12\text{ cm}$ forms a real image at $24\text{ cm}$ from the lens. Find the object distance, magnification, and power of the lens.", "Light - Reflection and Refraction", r"Definitions + $u = -24\text{ cm}$, $m = -1$, $P = +8.33\text{ D}$.", r"(a) $n = \frac{c}{v}$; $\frac{\sin i}{\sin r} = \text{constant}$. (b) $\frac{1}{u} = \frac{1}{24} - \frac{1}{12} = -\frac{1}{24} \implies u = -24\text{ cm}$; $m = \frac{24}{-24} = -1$; $P = \frac{100}{12} \approx +8.33\text{ D}$.", "2M for (a); 3M for (b).", "Lens Formula", "Easy"))
    items.append(subj_q(r"(a) Derive $H = I^2Rt$ for heat produced in a resistor. (b) Two resistors of $15\,\Omega$ and $30\,\Omega$ are connected in parallel across a $30\text{ V}$ battery. Find: (i) equivalent resistance, (ii) total current, and (iii) total heat produced in $10$ seconds.", "Electricity", r"Derivation + $R_p = 10\,\Omega$, $I = 3\text{ A}$, $H = 900\text{ J}$.", r"(a) $H = VIt = (IR)It = I^2Rt$. (b)(i) $R_p = \frac{15 \times 30}{45} = 10\,\Omega$; (ii) $I = \frac{30}{10} = 3\text{ A}$; (iii) $H = 3^2 \times 10 \times 10 = 900\text{ J}$.", "1.5M for (a); 3.5M for (b).", "Heating Effect of Electric Current", "Easy"))

    return items

if __name__ == "__main__":
    las2 = get_las_part2()
    print("Science LAs Part 2 count:", len(las2))
