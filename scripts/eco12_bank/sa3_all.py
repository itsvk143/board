"""
3-Mark Short Answer Questions (>= 175) for CBSE Class 12 Economics (Code 030).
Covers Macroeconomics & Indian Economic Development cleanly; ZERO Poverty questions.
"""

from .eco_helpers import (
    subj_q,
    ECO_NI, ECO_MB, ECO_IE, ECO_GB, ECO_BOP,
    ECO_DEV, ECO_HCF, ECO_RD, ECO_EMP, ECO_SUST, ECO_NEIGH,
)


def get_sas3():
    qs = []

    # 1. National Income 3-mark numericals (30)
    for idx, (sales, op_stk, cl_stk, ic, nit, dep) in enumerate([
        (1200, 150, 250, 500, 80, 60), (1500, 200, 140, 600, 90, 70), (1800, 100, 220, 720, 100, 80),
        (2200, 300, 250, 950, 120, 100), (1000, 80, 180, 420, 60, 50), (2600, 400, 300, 1100, 150, 120),
        (1400, 120, 200, 580, 70, 60), (2000, 250, 200, 850, 110, 90), (1600, 180, 240, 660, 85, 75),
        (2400, 320, 400, 1080, 140, 110), (1300, 100, 150, 550, 65, 55), (1900, 220, 180, 760, 95, 85),
        (2800, 350, 450, 1200, 160, 140), (1100, 90, 130, 440, 50, 40), (2100, 280, 220, 840, 105, 95),
    ]):
        chg_stk = cl_stk - op_stk
        vo = sales + chg_stk
        gva_mp = vo - ic
        nva_fc = gva_mp - dep - nit
        prompts = [
            f"From the following data (Rs crore): Sales = {sales}, Opening Stock = {op_stk}, Closing Stock = {cl_stk}, Intermediate Consumption = {ic}, Net Indirect Taxes = {nit}, Consumption of Fixed Capital = {dep}. Calculate Net Value Added at Factor Cost (NVA_FC).",
            f"A manufacturing enterprise reports Sales = Rs {sales} cr, Closing Stock = Rs {cl_stk} cr, Opening Stock = Rs {op_stk} cr, Intermediate Cost = Rs {ic} cr, Depreciation = Rs {dep} cr, and NIT = Rs {nit} cr. Compute NVA_FC.",
        ]
        qs.append(subj_q(
            prompts[idx % 2],
            ECO_NI,
            f"Value of Output = {vo} cr; GVA_MP = {gva_mp} cr; NVA_FC = Rs {nva_fc} cr.",
            f"Change in Stock = {cl_stk} - {op_stk} = {chg_stk}. Value of Output = {sales} + ({chg_stk}) = {vo}. GVA_MP = {vo} - {ic} = {gva_mp}. NVA_FC = {gva_mp} - {dep} - {nit} = Rs {nva_fc} cr.",
            "1 mark Value of Output, 1 mark GVA_MP, 1 mark NVA_FC.",
            topic="Value Added Method",
        ))

    for idx, (nom, real) in enumerate([
        (1200, 1000), (1650, 1500), (2400, 2000), (2600, 2000), (1950, 1500),
        (3300, 3000), (4200, 3500), (2750, 2500), (3600, 3000), (4800, 4000),
        (1440, 1200), (2200, 2000), (3120, 2400), (4500, 3600), (5200, 4000),
    ]):
        defl = round((nom / real) * 100, 2)
        qs.append(subj_q(
            f"If Nominal GDP of an economy is Rs {nom} crore and Real GDP is Rs {real} crore, calculate the GDP Deflator and explain why Real GDP is a superior measure of growth.",
            ECO_NI,
            f"GDP Deflator = {defl}. Real GDP eliminates inflation distortion by valuing output at constant base-year prices.",
            f"GDP Deflator = (Nominal GDP / Real GDP) × 100 = ({nom} / {real}) × 100 = {defl}. Real GDP reflects genuine physical output change.",
            "1.5 marks GDP deflator calculation, 1.5 marks explanation.",
            topic="Real vs Nominal GDP",
        ))

    # 2. Money & Banking 3-mark (25)
    for lrr_pct, dep in [(10, 1000), (20, 2000), (12.5, 1500), (5, 500), (25, 4000), (16, 800), (8, 1200), (4, 1000), (10, 2500), (20, 5000)]:
        mult = round(100 / lrr_pct, 2)
        if mult == int(mult):
            mult = int(mult)
        tot = round(dep * mult)
        qs.append(subj_q(
            f"Explain the credit creation process of commercial banks with a numerical example assuming an initial primary deposit of Rs {dep} crore and Legal Reserve Ratio (LRR) of {lrr_pct}%.",
            ECO_MB,
            f"Money Multiplier = {mult}; Total Deposits Created = Rs {tot} cr (Primary {dep} cr + Secondary {tot - dep} cr).",
            f"Banks retain {lrr_pct}% ({round(dep*lrr_pct/100)} cr) as reserves and lend {100-lrr_pct}% ({round(dep*(100-lrr_pct)/100)} cr), which returns as secondary deposits across rounds. Money Multiplier = 1/{lrr_pct}% = {mult}. Total Credit = {dep} × {mult} = Rs {tot} cr.",
            "1 mark process, 1 mark multiplier, 1 mark total deposits created.",
            topic="Credit Creation",
        ))

    mb_sa3 = [
        ("Distinguish between Central Bank (RBI) and Commercial Banks on any three basis points.", "1. Objective: public/macro stability vs profit maximization; 2. Currency issue: sole monopoly of note issue vs no note-issuing power; 3. Public dealing: deals with govt and banks vs accepts household deposits and lends to public.", "1 mark per difference."),
        ("Explain how RBI uses Open Market Operations (OMO) to correct Excess Demand (Inflation) in the economy.", "RBI sells government securities to commercial banks and public, absorbing excess cash reserves, shrinking credit creation, and curbing aggregate demand.", "3 marks for mechanism."),
        ("Explain the 'Banker's Bank and Supervisor' function of the Reserve Bank of India.", "RBI holds bank cash reserves (CRR), clears inter-bank cheques, acts as Lender of Last Resort, and regulates/inspects licensing, branch expansion, and capital adequacy.", "3 marks for 3 clear points."),
        ("Distinguish between Repo Rate and Reverse Repo Rate, stating how each responds to a deflationary gap.", "Repo Rate: rate at which banks borrow from RBI (lowered during deflation). Reverse Repo: rate at which RBI absorbs bank liquidity (lowered during deflation so banks lend to public instead).", "1.5 marks each."),
        ("Explain 'Margin Requirement' as a selective credit control tool of RBI.", "Difference between market value of collateral security and loan amount sanctioned. Raising margin reduces borrowing capacity for speculative sectors without hurting priority sectors.", "3 marks."),
        ("Explain the 'Medium of Exchange' and 'Store of Value' functions of money.", "Medium of exchange removes double coincidence of wants; Store of value allows wealth preservation over time at low storage cost.", "1.5 marks each."),
        ("Explain the components of M1 measure of Money Supply in India.", "M1 = Currency with Public (notes + coins) + Demand Deposits with commercial banks + Other Deposits with RBI.", "1 mark per component."),
        ("Why is Money Supply called a 'stock' concept? Who are the producers of money in India?", "Measured at a point in time. Producers: Government of India (Rs 1 notes/coins), RBI (currency >= Rs 2), and Commercial Banks (demand deposits via credit creation).", "1 mark stock, 2 marks producers."),
        ("How does an increase in Cash Reserve Ratio (CRR) affect credit availability and aggregate demand?", "Higher CRR forces banks to park more reserves with RBI, lowering money multiplier, reducing credit supply, and dampening aggregate demand.", "3 marks cause-effect chain."),
        ("Differentiate between Qualitative and Quantitative instruments of Monetary Policy with two examples each.", "Quantitative alter total volume of credit (Repo, CRR, SLR, OMO); Qualitative direct credit flow to/from specific sectors (Margin requirements, Moral suasion, Credit rationing).", "1.5 marks each."),
        ("Explain 'Banker to the Government' function of the Reserve Bank of India.", "RBI maintains government cash balances, makes/receives payments, manages public debt (issuing T-bills/bonds), and advises on fiscal/forex policy.", "3 marks."),
        ("Why is Legal Reserve Ratio (LRR) kept below 100% in fractional-reserve banking?", "Because all depositors rarely withdraw all funds simultaneously, keeping a fraction (CRR+SLR) allows safe liquidity while lending the rest.", "3 marks."),
        ("Explain how 'Moral Suasion' is used by RBI during inflationary pressure.", "RBI persuades banks through meetings, letters, and guidelines to curb non-essential speculative loans and prioritize productive credit.", "3 marks."),
        ("State three limitations of the Barter System that led to the evolution of Money.", "1. Lack of double coincidence of wants; 2. Lack of common measure of value; 3. Difficulty in storing wealth and deferred payments.", "1 mark per limitation."),
        ("Explain High-Powered Money (H) and distinguish it from M1.", "H = Currency with public + Cash reserves of banks with RBI. M1 includes demand deposits created via credit multiplier, making M1 larger than H.", "1.5 marks each."),
    ]
    for q_t, a_t, r_t in mb_sa3:
        qs.append(subj_q(q_t, ECO_MB, a_t, a_t, r_t, topic="Money and Banking"))

    # 3. Income & Employment 3-mark (25)
    for idx, (c_bar, mpc, inv) in enumerate([
        (100, 0.8, 200), (150, 0.75, 100), (80, 0.6, 120), (200, 0.5, 300), (120, 0.8, 180),
        (50, 0.9, 100), (160, 0.8, 240), (90, 0.7, 210), (250, 0.75, 250), (100, 0.6, 300),
    ]):
        mps = round(1 - mpc, 2)
        y_eq = round((c_bar + inv) / mps)
        c_eq = round(c_bar + mpc * y_eq)
        s_eq = y_eq - c_eq
        qs.append(subj_q(
            f"In an economy, the Consumption Function is C = {c_bar} + {mpc}Y and Autonomous Investment is Rs {inv} crore. Calculate: (a) Equilibrium level of National Income, (b) Consumption at equilibrium, and (c) Saving at equilibrium.",
            ECO_IE,
            f"Y = Rs {y_eq} cr; C = Rs {c_eq} cr; S = Rs {s_eq} cr.",
            f"(a) Y = ({c_bar} + {inv}) / (1 - {mpc}) = {c_bar + inv} / {mps} = Rs {y_eq} cr. (b) C = {c_bar} + {mpc}({y_eq}) = Rs {c_eq} cr. (c) S = Y - C = {y_eq} - {c_eq} = Rs {s_eq} cr (= I).",
            "1 mark each for Y, C, and S.",
            topic="Equilibrium Income",
        ))

    ie_sa3 = [
        ("Explain how the economy adjusts when Ex-ante Saving exceeds Ex-ante Investment (S > I).", "Higher planned saving means lower planned consumption/AD than AS. Unsold inventories pile up, so firms cut output and employment until Income falls and S equals I again.", "3 marks adjustment mechanism."),
        ("Explain how the economy adjusts when Ex-ante Investment exceeds Ex-ante Saving (I > S).", "Planned AD exceeds AS, causing unplanned inventory depletion. Firms expand production and employment until Income rises and S catches up to I.", "3 marks adjustment mechanism."),
        ("Distinguish between Autonomous Investment and Induced Investment.", "Autonomous: independent of income level, driven by social welfare/innovation (horizontal line). Induced: depends directly on income and profit expectations (upward sloping).", "1.5 marks each."),
        ("Explain 'Deflationary Gap' and state two fiscal measures to correct it.", "Deflationary gap is shortfall of AD below AS at full-employment output. Fiscal remedies: increase government expenditure and reduce direct/indirect taxes.", "1 mark concept, 2 marks fiscal measures."),
        ("Explain 'Inflationary Gap' and state two monetary measures to correct it.", "Inflationary gap is excess of AD over AS at full employment. Monetary remedies: raise Repo Rate/CRR and sell government securities in OMO.", "1 mark concept, 2 marks monetary measures."),
        ("Distinguish between APC and MPC; can either exceed 1?", "APC = C/Y (can exceed 1 at low income when C > Y); MPC = ΔC/ΔY (always lies between 0 and 1).", "1.5 marks each."),
        ("Distinguish between Voluntary Unemployment and Involuntary Unemployment.", "Voluntary: able-bodied persons unwilling to work at prevailing wage. Involuntary: willing and able persons unable to find work at prevailing wage.", "1.5 marks each."),
        ("Derive the Saving Function S = -C_bar + (1 - b)Y from C = C_bar + bY.", "Since Y = C + S, S = Y - (C_bar + bY) = -C_bar + (1 - b)Y, where -C_bar is dissaving at Y=0 and (1 - b) = MPS.", "3 marks derivation."),
        ("Explain why Aggregate Supply (AS) curve is a 45-degree straight line passing through the origin.", "AS represents National Income (Y = C + S). Every point on the 45-degree line equates vertical expenditure (C+S) with horizontal income (Y).", "3 marks."),
        ("State three precautions while using the Investment Multiplier in real economies.", "1. Availability of excess capacity/resources; 2. Stability of MPC; 3. Minimal import/tax/hoarding leakages.", "1 mark per point."),
        ("Distinguish between Ex-ante and Ex-post Saving.", "Ex-ante: planned saving before the year starts; Ex-post: actual realized saving at year-end (always equals ex-post investment).", "1.5 marks each."),
        ("What happens to equilibrium income if MPC rises from 0.5 to 0.8 for the same autonomous investment increase?", "Multiplier jumps from 2 to 5, causing a 2.5× larger expansion in National Income.", "3 marks."),
        ("Explain 'Full Employment Equilibrium' vs 'Underemployment Equilibrium'.", "Full employment equilibrium: AD = AS with zero involuntary unemployment. Underemployment equilibrium: AD = AS below full-employment capacity due to deficient demand.", "1.5 marks each."),
        ("How does reducing personal income tax correct Deficient Demand?", "Lower income tax raises households' disposable income, boosting consumption (C) and Aggregate Demand via the multiplier.", "3 marks."),
        ("Explain 'Paradox of Thrift' in Keynesian macroeconomics.", "If all households try to save more simultaneously without higher investment, AD falls, reducing National Income and leaving total saving unchanged or lower.", "3 marks."),
    ]
    for q_t, a_t, r_t in ie_sa3:
        qs.append(subj_q(q_t, ECO_IE, a_t, a_t, r_t, topic="Income and Employment"))

    # 4. Government Budget & BoP 3-mark (30)
    gb_bop_sa3 = [
        (ECO_GB, "Explain the 'Allocation of Resources' objective of the Government Budget.", "Government reallocates resources toward social/public goods (defence, roads, sanitation) via tax concessions, subsidies, and direct public production where private profit fails.", "3 marks."),
        (ECO_GB, "Explain the 'Economic Stability' objective of the Government Budget.", "During inflation, surplus budgets (higher taxes, lower spending) curb AD; during recession, deficit budgets stimulate demand and employment.", "3 marks."),
        (ECO_GB, "Distinguish between Revenue Receipts and Capital Receipts with two examples each.", "Revenue: neither create liability nor reduce assets (GST, income tax, fees). Capital: create liability or reduce assets (borrowings, disinvestment, loan recovery).", "1.5 marks each."),
        (ECO_GB, "Distinguish between Revenue Expenditure and Capital Expenditure with two examples each.", "Revenue: no asset creation or liability reduction (salaries, interest, subsidies). Capital: creates assets or reduces liabilities (highways, hospitals, debt repayment).", "1.5 marks each."),
        (ECO_GB, "Distinguish between Direct Taxes and Indirect Taxes with two examples each.", "Direct: burden cannot be shifted (income tax, corporate tax). Indirect: burden shifted to buyers (GST, customs duty).", "1.5 marks each."),
        (ECO_GB, "Explain the significance of Revenue Deficit, Fiscal Deficit, and Primary Deficit.", "Revenue Deficit: govt dissaving on consumption; Fiscal Deficit: total borrowing need; Primary Deficit: borrowing need excluding past interest.", "1 mark each."),
        (ECO_GB, "Can there be a Fiscal Deficit without a Revenue Deficit? Explain.", "Yes, when Revenue Budget is balanced or in surplus, but Capital Expenditure exceeds non-debt Capital Receipts.", "3 marks."),
        (ECO_GB, "Why are subsidies on LPG or fertilizers treated as Revenue Expenditure?", "Subsidies are recurring transfer outlays that neither create durable physical assets nor reduce government liabilities.", "3 marks."),
        (ECO_GB, "Classify with reason: (a) Disinvestment of Air India, (b) Dividend from ONGC, (c) Metro construction.", "(a) Capital Receipt (reduces assets); (b) Non-Tax Revenue Receipt; (c) Capital Expenditure (creates asset).", "1 mark each."),
        (ECO_GB, "How can the Government reduce a high Revenue Deficit?", "Curb non-essential administrative spending, rationalize subsidies, and widen direct/GST tax compliance.", "3 marks."),

        (ECO_BOP, "Distinguish between Balance of Trade (BoT) and Balance on Current Account.", "BoT covers only visible goods exports minus imports. Current Account includes BoT plus invisible services, factor income, and unilateral transfers.", "1.5 marks each."),
        (ECO_BOP, "Distinguish between Current Account and Capital Account of BoP.", "Current Account records flows of goods, services, income, and transfers without changing asset/liability stock. Capital Account records FDI, FPI, and loans altering international assets/liabilities.", "1.5 marks each."),
        (ECO_BOP, "Distinguish between Autonomous and Accommodating items in Balance of Payments.", "Autonomous ('above the line'): profit-driven independent of BoP. Accommodating ('below the line'): official RBI/IMF balancing transactions.", "1.5 marks each."),
        (ECO_BOP, "Explain three sources of Demand for Foreign Exchange in India.", "1. Import of goods and services; 2. Foreign tourism/education by Indians; 3. Outward FDI/portfolio investments and gifts sent abroad.", "1 mark per source."),
        (ECO_BOP, "Explain three sources of Supply of Foreign Exchange in India.", "1. Export of goods and IT services; 2. Foreign tourists visiting India; 3. Inward FDI/FPI and NRI remittances.", "1 mark per source."),
        (ECO_BOP, "Distinguish between Currency Depreciation and Currency Devaluation.", "Depreciation: market-driven fall in currency value under flexible rates. Devaluation: deliberate official downward revision by govt/RBI under fixed rates.", "1.5 marks each."),
        (ECO_BOP, "How does depreciation of the Indian Rupee affect India's Exports and Imports?", "Exports become cheaper in USD terms (rising export volume), while imports become costlier in INR terms (reducing import demand).", "1.5 marks exports, 1.5 marks imports."),
        (ECO_BOP, "Explain 'Managed Floating Exchange Rate System'.", "Exchange rate is primarily determined by market demand and supply, while the Central Bank intervenes selectively via forex buying/selling to curb excessive volatility.", "3 marks."),
        (ECO_BOP, "Classify in BoP with reason: (a) Software exports to USA, (b) FDI by Tesla in India, (c) Gift sent to relative abroad.", "(a) Current Account Credit; (b) Capital Account Credit; (c) Current Account Debit (unilateral transfer).", "1 mark each."),
        (ECO_BOP, "Distinguish between Fixed Exchange Rate and Flexible Exchange Rate systems.", "Fixed: pegged by govt/central bank requiring large forex reserves. Flexible: market-determined by demand/supply without reserve drain.", "1.5 marks each."),
    ]
    for chap, q_t, a_t, r_t in gb_bop_sa3:
        qs.append(subj_q(q_t, chap, a_t, a_t, r_t, topic=chap))

    # Budget numericals (10)
    for idx, (re_exp, re_rec, ce_exp, ndcr, int_p) in enumerate([
        (1000, 800, 500, 100, 200), (1400, 1000, 600, 150, 250), (1800, 1400, 800, 200, 350),
        (2200, 1700, 900, 200, 400), (1600, 1200, 700, 100, 300), (2500, 2000, 1000, 300, 500),
        (1200, 950, 550, 100, 180), (3000, 2400, 1200, 400, 600), (1900, 1500, 750, 150, 320),
        (2100, 1650, 850, 150, 380),
    ]):
        rd = re_exp - re_rec
        fd = (re_exp + ce_exp) - (re_rec + ndcr)
        pd = fd - int_p
        qs.append(subj_q(
            f"From the budget data (Rs cr): Revenue Exp = {re_exp}, Revenue Receipts = {re_rec}, Capital Exp = {ce_exp}, Non-debt Capital Receipts = {ndcr}, Interest Payments = {int_p}. Calculate Revenue Deficit, Fiscal Deficit, and Primary Deficit.",
            ECO_GB,
            f"Revenue Deficit = Rs {rd} cr; Fiscal Deficit = Rs {fd} cr; Primary Deficit = Rs {pd} cr.",
            f"RD = {re_exp} - {re_rec} = {rd}. FD = ({re_exp}+{ce_exp}) - ({re_rec}+{ndcr}) = {fd}. PD = {fd} - {int_p} = {pd}.",
            "1 mark each.",
            topic="Budget Deficits",
        ))

    # 5. Indian Economic Development 3-mark (60) - ZERO Poverty!
    ied_sa3 = [
        (ECO_DEV, "State three adverse impacts of British colonial rule on India's agricultural sector.", "1. Exploitative Zamindari tenure without land investment; 2. Forced commercialization (indigo/cotton) causing food scarcity; 3. Low irrigation and stagnant productivity.", "1 mark per point."),
        (ECO_DEV, "Explain any three goals of India's Five-Year Plans: Growth, Modernisation, Self-Reliance, and Equity.", "Growth: higher GDP; Modernisation: new technology & social outlook; Self-Reliance: reducing import/foreign dependence; Equity: broad-based sharing of prosperity.", "1 mark per goal (any 3)."),
        (ECO_DEV, "Explain three achievements and three limitations of the Green Revolution in India.", "Achievements: food self-sufficiency, marketable surplus, buffer stocks. Limitations: limited to wheat/rice, regional bias (Punjab/Haryana), ecological/water-table stress.", "1.5 marks achievements, 1.5 marks limitations."),
        (ECO_DEV, "Why was the Public Sector given a leading role in Indian industrial development during 1950–1990?", "1. Private sector lacked massive capital for heavy infrastructure; 2. Small domestic market deterred private risk; 3. Socialistic equity and regional balance.", "1 mark per reason."),
        (ECO_DEV, "Explain three Liberalisation measures introduced in India's financial/industrial sector in 1991.", "1. Abolition of industrial licensing for most sectors; 2. Deregulation of interest rates & private banks entry; 3. Reduction of import tariffs and MRTP asset limits.", "1 mark per measure."),
        (ECO_DEV, "What is 'Outsourcing'? Give two reasons why India emerged as a global outsourcing hub.", "Contracting non-core IT/BPO services to specialized external firms. Reasons: skilled English-speaking youth and competitive wage costs.", "1 mark meaning, 2 marks reasons."),
        (ECO_DEV, "Explain the rationale behind introducing Goods and Services Tax (GST) in 2017.", "Eliminated cascading tax-on-tax, unified fragmented state indirect taxes into 'One Nation, One Tax', and widened formal tax compliance.", "3 marks."),
        (ECO_DEV, "Distinguish between Bilateral and Multilateral trade, and state one benefit of WTO membership for India.", "Bilateral: between two countries; Multilateral: among many nations under common rules. WTO gives India rule-based MFN market access and dispute settlement.", "2 marks diff, 1 mark WTO."),
        (ECO_DEV, "Explain 'Navratna' policy and how it reformed Public Sector Enterprises.", "Granted financial and managerial autonomy to top profit-making CPSEs to form joint ventures, raise capital, and compete globally.", "3 marks."),
        (ECO_DEV, "State three criticisms of India's post-1991 LPG reforms.", "1. Slow agricultural growth due to lower rural public investment; 2. Jobless growth in formal manufacturing; 3. Rising income/regional inequality.", "1 mark per criticism."),

        (ECO_HCF, "Explain three sources of Human Capital Formation: Education, Health, and On-the-Job Training.", "Education builds cognitive/technical skills; Health raises stamina and attendance; On-the-job training imparts firm-specific efficiency.", "1 mark each."),
        (ECO_HCF, "Distinguish between Physical Capital and Human Capital on three basis points.", "1. Tangibility: tangible vs intangible; 2. Separability: separable from owner vs inseparable; 3. Mobility: high physical mobility vs restricted by cultural/visa barriers.", "1 mark per difference."),
        (ECO_HCF, "Distinguish between Human Capital and Human Development.", "Human Capital views education/health as means to boost productivity. Human Development views education/health as ends in themselves for human dignity and well-being.", "3 marks."),
        (ECO_HCF, "Explain three major problems facing Human Capital Formation in India.", "1. Rising population straining school/health infrastructure; 2. Brain drain of skilled graduates; 3. Low public spending (<6% GDP target) and skill mismatch.", "1 mark per problem."),
        (ECO_HCF, "Why is expenditure on Migration treated as an investment in Human Capital Formation?", "Qualified workers relocate to regions offering higher wages; the lifetime earnings gain exceeds transport and psychological relocation costs.", "3 marks."),
        (ECO_HCF, "State the respective regulatory roles of NCERT, UGC, and AICTE in India.", "NCERT: school curriculum/textbooks; UGC: university standards and grants; AICTE: technical and engineering education.", "1 mark each."),
        (ECO_HCF, "Explain the two-way relationship between Human Capital and Economic Growth.", "Skilled, healthy workers innovate and raise GDP; higher national income enables greater public/private investment in schools and hospitals.", "3 marks."),
        (ECO_HCF, "Why is government intervention essential in education and health markets?", "Private providers price out low-income families, and positive externalities (literacy, vaccination) create social benefits exceeding private returns.", "3 marks."),

        (ECO_RD, "Explain three limitations of rural institutional credit in India.", "1. Collateral demands exclude landless/marginal farmers; 2. High loan overdues/NPAs; 3. Complex paperwork driving poor farmers back to moneylenders.", "1 mark per limitation."),
        (ECO_RD, "Explain how Self-Help Groups (SHGs) promote rural financial inclusion and women's empowerment.", "Pool small regular member savings, provide collateral-free microcredit via SHG-Bank Linkage, and build collective entrepreneurship.", "3 marks."),
        (ECO_RD, "State three measures taken by the Government of India to improve Agricultural Marketing.", "1. Regulated APMC markets; 2. Minimum Support Price (MSP) & FCI procurement; 3. e-NAM digital platform and cold-chain storage.", "1 mark per measure."),
        (ECO_RD, "Explain three benefits and three limitations of Organic Farming in India.", "Benefits: chemical-free food, soil health, export premium. Limitations: lower initial yields, shorter shelf life, inadequate cold-chain & marketing.", "1.5 marks benefits, 1.5 marks limitations."),
        (ECO_RD, "Why is Diversification of Agricultural Activities vital for sustainable rural livelihoods?", "1. Reduces dependence on erratic monsoons; 2. Provides off-season income via dairy/fisheries/horticulture; 3. Absorbs disguised surplus labour.", "1 mark per point."),
        (ECO_RD, "Explain the significance of Operation Flood (White Revolution) and Golden Revolution in rural India.", "Operation Flood boosted milk output via dairy cooperatives; Golden Revolution expanded horticulture/honey, diversifying small-farmer incomes.", "1.5 marks each."),
        (ECO_RD, "What is 'Distress Sale' in agriculture and how do warehousing facilities solve it?", "Selling harvest immediately at depressed prices due to urgent cash need. Scientific warehouses with warehouse-receipt loans let farmers wait for fair prices.", "3 marks."),
        (ECO_RD, "Explain the role of NABARD in India's rural credit architecture.", "Apex refinancing body (est. 1982) coordinating cooperative banks, RRBs, and SHG-Bank linkages while funding rural infrastructure (RIDF).", "3 marks."),

        (ECO_EMP, "Explain why Worker-Population Ratio (WPR) is higher in rural India than in urban India.", "Lower household incomes compel rural residents to enter work early without affording prolonged job search, whereas urban youth stay longer in education.", "3 marks."),
        (ECO_EMP, "Distinguish between Formal (Organised) Sector and Informal (Unorganised) Sector workers.", "Formal: >=10 hired workers, written contracts, PF/pension/paid leave. Informal: <10 hired workers, no social security, irregular wages.", "1.5 marks each."),
        (ECO_EMP, "Explain 'Disguised Unemployment' and 'Seasonal Unemployment' with examples.", "Disguised: extra family members on farm with zero marginal product. Seasonal: farm/sugar-mill workers jobless during off-season months.", "1.5 marks each."),
        (ECO_EMP, "What is 'Casualisation of Workforce'? State two reasons for its rise in India.", "Growing share of daily-wage casual workers. Reasons: slow formal job growth and businesses preferring flexible contractual labour.", "1 mark meaning, 2 marks reasons."),
        (ECO_EMP, "Explain 'Jobless Growth' and suggest two policy measures to make growth employment-intensive.", "GDP rises via capital/tech without matching jobs. Remedies: support labour-intensive MSMEs, manufacturing, and vocational skilling.", "1 mark meaning, 2 marks remedies."),
        (ECO_EMP, "Why is women's participation in the formal urban workforce relatively low in India?", "Safety/mobility barriers, lack of affordable childcare, skill gaps, and statistical undercounting of unpaid care work.", "3 marks."),
        (ECO_EMP, "Explain the structural mismatch between sectoral GDP share and sectoral employment share in India.", "Services generate >50% of GDP with smaller workforce, whereas agriculture contributes <20% of GDP while still employing over 40% of workers.", "3 marks."),
        (ECO_EMP, "How does MGNREGA 2005 act as a rural employment safety net?", "Guarantees 100 days of unskilled manual wage work per rural household per year, creating rural water/road assets and curbing distress migration.", "3 marks."),

        (ECO_SUST, "Explain four vital functions of the Environment.", "1. Supplies renewable/non-renewable resources; 2. Assimilates wastes; 3. Sustains life via biodiversity; 4. Provides aesthetic services.", "3 marks."),
        (ECO_SUST, "Explain 'Carrying Capacity' and 'Absorptive Capacity' of the environment.", "Carrying capacity: extraction <= regeneration and waste <= absorption. Absorptive capacity: nature's ability to neutralize degradation.", "1.5 marks each."),
        (ECO_SUST, "Distinguish between Global Warming and Ozone Depletion.", "Global Warming: trapping of heat by greenhouse gases (CO2, CH4) raising Earth's temperature. Ozone Depletion: thinning of stratospheric ozone by CFCs allowing harmful UV rays.", "1.5 marks each."),
        (ECO_SUST, "Explain three strategies for Sustainable Development in India.", "1. Shift to solar/wind/mini-hydel renewables; 2. LPG/biogas in rural kitchens; 3. Organic farming, biopest control, and CNG transport.", "1 mark per strategy."),
        (ECO_SUST, "What is the 'Opportunity Cost of Negative Environmental Impact'?", "Economic resources diverted to treat pollution-induced diseases, clean rivers, and import scarce resources represent real lost welfare.", "3 marks."),
        (ECO_SUST, "Explain the significance of the Chipko and Appiko movements in environmental conservation.", "Grassroots forest protection movements (Uttarakhand 1970s; Karnataka 1983) where villagers hugged trees to halt reckless commercial deforestation.", "3 marks."),

        (ECO_NEIGH, "Compare the economic reform timelines of India (1991), China (1978), and Pakistan (1988).", "China reformed early (1978) voluntarily via agriculture & SEZs; Pakistan (1988) and India (1991) reformed later amid macro/BoP pressures.", "3 marks."),
        (ECO_NEIGH, "Explain China's 'Great Leap Forward' (1958) and 'Commune System'.", "GLF aimed at rapid industrialization via backyard steel furnaces; communes pooled rural land and labour for collective farming.", "1.5 marks each."),
        (ECO_NEIGH, "Why did China's manufacturing sector outperform India's, while India led in Services?", "China's SEZs, cheap infrastructure, and pre-reform literacy drew global manufacturing FDI; India's English-skilled graduates powered IT/BPO services.", "3 marks."),
        (ECO_NEIGH, "Explain three reasons for Pakistan's slower economic growth since the late 1990s.", "1. Over-reliance on remittances/foreign aid; 2. Agricultural vulnerability to weather; 3. Political instability and external debt burden.", "1 mark per reason."),
        (ECO_NEIGH, "What are 'Liberty Indicators'? Why are they important when comparing India and China?", "Measures of democratic participation, free speech, and rule of law. While China leads in HDI income/health, India scores higher on democratic liberty indicators.", "3 marks."),
        (ECO_NEIGH, "Explain China's 'One-Child Policy' and its unintended demographic consequence today.", "Introduced in 1979 to curb population growth; succeeded in lowering fertility, but now causes a rapidly ageing population and shrinking workforce.", "3 marks."),
        (ECO_NI, "Distinguish between Final Goods and Intermediate Goods with one example each.", "Final goods are ready for consumption or capital investment (bread bought by household, tractor bought by farmer); intermediate goods are resold or used up as raw material within the same year (flour bought by bakery).", "1.5 marks each."),
        (ECO_NI, "Distinguish between Stock and Flow variables with two examples each.", "Stock is measured at a point in time (wealth, money supply on March 31); Flow is measured over a period of time (national income, depreciation during a year).", "1.5 marks each."),
        (ECO_NI, "Why are net exports included in GDP by Expenditure Method while transfer payments are excluded?", "Net exports reflect foreign spending on current domestic output; transfers are unilateral payments without any current production.", "1.5 marks each."),
        (ECO_MB, "How does lowering the Repo Rate help an economy recover from Deficient Demand?", "Lower Repo Rate reduces banks' borrowing cost from RBI, leading to cheaper loans, higher business investment, and stronger Aggregate Demand.", "3 marks."),
        (ECO_IE, "Explain the relationship between Marginal Propensity to Consume (MPC) and the Investment Multiplier (k).", "Direct positive relationship: k = 1 / (1 - MPC). Higher MPC means larger induced consumption per round, amplifying total income expansion.", "3 marks."),
        (ECO_GB, "Explain how a Government Budget can reduce income inequalities through taxation and public expenditure.", "Progressive direct taxes take a higher share from upper incomes, while targeted subsidies, scholarships, and public healthcare support lower-income households.", "3 marks."),
        (ECO_BOP, "Explain why a BoP Deficit is measured by Autonomous Transactions rather than overall accounting balance.", "Overall BoP always sums to zero due to accommodating official reserve flows; autonomous deficits reveal true external imbalance requiring RBI reserve use or borrowing.", "3 marks."),
        (ECO_DEV, "Explain three features of India's Foreign Trade during British colonial rule.", "1. Exporter of primary raw materials and importer of British finished goods; 2. Britain held monopoly control (>50% trade); 3. Large export surplus drained to finance British war/admin expenses.", "1 mark per feature."),
        (ECO_HCF, "Explain how Preventive, Curative, and Social Medicine contribute to Human Capital Formation.", "Preventive (vaccines), curative (medical care), and social medicine (health literacy/sanitation) reduce sick days, raise stamina, and extend productive working years.", "1 mark each."),
        (ECO_SUST, "Explain the role of Traditional Knowledge and Practices in Sustainable Development in India.", "Traditional systems (Ayurveda, rainwater harvesting, organic composting, bamboo architecture) are eco-friendly, low-cost, and adapted to local ecosystems.", "3 marks."),
    ]
    for chap, q_t, a_t, r_t in ied_sa3:
        qs.append(subj_q(q_t, chap, a_t, a_t, r_t, topic=chap))

    return qs
