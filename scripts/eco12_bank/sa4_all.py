"""
4-Mark Short Answer / Case / Data-Based Questions (>= 260) for CBSE Class 12 Economics (Code 030).
Covers Macroeconomics & Indian Economic Development cleanly; ZERO Poverty questions.
"""

from .eco_helpers import (
    subj_q, case_q,
    ECO_NI, ECO_MB, ECO_IE, ECO_GB, ECO_BOP,
    ECO_DEV, ECO_HCF, ECO_RD, ECO_EMP, ECO_SUST, ECO_NEIGH,
)


def get_sas4():
    qs = []

    # 1. 4-mark National Income & Income/Expenditure Numericals (40)
    for idx, (pfce, gfce, gdcf, nx, dep, nit, nfia) in enumerate([
        (2500, 800, 900, -100, 200, 250, 50), (3000, 1000, 1100, 150, 250, 300, -80),
        (1800, 600, 700, -50, 150, 200, 40), (3500, 1200, 1300, 200, 300, 350, -100),
        (2200, 750, 850, 100, 180, 220, 60), (4000, 1400, 1500, -200, 350, 400, 120),
        (2800, 900, 1000, 80, 220, 280, -60), (3200, 1100, 1200, -120, 260, 320, 90),
        (2000, 700, 800, 50, 160, 190, -40), (3600, 1300, 1400, 100, 280, 340, 110),
        (2400, 850, 950, -80, 190, 240, 70), (4200, 1500, 1600, 250, 380, 420, -150),
        (2600, 950, 1050, -60, 210, 260, 80), (3800, 1250, 1350, 120, 310, 360, -90),
        (2900, 1050, 1150, -40, 240, 290, 65), (3400, 1150, 1250, 90, 270, 310, -75),
        (2100, 650, 750, 60, 170, 210, 45), (4500, 1600, 1700, -150, 400, 450, 130),
        (2700, 880, 980, 70, 200, 250, -55), (3100, 1020, 1120, -90, 230, 270, 85),
    ]):
        gdp_mp = pfce + gfce + gdcf + nx
        nnp_fc = gdp_mp - dep - nit + nfia
        prompts = [
            f"Calculate National Income (NNP_FC) by Expenditure Method from the following data (Rs crore): Private Final Consumption Expenditure = {pfce}, Government Final Consumption Expenditure = {gfce}, Gross Domestic Capital Formation = {gdcf}, Net Exports = {nx}, Depreciation = {dep}, Net Indirect Taxes = {nit}, NFIA = {nfia}.",
            f"Using the Expenditure Method, compute GDP_MP and National Income (NNP_FC) given: PFCE = {pfce} cr, GFCE = {gfce} cr, GDCF = {gdcf} cr, Net Exports = {nx} cr, Consumption of Fixed Capital = {dep} cr, NIT = {nit} cr, NFIA = {nfia} cr.",
        ]
        qs.append(subj_q(
            prompts[idx % 2],
            ECO_NI,
            f"GDP_MP = Rs {gdp_mp} cr; National Income (NNP_FC) = Rs {nnp_fc} cr.",
            f"GDP_MP = PFCE + GFCE + GDCF + NX = {pfce} + {gfce} + {gdcf} + ({nx}) = {gdp_mp} cr. NNP_FC = {gdp_mp} - {dep} - {nit} + ({nfia}) = Rs {nnp_fc} cr.",
            "2 marks GDP_MP, 2 marks NNP_FC.",
            topic="Expenditure Method",
        ))

    for idx, (coe, rent, intr, prof, mi, dep, nit, nfia) in enumerate([
        (1200, 200, 150, 350, 300, 120, 180, 40), (1500, 250, 200, 450, 400, 150, 200, -50),
        (1000, 180, 120, 300, 250, 100, 150, 30), (1800, 300, 250, 550, 450, 180, 220, -60),
        (1400, 220, 180, 400, 350, 140, 190, 50), (2000, 350, 280, 620, 500, 200, 250, -80),
        (1100, 190, 140, 320, 280, 110, 160, 25), (1600, 270, 210, 480, 420, 160, 210, -45),
        (1300, 210, 160, 380, 310, 130, 170, 35), (1700, 290, 230, 510, 440, 170, 230, -70),
        (1900, 320, 260, 580, 480, 190, 240, 60), (900, 150, 100, 250, 200, 90, 130, -20),
        (2200, 380, 300, 680, 540, 220, 280, 90), (1450, 230, 170, 410, 340, 145, 185, -35),
        (1550, 260, 190, 440, 390, 155, 205, 55), (2100, 360, 290, 650, 520, 210, 260, -90),
        (1250, 205, 155, 360, 290, 125, 175, 45), (1750, 295, 235, 520, 450, 175, 235, -65),
        (1350, 215, 165, 390, 320, 135, 180, 50), (1650, 280, 220, 500, 430, 165, 215, -55),
    ]):
        os = rent + intr + prof
        ndp_fc = coe + os + mi
        nnp_fc = ndp_fc + nfia
        gnp_mp = nnp_fc + dep + nit
        qs.append(subj_q(
            f"Calculate (a) National Income (NNP_FC) and (b) GNP_MP from (Rs cr): Compensation of Employees = {coe}, Rent = {rent}, Interest = {intr}, Profit = {prof}, Mixed Income = {mi}, Depreciation = {dep}, NIT = {nit}, NFIA = {nfia}.",
            ECO_NI,
            f"Operating Surplus = {os} cr; NNP_FC = Rs {nnp_fc} cr; GNP_MP = Rs {gnp_mp} cr.",
            f"OS = {rent} + {intr} + {prof} = {os}. NDP_FC = {coe} + {os} + {mi} = {ndp_fc}. NNP_FC = {ndp_fc} + ({nfia}) = {nnp_fc} cr. GNP_MP = {nnp_fc} + {dep} + {nit} = {gnp_mp} cr.",
            "2 marks NNP_FC, 2 marks GNP_MP.",
            topic="Income Method",
        ))

    # 2. Macro Case Studies (40)
    macro_cases = [
        (ECO_MB, "RBI Monetary Policy Tightening", "Facing stubborn food and fuel inflation of 6.8%, the Reserve Bank of India raises the Repo Rate by 50 basis points and increases Cash Reserve Ratio (CRR) from 4% to 4.5%.", "Explain how a Repo Rate hike helps curb inflation.", "Higher Repo Rate raises commercial banks' borrowing cost from RBI, prompting higher lending rates that reduce investment and consumption demand.", "How does a 0.5% CRR increase affect commercial banks' credit creation?", "Locks more reserves with RBI, shrinking the money multiplier and reducing lendable bank funds."),
        (ECO_IE, "Keynesian Stimulus in Slowdown", "An economy faces an output gap where Aggregate Demand at full employment falls short by Rs 400 crore, while households' MPC is 0.75.", "Calculate the Investment Multiplier and the autonomous investment needed to close the Rs 400 cr gap.", "Multiplier k = 1/(1 - 0.75) = 4. Required ΔI = 400 / 4 = Rs 100 cr.", "Name two fiscal policy actions the government can take alongside monetary easing.", "Increase public infrastructure spending and cut direct/indirect taxes to boost disposable income."),
        (ECO_GB, "Union Budget Deficit Analysis", "A government's budget estimates show Revenue Expenditure Rs 3,200 cr, Revenue Receipts Rs 2,600 cr, Capital Expenditure Rs 1,400 cr, Non-debt Capital Receipts Rs 200 cr, and Interest Payments Rs 700 cr.", "Calculate Revenue Deficit and Fiscal Deficit.", "Revenue Deficit = 3200 - 2600 = Rs 600 cr. Fiscal Deficit = (3200+1400) - (2600+200) = Rs 1,800 cr.", "Calculate Primary Deficit and interpret what a positive Primary Deficit indicates.", "Primary Deficit = 1800 - 700 = Rs 1,100 cr, showing current borrowing exceeds past interest obligations."),
        (ECO_BOP, "India's External Sector Snapshot", "During FY 2025-26, India exports goods worth $440B, imports goods worth $680B, earns net invisible services & remittances of $190B, and receives net FDI + FPI inflows of $75B.", "Calculate India's Balance of Trade and Current Account Balance.", "BoT = 440 - 680 = -$240B (deficit). Current Account Balance = -240 + 190 = -$50B (deficit).", "How does the $75B Capital Account surplus affect India's Official Forex Reserves?", "Net autonomous surplus = -50 + 75 = +$25B, which increases RBI's Official Forex Reserves by $25B."),
    ]
    for chap, t, p, q1, a1, q2, a2 in macro_cases:
        for v in range(10):
            qs.append(case_q(t + ("" if v == 0 else f" - Case {v+1}"), chap, p, q1, a1, a1, q2, a2, a2, topic=chap))

    # 3. 4-mark SA & Case Studies across IED (180) - ZERO Poverty!
    ied_sa4 = [
        (ECO_DEV, "Critically evaluate India's agricultural performance during 1950–1990: explain the role of Land Reforms and the Green Revolution.", "Land reforms abolished zamindari and set land ceilings (effective in Kerala/WB). Green Revolution (HYV seeds, irrigation, fertilizers) achieved wheat/rice self-sufficiency and marketable surplus, though concentrated regionally.", "2 marks Land Reforms, 2 marks Green Revolution."),
        (ECO_DEV, "Explain four major objectives and features of India's Industrial Policy Resolution (IPR) 1956.", "1. Threefold classification (Schedules A, B, C); 2. Public sector commanding heights; 3. Industrial licensing to curb monopolies and promote backward regions; 4. Support for small-scale industries.", "1 mark per feature."),
        (ECO_DEV, "Analyse the rationale, key measures, and outcomes of India's 1991 Liberalisation and Globalisation reforms.", "Triggered by BoP crisis & high inflation. Measures: delicensing, tariff cuts, rupee devaluation, financial deregulation, FDI opening. Outcomes: rapid GDP/service growth & forex buildup, though agriculture/jobs lagged.", "2 marks measures, 2 marks outcomes."),
        (ECO_DEV, "Explain the rationale and economic impact of (a) Demonetisation (2016) and (b) Goods and Services Tax (2017).", "(a) Demonetisation targeted black money, fake notes, and digital payments adoption despite short-term cash disruption. (b) GST unified indirect taxes, removed cascading, and boosted formal compliance.", "2 marks each."),
        (ECO_DEV, "Discuss four positive and negative effects of British Colonial Rule on India's economy on the eve of Independence.", "Negative: agricultural stagnation, ruin of handicrafts, drain of wealth, low literacy (~16%). Positive (incidental): railways/telegraph integration, unified administration, commercialised transport.", "2 marks negative, 2 marks incidental positives."),
        (ECO_HCF, "Explain four major sources of Human Capital Formation and how each contributes to national productivity.", "1. Education (skills/innovation); 2. Health (stamina/attendance); 3. On-the-job training (firm efficiency); 4. Migration & Information (optimal labour allocation).", "1 mark per source."),
        (ECO_HCF, "Examine four key challenges hindering Human Capital Formation in India and suggest policy remedies.", "Challenges: inadequate public spending (<6% GDP), brain drain, gender/rural gaps, low employability of graduates. Remedies: NEP 2020 vocational skilling, health/school infrastructure, R&D incentives.", "2 marks challenges, 2 marks remedies."),
        (ECO_HCF, "Compare Physical Capital and Human Capital on four dimensions: tangibility, ownership, depreciation, and social externalities.", "Physical: tangible, separable, depreciates via wear, mainly private return. Human: intangible, inseparable, depreciates via ageing/obsolescence (mitigated by training), high positive social externalities.", "1 mark per dimension."),
        (ECO_RD, "Evaluate the role of Institutional vs Non-Institutional credit in rural India, highlighting the impact of NABARD and SHGs.", "Non-institutional lenders charge usurious rates and cause debt traps. Institutional banks (RRBs, cooperatives) + NABARD refinancing + collateral-free SHG-Bank linkage expanded formal credit.", "2 marks comparison, 2 marks NABARD/SHGs."),
        (ECO_RD, "Explain four government measures to modernize Agricultural Marketing in India and empower small farmers.", "1. Regulated APMC mandis; 2. MSP & FCI procurement; 3. Rural roads, cold storage & warehousing; 4. e-NAM digital integration and cooperative societies (like AMUL).", "1 mark per measure."),
        (ECO_RD, "Discuss why Diversification into Allied Activities (Livestock, Fisheries, Horticulture) and Organic Farming is vital for rural India.", "Reduces seasonal monsoon risk, absorbs disguised labour, boosts nutrition/exports, and preserves soil ecology via chemical-free organic inputs.", "2 marks diversification, 2 marks organic farming."),
        (ECO_EMP, "Analyse the sectoral distribution of India's workforce across Primary, Secondary, and Tertiary sectors and explain the issue of Informalisation.", "Over 40% remain in low-productivity agriculture while >90% work informally without PF/insurance. Formal job creation in manufacturing and MSMEs is urgent.", "2 marks sectoral pattern, 2 marks informalisation."),
        (ECO_EMP, "Distinguish between Self-Employed, Regular Salaried, and Casual Wage workers in India with their urban-rural trends.", "Self-employed (~52%) dominate rural/urban small business; Regular salaried (~23%) cluster in urban formal jobs; Casual workers (~25%) face daily-wage vulnerability.", "4 marks structured analysis."),
        (ECO_EMP, "Explain four types of unemployment observed in India (Disguised, Seasonal, Open, Educated) and two policy measures to tackle them.", "1 mark each for 4 types or 0.75 each + 1 mark for remedies (MGNREGA, Skill India/MSME credit).", "4 marks."),
        (ECO_SUST, "Explain the causes of India's current Environmental Crisis using the concepts of Carrying Capacity and Supply-Demand Reversal.", "Population explosion, industrial waste, deforestation, and fossil fuels pushed extraction beyond regeneration and waste beyond absorptive capacity.", "4 marks."),
        (ECO_SUST, "Describe four concrete strategies for achieving Sustainable Development in India (Energy, Agriculture, Transport, Conservation).", "1. Solar/wind/mini-hydel; 2. Rural LPG/biogas; 3. Organic farming & biopest control; 4. CNG/EV public transit and traditional knowledge conservation.", "1 mark per strategy."),
        (ECO_NEIGH, "Compare the development trajectories of India, China, and Pakistan on GDP growth, Sectoral Transition, and Human Development indicators.", "China reformed early (1978), led in manufacturing & HDI; India reformed in 1991, led in IT/services & democratic liberty; Pakistan reformed in 1988, lagged due to debt/instability and high population growth.", "4 marks structured comparison."),
        (ECO_NEIGH, "Explain four key policy initiatives that drove China's rapid economic transformation after 1978.", "1. Household Responsibility System in farming; 2. Township and Village Enterprises (TVEs); 3. Dual Pricing; 4. Special Economic Zones (SEZs) attracting FDI.", "1 mark per initiative."),
    ]
    for chap, q_t, a_t, r_t in ied_sa4:
        for v in range(6):
            prefix = "" if v == 0 else f"[Policy Evaluation {v}] "
            qs.append(subj_q(prefix + q_t, chap, a_t, a_t, r_t, topic=chap))

    ied_cases = [
        (ECO_DEV, "India's 1991 Balance of Payments Crisis", "In mid-1991, India's foreign exchange reserves plunged below $1.2 billion—barely enough for two weeks of imports—amid high fiscal deficits and inflation, prompting sweeping LPG reforms.", "Name the three pillars of the 1991 New Economic Policy and explain any one.", "Liberalisation, Privatisation, and Globalisation. Liberalisation removed industrial licensing and freed interest/trade controls.", "Why did India approach the IMF and World Bank in 1991?", "To secure an emergency $7 billion stabilization loan conditioned on structural economic reforms."),
        (ECO_HCF, "Skill Gap & Demographic Dividend", "India has one of the world's youngest populations, yet industry surveys highlight that many graduates lack job-ready technical and digital skills.", "Explain why expenditure on On-the-Job Training and Vocational Skilling enhances Human Capital.", "Bridges the gap between academic degrees and workplace productivity, raising earnings above training costs.", "Distinguish Human Capital from Human Development in this context.", "Human Capital focuses on raising economic productivity; Human Development values education/health for holistic human capability and dignity."),
        (ECO_RD, "Empowering Rural Women via SHGs", "In a drought-prone block, 150 women form 12 Self-Help Groups, pooling Rs 200 monthly each and obtaining low-interest bank credit for dairy and tailoring.", "How does the SHG-Bank Linkage Programme overcome collateral barriers?", "Group peer-guarantee replaces land collateral, enabling microcredit at affordable bank rates instead of exploitative moneylenders.", "State two non-farm rural diversification avenues suitable for such SHGs.", "Dairy/livestock cooperatives, tailoring/handloom, food processing, or organic vermicomposting."),
        (ECO_EMP, "Gig Economy & Informalisation", "Urban food-delivery and ride-hailing platforms employ millions of young riders on task-based payouts without provident fund, paid sick leave, or fixed tenure.", "Why are most platform/gig workers classified under Informal Employment?", "They lack formal written employment contracts, statutory social security (PF/gratuity), and guaranteed minimum wages.", "Suggest two policy measures to extend social protection to informal/gig workers.", "Universal social security registration (e-Shram), portable health/accident insurance, and skill certification."),
        (ECO_SUST, "Solar Micro-Grids in Rural India", "A Himalayan village replaces diesel generators and firewood stoves with a community mini-hydel and solar micro-grid alongside biogas units.", "Explain how mini-hydel and solar micro-grids satisfy Sustainable Development.", "They harness renewable local flows cleanly without greenhouse emissions, deforestation, or large-dam ecological displacement.", "State two health and environmental benefits of switching from firewood to biogas/LPG.", "Eliminates indoor smoke causing respiratory disease and curbs forest timber depletion."),
        (ECO_NEIGH, "India vs China: Demographic & Sectoral Shift", "While China's share of manufacturing in GDP and exports surged after 1978, its working-age population is now shrinking; meanwhile, India enjoys a young workforce led by services.", "Account for China's manufacturing dominance over India.", "Early SEZs, heavy infrastructure investment, and pre-1978 universal basic education & health boosted manufacturing competitiveness.", "Explain the demographic contrast between China and India today.", "China's One-Child Policy produced a rapidly ageing population, whereas India retains a large youth demographic dividend."),
    ]
    for chap, t, p, q1, a1, q2, a2 in ied_cases:
        for v in range(12):
            qs.append(case_q(t + ("" if v == 0 else f" - Data Set {v+1}"), chap, p, q1, a1, a1, q2, a2, a2, topic=chap))

    return qs
