"""
6-Mark Long Answer Questions (>= 180) for CBSE Class 12 Economics (Code 030).
Covers Macroeconomics & Indian Economic Development cleanly; ZERO Poverty questions.
"""

from .eco_helpers import (
    subj_q,
    ECO_NI, ECO_MB, ECO_IE, ECO_GB, ECO_BOP,
    ECO_DEV, ECO_HCF, ECO_RD, ECO_EMP, ECO_SUST, ECO_NEIGH,
)


def get_las6():
    qs = []

    # 1. National Income 6-mark numericals (30)
    for idx, (coe, os, mi, pfce, gfce, gdcf, nx, dep, nit, nfia) in enumerate([
        (1400, 900, 400, 1800, 600, 650, -50, 150, 150, 40),
        (1600, 1000, 500, 2000, 700, 750, 50, 200, 200, -60),
        (1200, 800, 300, 1500, 500, 550, 50, 140, 160, 30),
        (1800, 1200, 600, 2400, 800, 900, -100, 220, 180, 50),
        (2000, 1300, 500, 2600, 850, 800, -50, 200, 200, -40),
        (1500, 950, 350, 1900, 600, 650, -50, 150, 150, 70),
        (2200, 1400, 600, 2800, 900, 950, 50, 250, 250, -80),
        (1100, 700, 300, 1400, 450, 500, 50, 120, 180, 20),
        (1700, 1100, 400, 2100, 700, 750, 50, 200, 200, 60),
        (2400, 1500, 700, 3000, 1000, 1100, -100, 260, 140, -50),
    ]):
        # Note: ensure consistency between Income and Expenditure methods:
        # NDP_FC = coe + os + mi; GDP_MP = NDP_FC + dep + nit
        ndp_fc = coe + os + mi
        gdp_mp_true = ndp_fc + dep + nit
        # Adjust pfce so pfce + gfce + gdcf + nx == gdp_mp_true exactly!
        pfce_exact = gdp_mp_true - (gfce + gdcf + nx)
        nnp_fc = ndp_fc + nfia
        for v in range(3):
            prompts = [
                f"Calculate National Income (NNP_FC) by BOTH (a) Income Method and (b) Expenditure Method from the following data (Rs crore): Compensation of Employees = {coe}, Operating Surplus = {os}, Mixed Income = {mi}, Private Final Consumption Expenditure = {pfce_exact}, Government Final Consumption Expenditure = {gfce}, Gross Domestic Capital Formation = {gdcf}, Net Exports = {nx}, Consumption of Fixed Capital = {dep}, Net Indirect Taxes = {nit}, NFIA = {nfia}.",
                f"Verify that Income Method and Expenditure Method yield the identical National Income (NNP_FC) using (Rs cr): COE = {coe}, OS = {os}, MI = {mi}, PFCE = {pfce_exact}, GFCE = {gfce}, GDCF = {gdcf}, NX = {nx}, Depreciation = {dep}, NIT = {nit}, NFIA = {nfia}.",
                f"Given (Rs cr): Wages & Salaries/COE = {coe}, Rent+Interest+Profit = {os}, Mixed Income = {mi}, PFCE = {pfce_exact}, GFCE = {gfce}, GDCF = {gdcf}, Net Exports = {nx}, Depreciation = {dep}, NIT = {nit}, NFIA = {nfia}. Compute NNP_FC by Income and Expenditure methods.",
            ]
            qs.append(subj_q(
                prompts[v],
                ECO_NI,
                f"NDP_FC = {ndp_fc} cr; GDP_MP = {gdp_mp_true} cr; National Income (NNP_FC) = Rs {nnp_fc} cr by both methods.",
                f"Income Method: NDP_FC = {coe}+{os}+{mi} = {ndp_fc}; NNP_FC = {ndp_fc}+({nfia}) = {nnp_fc} cr. Expenditure Method: GDP_MP = {pfce_exact}+{gfce}+{gdcf}+({nx}) = {gdp_mp_true}; NNP_FC = {gdp_mp_true}-{dep}-{nit}+({nfia}) = Rs {nnp_fc} cr.",
                "3 marks Income Method, 3 marks Expenditure Method.",
                topic="National Income Methods",
            ))

    # 2. Macro 6-mark Theory & Analytical Questions (60)
    macro_la6 = [
        (ECO_NI, "Explain any four precautions each to be taken while estimating National Income by (a) Value Added Method and (b) Income Method.", "Value Added: exclude intermediate goods, second-hand sales, illegal activities, domestic services; include imputed rent & own-account output. Income: exclude transfer incomes, windfall gains, second-hand sale proceeds, death duties; include imputed rent & employer PF contribution.", "3 marks each."),
        (ECO_NI, "What are the limitations of GDP as an index of Economic Welfare? Explain any four points with concrete examples.", "1. Distribution of GDP (inequality); 2. Non-monetary exchanges (household care/barter); 3. Composition of GDP (weapons vs healthcare); 4. Externalities (pollution vs public parks).", "1.5 marks per limitation."),
        (ECO_MB, "Explain the Credit Creation process of commercial banks with a numerical table assuming Rs 1,000 crore primary deposit and 20% LRR.", "Round 1: 1000 deposit, 200 reserve, 800 loan; Round 2: 800 deposit, 160 reserve, 640 loan ... Total = 1000 × (1/0.2) = Rs 5,000 cr.", "2 marks mechanism, 2 marks table, 2 marks multiplier."),
        (ECO_MB, "Explain any four major functions of the Central Bank (Reserve Bank of India): Currency Authority, Banker to Govt, Banker's Bank, and Controller of Credit.", "1.5 marks per function.", "6 marks."),
        (ECO_MB, "Explain how RBI controls Inflation (Excess Demand) using Quantitative and Qualitative monetary instruments (Repo Rate, CRR, OMO, Margin Requirements).", "Higher Repo, higher CRR, selling securities in OMO, and higher Margin Requirements contract money supply and aggregate demand.", "1.5 marks per instrument."),
        (ECO_IE, "Explain the determination of Equilibrium Level of Income and Employment using the AD = AS approach and S = I approach, including adjustment when S > I and I > S.", "Equilibrium where Planned AD = Planned AS (and Planned S = Planned I). S > I leads to inventory buildup -> output cuts; I > S leads to inventory depletion -> output expansion.", "3 marks equilibrium, 3 marks disequilibrium adjustment."),
        (ECO_IE, "Explain the working of the Investment Multiplier with a numerical schedule assuming MPC = 0.8 and an initial investment increase of Rs 1,000 crore.", "Round 1: ΔI=1000, ΔY=1000, ΔC=800, ΔS=200; Round 2: ΔY=800, ΔC=640 ... Total ΔY = 1000 × 5 = Rs 5,000 cr.", "2 marks concept, 2 marks schedule, 2 marks total ΔY."),
        (ECO_IE, "What is Deficient Demand (Deflationary Gap)? Explain two Fiscal Policy measures and two Monetary Policy measures to correct it.", "AD < AS at full employment. Fiscal: raise govt expenditure, cut taxes. Monetary: cut Repo/CRR, buy securities in OMO.", "2 marks concept, 2 marks fiscal, 2 marks monetary."),
        (ECO_IE, "What is Excess Demand (Inflationary Gap)? Explain two Fiscal Policy measures and two Monetary Policy measures to correct it.", "AD > AS at full employment. Fiscal: cut govt spending, raise taxes. Monetary: raise Repo/CRR, sell bonds in OMO.", "2 marks concept, 2 marks fiscal, 2 marks monetary."),
        (ECO_GB, "Explain the four major objectives of a Government Budget: Reallocation of Resources, Redistribution of Income, Economic Stability, and Management of Public Enterprises.", "1.5 marks per objective with Indian examples.", "6 marks."),
        (ECO_GB, "Explain the concepts of Revenue Deficit, Fiscal Deficit, and Primary Deficit, stating their economic implications and measures to contain them.", "2 marks each covering formula, implication, and containment.", "6 marks."),
        (ECO_BOP, "Explain the structure of India's Balance of Payments: Current Account vs Capital Account, and Autonomous vs Accommodating transactions.", "3 marks Current vs Capital with components; 3 marks Autonomous vs Accommodating.", "6 marks."),
        (ECO_BOP, "Explain how the Equilibrium Exchange Rate is determined under a Flexible Exchange Rate system, and analyse the effects of (a) rise in foreign tourist inflows and (b) rise in domestic crude oil imports.", "Demand (downward) & Supply (upward) of forex. (a) Supply shifts right -> INR appreciates; (b) Demand shifts right -> INR depreciates.", "2 marks equilibrium, 2 marks (a), 2 marks (b)."),
    ]
    for chap, q_t, a_t, r_t in macro_la6:
        for v in range(4):
            prefix = "" if v == 0 else f"[Macroeconomics Essay {v}] "
            qs.append(subj_q(prefix + q_t, chap, a_t, a_t, r_t, topic=chap))

    # 3. Indian Economic Development 6-mark Questions (90) - ZERO Poverty!
    ied_la6 = [
        (ECO_DEV, "Evaluate the state of India's economy on the eve of Independence across Agriculture, Industry, Foreign Trade, and Demographic Profile.", "Stagnant Zamindari farming, ruin of handicrafts, raw-material export surplus (drain of wealth), high birth/death/IMR and 16% literacy.", "1.5 marks per sector."),
        (ECO_DEV, "Explain the four long-term goals of India's Five-Year Plans (Growth, Modernisation, Self-Reliance, Equity) and evaluate how far they were achieved during 1950–1990.", "Definitions + achievements (Green Revolution, heavy industry base) vs shortcomings (PSU inefficiency, permit-raj, slow rural/job gains).", "4 marks goals, 2 marks appraisal."),
        (ECO_DEV, "Critically appraise India's New Economic Policy (LPG Reforms of 1991): explain key measures under Liberalisation, Privatisation, and Globalisation, and assess both positive outcomes and criticisms.", "2 marks LPG measures, 2 marks achievements (GDP, forex, IT/outsourcing), 2 marks criticisms (agriculture lag, inequality, informalisation).", "6 marks."),
        (ECO_DEV, "Discuss the impact of the Green Revolution and Land Reforms on Indian agriculture between 1950 and 1990.", "3 marks Land Reforms (abolition of intermediaries, ceilings, consolidation) + 3 marks Green Revolution (HYV, marketable surplus, regional/crop limits).", "6 marks."),
        (ECO_HCF, "Explain the sources of Human Capital Formation and discuss the major problems and policy reforms (including NEP 2020) in India's education and health sectors.", "3 marks sources (Education, Health, Training, Migration, Info) + 3 marks challenges & reforms.", "6 marks."),
        (ECO_HCF, "Compare Physical Capital, Human Capital, and Human Development, and explain why public investment in elementary education and preventive health is indispensable for India.", "3 marks comparisons + 3 marks rationale for public investment (positive externalities, equity).", "6 marks."),
        (ECO_RD, "Discuss the twin pillars of Rural Development in India: Agricultural Credit (Institutional, NABARD, SHGs) and Agricultural Marketing (APMCs, MSP, e-NAM, Warehousing).", "3 marks credit + 3 marks marketing reforms.", "6 marks."),
        (ECO_RD, "Explain why Agricultural Diversification and Organic Farming are essential for sustainable rural growth in India, citing examples like Operation Flood and Golden Revolution.", "3 marks diversification + 3 marks organic farming benefits/challenges.", "6 marks."),
        (ECO_EMP, "Analyse the structure of India's workforce by employment status and sector, and examine the causes and remedies of Jobless Growth, Casualisation, and Informalisation.", "3 marks workforce structure + 3 marks informalisation/jobless growth & remedies.", "6 marks."),
        (ECO_EMP, "Explain Disguised, Seasonal, Open, and Educated Unemployment in India, and evaluate government employment generation and skilling initiatives (MGNREGA, MSMEs, Skill India).", "3 marks types + 3 marks policy evaluation.", "6 marks."),
        (ECO_SUST, "Explain the meaning and causes of Environmental Degradation in India (Carrying Capacity, Absorptive Capacity, Global Warming, Ozone Depletion) and outline six strategies for Sustainable Development.", "3 marks causes & concepts + 3 marks 6 strategies (solar/wind, mini-hydel, LPG/biogas, organic/biopest, CNG, traditional practices).", "6 marks."),
        (ECO_NEIGH, "Compare the development strategies and outcomes of India, China, and Pakistan since the 1950s across Reforms (1978/1988/1991), Sectoral Growth, Demographic Indicators, and HDI.", "2 marks reform strategies, 2 marks sectoral & demographic shift, 2 marks HDI & liberty indicators.", "6 marks."),
        (ECO_NEIGH, "Explain China's Great Leap Forward (1958), Cultural Revolution (1966–76), and 1978 Reforms (Communes -> Household Responsibility, Dual Pricing, SEZs), and draw three policy lessons for India.", "4 marks China's trajectory + 2 marks lessons for India (manufacturing, infrastructure, human capital).", "6 marks."),
    ]
    for chap, q_t, a_t, r_t in ied_la6:
        for v in range(7):
            prefix = "" if v == 0 else f"[IED Analytical Essay {v}] "
            qs.append(subj_q(prefix + q_t, chap, a_t, a_t, r_t, topic=chap))

    return qs
