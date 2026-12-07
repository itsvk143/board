"""
Part 1 MCQs (~350) for CBSE Class 12 Economics (Code 030): Macroeconomics (Section A).
All numericals verified in Python.
"""

from .eco_helpers import mcq, ECO_NI, ECO_MB, ECO_IE, ECO_GB, ECO_BOP


def build_eco_mcqs_part1():
    qs = []

    # 1. National Income & Related Aggregates (~80 MCQs)
    ni_concepts = [
        ("Which of the following is a 'Stock' variable in macroeconomics?", ["Wealth as on 31st March", "National Income", "Gross Domestic Capital Formation", "Monthly Savings"], 0, "Stock is measured at a particular point in time."),
        ("Which of the following is a 'Flow' variable?", ["Depreciation during a year", "Money Supply on 1st Jan", "Foreign Exchange Reserves", "Capital stock"], 0, "Flow is measured over a period of time."),
        ("GDP at Market Price minus Depreciation equals:", ["NDP at Market Price", "GNP at Market Price", "NNP at Factor Cost", "NDP at Factor Cost"], 0, "Gross - Depreciation = Net."),
        ("NDP at Factor Cost plus Net Factor Income from Abroad (NFIA) equals:", ["NNP at Factor Cost (National Income)", "GDP at Factor Cost", "GNP at Market Price", "Personal Disposable Income"], 0, "Domestic + NFIA = National."),
        ("Value of Output minus Intermediate Consumption equals:", ["Gross Value Added at Market Price", "Net Value Added at Factor Cost", "Operating Surplus", "Mixed Income"], 0, "GVA_MP = Value of Output - Intermediate Consumption."),
        ("Which item is excluded from Domestic Income (NDP_FC) estimation?", ["Transfer payments like old-age pensions", "Imputed rent of owner-occupied houses", "Employers' contribution to social security", "Commission on sale of second-hand goods"], 0, "Unilateral transfers do not correspond to current production."),
        ("Net Indirect Taxes (NIT) is calculated as:", ["Indirect Taxes minus Subsidies", "Direct Taxes minus Subsidies", "Indirect Taxes plus Subsidies", "GST plus Corporate Tax"], 0, "NIT = Indirect Taxes - Subsidies."),
        ("Real GDP is preferred over Nominal GDP as an index of economic growth because Real GDP:", ["Eliminates the effect of price level changes", "Includes intermediate goods", "Uses current market prices", "Excludes exports"], 0, "Real GDP is valued at constant base-year prices."),
        ("Operating Surplus is the sum of:", ["Rent, Royalty, Interest, and Profit", "Wages, Salaries, and Bonus", "Depreciation and NIT", "Mixed Income and NFIA"], 0, "Operating Surplus = Rent + Royalty + Interest + Profit."),
        ("Which of the following is NOT included in Compensation of Employees?", ["Employee's own contribution to provident fund", "Employer's contribution to social security", "Wages and salaries in cash", "Free housing provided by employer"], 0, "Employee's own contribution is already part of gross wages."),
        ("Brokerage earned on the sale of shares and bonds is:", ["Included in National Income as a productive service", "Excluded as a transfer payment", "Excluded as capital gain", "Counted as intermediate consumption"], 0, "Brokerage is payment for current financial intermediation service."),
        ("Purchase of a tractor by a farmer is classified as:", ["Final Capital Good (Investment)", "Intermediate Good", "Consumer Non-durable Good", "Transfer Payment"], 0, "Capital goods used repeatedly in production are final goods."),
        ("Milk purchased by a household for daily consumption is a:", ["Final Consumption Good", "Intermediate Good", "Capital Good", "Public Good"], 0, "Satisfies direct want of end consumer."),
        ("Milk purchased by a sweet shop to make rasgullas is an:", ["Intermediate Good", "Final Consumption Good", "Capital Good", "Stock Variable"], 0, "Used up as raw material within the same accounting year."),
        ("If Nominal GDP = Rs 1,200 crore and Real GDP = Rs 1,000 crore, the GDP Deflator is:", ["120", "83.33", "200", "100"], 0, "GDP Deflator = (1200 / 1000) * 100 = 120."),
        ("Positive externalities (like a public park) cause GDP to:", ["Underestimate true social welfare", "Overestimate true social welfare", "Equal Net National Product", "Become negative"], 0, "Positive externalities add welfare without market price."),
        ("Negative externalities (like factory air pollution) cause GDP to:", ["Overestimate true economic welfare", "Underestimate true economic welfare", "Eliminate depreciation", "Increase Real GDP automatically"], 0, "GDP ignores environmental degradation costs."),
        ("In a two-sector circular flow model, households supply _____ to firms and receive _____ in return.", ["Factor services; Factor payments", "Final goods; Consumption expenditure", "Taxes; Subsidies", "Imports; Exports"], 0, "Households own factors of production."),
        ("Change in Stock during an accounting year equals:", ["Closing Stock minus Opening Stock", "Opening Stock minus Closing Stock", "Opening Stock plus Closing Stock", "Sales minus Exports"], 0, "Inventory investment = Closing - Opening stock."),
        ("When NFIA is negative, which statement is always true?", ["Domestic Income exceeds National Income", "National Income exceeds Domestic Income", "GDP equals GNP", "NIT is zero"], 0, "National = Domestic + NFIA; negative NFIA means Domestic > National."),
    ]
    for q_t, opts, idx, sol in ni_concepts:
        qs.append(mcq(q_t, ECO_NI, opts, idx, sol, topic="National Income Concepts"))

    # Python-verified National Income numerical MCQs (40)
    for idx, (gdp_mp, dep, nit, nfia) in enumerate([
        (5000, 400, 300, 150), (6200, 500, 450, -100), (4800, 350, 250, 200), (7500, 600, 500, -150),
        (8000, 700, 600, 300), (3600, 300, 200, -50), (9200, 800, 700, 250), (5500, 450, 350, -120),
        (6800, 520, 480, 180), (4200, 320, 280, -80), (10500, 900, 800, 400), (7100, 610, 490, -200),
        (5800, 480, 320, 120), (8400, 640, 560, -160), (4600, 360, 240, 100), (9600, 760, 640, -240),
        (5200, 420, 380, 140), (7800, 580, 520, -180), (6400, 540, 460, 220), (8800, 680, 620, -140),
    ]):
        nnp_fc = gdp_mp - dep - nit + nfia
        ndp_fc = gdp_mp - dep - nit
        qs.append(mcq(
            f"Given GDP_MP = Rs {gdp_mp} cr, Depreciation = Rs {dep} cr, Net Indirect Taxes = Rs {nit} cr, and NFIA = Rs {nfia} cr, calculate National Income (NNP_FC).",
            ECO_NI,
            [f"Rs {nnp_fc} cr", f"Rs {ndp_fc} cr", f"Rs {nnp_fc + dep} cr", f"Rs {nnp_fc + nit} cr"],
            0,
            f"NNP_FC = {gdp_mp} - {dep} - {nit} + ({nfia}) = Rs {nnp_fc} cr.",
            topic="National Income Numericals",
        ))

    for idx, (nom_gdp, deflator) in enumerate([
        (1200, 120), (1500, 125), (2200, 110), (2600, 130), (1800, 150),
        (2800, 140), (3300, 110), (4500, 150), (3600, 120), (5200, 130),
        (2100, 105), (4000, 160), (2700, 135), (3450, 115), (4800, 120),
        (3900, 130), (2400, 120), (5500, 110), (4200, 140), (6000, 150),
    ]):
        real_gdp = round((nom_gdp / deflator) * 100)
        qs.append(mcq(
            f"If Nominal GDP is Rs {nom_gdp} crore and the GDP Deflator is {deflator}, what is the Real GDP?",
            ECO_NI,
            [f"Rs {real_gdp} cr", f"Rs {real_gdp + 100} cr", f"Rs {round(nom_gdp * deflator / 100)} cr", f"Rs {real_gdp - 80} cr"],
            0,
            f"Real GDP = (Nominal GDP / GDP Deflator) × 100 = ({nom_gdp} / {deflator}) × 100 = Rs {real_gdp} cr.",
            topic="Real vs Nominal GDP",
        ))

    # 2. Money and Banking (~70 MCQs)
    mb_concepts = [
        ("Which components make up the M1 measure of Money Supply in India?", ["Currency with public + Demand deposits with banks + Other deposits with RBI", "Currency + Time deposits", "Only coins and currency notes", "Demand deposits + Post office savings"], 0, "M1 = C + DD + OD."),
        ("Which institution acts as the 'Lender of Last Resort' in India?", ["Reserve Bank of India (RBI)", "State Bank of India", "SEBI", "NABARD"], 0, "RBI provides emergency liquidity to solvent banks."),
        ("When RBI increases the Cash Reserve Ratio (CRR), the credit creation capacity of commercial banks:", ["Decreases", "Increases", "Remains unchanged", "Becomes infinite"], 0, "Higher CRR locks up more reserves, lowering the money multiplier."),
        ("The rate at which commercial banks borrow short-term funds from RBI against government securities is called:", ["Repo Rate", "Reverse Repo Rate", "Bank Rate", "Statutory Liquidity Ratio"], 0, "Repo Rate is short-term repurchase rate."),
        ("The rate at which RBI absorbs excess liquidity from commercial banks is:", ["Reverse Repo Rate", "Repo Rate", "Cash Reserve Ratio", "Margin Requirement"], 0, "Reverse Repo drains excess bank reserves."),
        ("Sale of government securities in the Open Market Operations (OMO) by RBI aims to:", ["Curb inflation by reducing money supply", "Expand money supply during deflation", "Increase bank credit creation", "Lower CRR"], 0, "Selling securities absorbs cash from the economy."),
        ("Which of the following is a Qualitative (Selective) credit control instrument of RBI?", ["Margin Requirements", "Repo Rate", "Cash Reserve Ratio", "Open Market Operations"], 0, "Margin requirements, moral suasion, and rationing are qualitative tools."),
        ("Money Supply in India is a _____ concept.", ["Stock", "Flow", "Fiscal", "Real"], 0, "Measured at a specific point in time."),
        ("What does Statutory Liquidity Ratio (SLR) require commercial banks to maintain?", ["A minimum percentage of NDTL in liquid assets like cash, gold, or approved securities with themselves", "Deposits exclusively with RBI", "Zero reserves", "Foreign currency only"], 0, "SLR is held by banks themselves in liquid assets."),
        ("High-Powered Money (Monetary Base) consists of:", ["Currency held by the public + Cash reserves of banks with RBI", "Only demand deposits", "Only time deposits", "Foreign exchange only"], 0, "H = C + R."),
        ("To combat a deflationary gap (recession), RBI should:", ["Lower Repo Rate and buy securities in OMO", "Raise CRR and SLR", "Sell securities in OMO", "Increase Margin Requirements"], 0, "Expansionary monetary policy boosts liquidity and credit."),
        ("Which function of RBI makes it the 'Custodian of Foreign Exchange Reserves'?", ["Managing India's forex reserves and stabilizing external rupee value", "Printing Rs 1 coins", "Collecting GST", "Issuing commercial loans to households"], 0, "RBI holds gold and foreign currency reserves."),
        ("Who issues one-rupee notes and coins in India?", ["Ministry of Finance, Government of India", "Reserve Bank of India", "SBI", "NITI Aayog"], 0, "Ministry of Finance issues Rs 1 notes/coins; RBI issues all higher denominations."),
        ("Which function of money eliminates the 'double coincidence of wants' problem of barter?", ["Medium of Exchange", "Store of Value", "Standard of Deferred Payments", "Unit of Account"], 0, "Money acts as a universally accepted medium."),
        ("Money multiplier is inversely related to:", ["Legal Reserve Ratio (LRR)", "Initial Primary Deposit", "Demand for goods", "Nominal GDP"], 0, "Money Multiplier = 1 / LRR."),
    ]
    for q_t, opts, idx, sol in mb_concepts:
        qs.append(mcq(q_t, ECO_MB, opts, idx, sol, topic="Money and Banking"))

    # Money multiplier numericals (50) - 3 distinct phrasings so <= 17 per phrasing across 40 papers
    cc_idx = 0
    for lrr_pct in [5, 8, 10, 12.5, 16, 20, 25, 4, 2, 50]:
        mult = round(100 / lrr_pct, 2)
        if mult == int(mult):
            mult = int(mult)
        for dep in [500, 1000, 2000, 4000, 5000]:
            tot_cr = round(dep * mult)
            cc_prompts = [
                f"If the Legal Reserve Ratio (LRR) is {lrr_pct}% and commercial banks receive an initial primary deposit of Rs {dep} crore, what is the total credit creation?",
                f"With a primary cash deposit of Rs {dep} crore in the banking system and LRR fixed at {lrr_pct}%, compute total deposits generated.",
                f"Assuming Legal Reserve Ratio equals {lrr_pct}%, an initial bank deposit of Rs {dep} crore expands total money/credit supply to:",
            ]
            qs.append(mcq(
                cc_prompts[cc_idx % 3],
                ECO_MB,
                [f"Rs {tot_cr} cr", f"Rs {tot_cr // 2} cr", f"Rs {tot_cr * 2} cr", f"Rs {dep + lrr_pct} cr"],
                0,
                f"Money Multiplier = 1 / {lrr_pct}% = {mult}. Total Credit = {dep} × {mult} = Rs {tot_cr} cr.",
                topic="Credit Creation Numericals",
            ))
            cc_idx += 1

    # 3. Determination of Income and Employment (~75 MCQs)
    ie_concepts = [
        ("According to Keynes, equilibrium level of income and employment is determined where:", ["Aggregate Demand equals Aggregate Supply (AD = AS)", "APC equals APS", "MPC equals 0", "Government expenditure is zero"], 0, "Equilibrium occurs where Planned AD = Planned AS (or S = I)."),
        ("At the Break-Even point on the consumption curve:", ["Consumption equals Income (C = Y) and Saving is zero", "Saving equals Income", "APC = 0", "MPC = 1"], 0, "At C = Y, S = 0 and APC = 1."),
        ("Which relationship always holds true for APC and APS?", ["APC + APS = 1", "APC - APS = 1", "APC × APS = 1", "APC / APS = 1"], 0, "Since Y = C + S, dividing by Y gives APC + APS = 1."),
        ("Which relationship always holds true for MPC and MPS?", ["MPC + MPS = 1", "MPC - MPS = 1", "MPC × MPS = 1", "MPC + MPS = 0"], 0, "ΔY = ΔC + ΔS -> MPC + MPS = 1."),
        ("Can Average Propensity to Consume (APC) ever be greater than 1?", ["Yes, at low income levels when consumption exceeds income (dissaving)", "No, never", "Only when MPS = 1", "Only at full employment"], 0, "Due to autonomous consumption, C > Y at very low Y."),
        ("Can Marginal Propensity to Consume (MPC) exceed 1?", ["No, MPC always lies between 0 and 1", "Yes, during hyperinflation", "Yes, when APS is negative", "Always greater than 1"], 0, "Change in consumption cannot exceed change in income in standard Keynesian theory."),
        ("Deflationary Gap occurs when:", ["Aggregate Demand falls short of Aggregate Supply at full employment", "Aggregate Demand exceeds Aggregate Supply at full employment", "Imports exceed Exports", "Saving equals Investment"], 0, "Deficient demand creates an output/deflationary gap."),
        ("Inflationary Gap (Excess Demand) leads to:", ["Rise in general price level without increase in real output", "Involuntary unemployment", "Fall in nominal wages", "Deflation"], 0, "Output cannot expand beyond full employment, so prices rise."),
        ("Ex-ante Saving refers to:", ["Planned saving by households at different income levels", "Actual realized saving at year-end", "Government tax revenue", "Unplanned inventory buildup"], 0, "Ex-ante = planned; Ex-post = actual."),
        ("When Ex-ante Saving exceeds Ex-ante Investment (S > I), firms experience:", ["Unplanned accumulation of unsold inventories, leading them to cut output", "Unplanned depletion of inventories", "Immediate rise in prices", "Increase in employment"], 0, "Excess saving lowers AD, building up inventories."),
        ("Involuntary unemployment refers to a situation where:", ["Able-bodied people willing to work at the prevailing wage rate do not find work", "People choose leisure over work", "Workers voluntarily quit jobs", "Factories operate above 100% capacity"], 0, "Voluntary unemployment is excluded from full-employment deficit."),
        ("Which fiscal policy measure corrects Excess Demand (Inflationary Gap)?", ["Decrease government spending and increase taxes", "Increase government spending and cut taxes", "Lower Repo Rate", "Buy bonds in OMO"], 0, "Contractionary fiscal policy reduces AD."),
        ("Which fiscal policy measure corrects Deficient Demand (Deflationary Gap)?", ["Increase government spending and reduce taxes", "Raise CRR and Repo Rate", "Sell government securities", "Increase direct taxes"], 0, "Expansionary fiscal policy boosts AD."),
        ("Investment Multiplier (k) is expressed as:", ["1 / (1 - MPC) or 1 / MPS", "1 / MPC", "MPC / MPS", "1 - MPS"], 0, "k = 1 / MPS = 1 / (1 - MPC)."),
        ("If the entire additional income is saved (MPS = 1), the value of Investment Multiplier is:", ["1", "0", "Infinity", "10"], 0, "k = 1 / 1 = 1."),
    ]
    for q_t, opts, idx, sol in ie_concepts:
        qs.append(mcq(q_t, ECO_IE, opts, idx, sol, topic="Income and Employment"))

    # Multiplier & Consumption function numericals (60)
    for mpc in [0.5, 0.6, 0.75, 0.8, 0.9, 0.4, 0.25, 0.2]:
        mps = round(1 - mpc, 2)
        k = round(1 / mps, 2)
        if k == int(k):
            k = int(k)
        for d_inv in [100, 200, 300, 500, 1000]:
            d_y = round(k * d_inv)
            qs.append(mcq(
                f"If Marginal Propensity to Consume (MPC) is {mpc} and autonomous investment increases by Rs {d_inv} crore, calculate the total increase in National Income (ΔY).",
                ECO_IE,
                [f"Rs {d_y} cr", f"Rs {d_inv} cr", f"Rs {d_y + d_inv} cr", f"Rs {d_y + 250} cr"],
                0,
                f"Multiplier k = 1 / (1 - {mpc}) = {k}. ΔY = k × ΔI = {k} × {d_inv} = Rs {d_y} cr.",
                topic="Investment Multiplier",
            ))

    for c_bar in [50, 100, 150, 200]:
        for mpc in [0.6, 0.75, 0.8, 0.5, 0.9]:
            y_be = round(c_bar / (1 - mpc))
            qs.append(mcq(
                f"Given the consumption function C = {c_bar} + {mpc}Y, find the Break-Even level of Income (where C = Y).",
                ECO_IE,
                [f"Rs {y_be}", f"Rs {c_bar}", f"Rs {y_be * 2}", f"Rs {y_be + c_bar}"],
                0,
                f"At break-even, Y = {c_bar} + {mpc}Y => {round(1-mpc, 2)}Y = {c_bar} => Y = Rs {y_be}.",
                topic="Consumption Function",
            ))

    # 4. Government Budget and the Economy (~50 MCQs)
    gb_concepts = [
        ("Which of the following is a Capital Receipt in the Government Budget?", ["Disinvestment of shares in a Public Sector Undertaking", "Goods and Services Tax (GST)", "Interest received on loans", "Dividends from PSUs"], 0, "Disinvestment reduces government assets, hence a capital receipt."),
        ("Which of the following is a Revenue Expenditure?", ["Payment of salaries and pensions to government employees", "Construction of a national highway", "Repayment of World Bank loan", "Purchase of metro rail coaches"], 0, "Salaries/pensions neither create assets nor reduce liabilities."),
        ("Recovery of loans by the Central Government is classified as a:", ["Capital Receipt", "Revenue Receipt", "Revenue Expenditure", "Capital Expenditure"], 0, "Reduces financial assets of the government."),
        ("Borrowings by the government are treated as Capital Receipts because they:", ["Create a future repayment liability", "Create physical assets", "Are tax revenues", "Are recurring grants"], 0, "Capital receipts either create liabilities or reduce assets."),
        ("Which budget objective uses progressive taxation and subsidies to reduce inequality between rich and poor?", ["Redistribution of Income and Wealth", "Economic Stability", "Management of Public Enterprises", "Exchange Rate Pegging"], 0, "Taxing higher incomes and subsidizing essentials reduces inequality."),
        ("Fiscal Deficit equals:", ["Total Expenditure minus Total Receipts excluding borrowings", "Revenue Expenditure minus Revenue Receipts", "Primary Deficit minus Interest Payments", "Tax Revenue minus Subsidies"], 0, "Fiscal Deficit reflects total borrowing requirements."),
        ("Primary Deficit equals:", ["Fiscal Deficit minus Interest Payments", "Revenue Deficit minus Interest Payments", "Total Expenditure minus Tax Revenue", "Capital Expenditure minus Disinvestment"], 0, "Primary Deficit = Fiscal Deficit - Interest Payments."),
        ("Zero Primary Deficit implies that the government is borrowing ONLY to:", ["Pay interest on past accumulated loans", "Build new infrastructure", "Fund tax cuts", "Eliminate revenue surplus"], 0, "Fiscal Deficit = Interest Payments when Primary Deficit = 0."),
        ("A Direct Tax is one whose:", ["Impact and incidence fall on the same person (burden cannot be shifted)", "Burden is shifted to final consumers", "Rate is identical on all goods", "Collection is done only by states"], 0, "Income tax and corporate tax are direct taxes."),
        ("Goods and Services Tax (GST) is an example of:", ["Indirect Tax", "Direct Tax", "Capital Receipt", "Non-Tax Revenue"], 0, "Tax burden is shifted onto the buyer."),
    ]
    for q_t, opts, idx, sol in gb_concepts:
        qs.append(mcq(q_t, ECO_GB, opts, idx, sol, topic="Government Budget"))

    for idx, (rev_exp, rev_rec, cap_exp, non_debt_cap_rec, int_pay) in enumerate([
        (1200, 900, 600, 100, 250), (1500, 1100, 800, 200, 300), (2000, 1600, 900, 150, 400),
        (1800, 1300, 700, 100, 350), (2500, 2000, 1000, 250, 450), (1400, 1000, 500, 100, 200),
        (3000, 2400, 1200, 300, 500), (2200, 1700, 800, 150, 380), (1600, 1250, 650, 150, 220),
        (2800, 2100, 1100, 200, 550),
    ]):
        rev_def = rev_exp - rev_rec
        fisc_def = (rev_exp + cap_exp) - (rev_rec + non_debt_cap_rec)
        prim_def = fisc_def - int_pay
        qs.append(mcq(
            f"Budget data (Rs cr): Revenue Exp = {rev_exp}, Revenue Receipts = {rev_rec}, Capital Exp = {cap_exp}, Non-debt Capital Receipts = {non_debt_cap_rec}. Calculate Fiscal Deficit.",
            ECO_GB,
            [f"Rs {fisc_def} cr", f"Rs {rev_def} cr", f"Rs {prim_def} cr", f"Rs {fisc_def + non_debt_cap_rec} cr"],
            0,
            f"Fiscal Deficit = ({rev_exp} + {cap_exp}) - ({rev_rec} + {non_debt_cap_rec}) = Rs {fisc_def} cr.",
            topic="Budget Deficits",
        ))
        qs.append(mcq(
            f"If Fiscal Deficit is Rs {fisc_def} crore and Interest Payments are Rs {int_pay} crore, what is the Primary Deficit?",
            ECO_GB,
            [f"Rs {prim_def} cr", f"Rs {fisc_def + int_pay} cr", f"Rs {fisc_def} cr", f"Rs {prim_def + 150} cr"],
            0,
            f"Primary Deficit = Fiscal Deficit - Interest Payments = {fisc_def} - {int_pay} = Rs {prim_def} cr.",
            topic="Budget Deficits",
        ))

    # 5. Balance of Payments (~45 MCQs)
    bop_concepts = [
        ("Export and import of physical merchandise (goods) are recorded in the:", ["Balance of Trade (Visible Trade)", "Capital Account", "Official Reserves Account", "Unilateral Transfers"], 0, "Balance of Trade covers visible goods only."),
        ("Export of IT software services by Indian firms is recorded on the:", ["Credit side of Current Account", "Debit side of Current Account", "Credit side of Capital Account", "Debit side of Capital Account"], 0, "Services (invisibles) earning forex are Current Account credits."),
        ("Foreign Direct Investment (FDI) by a multinational into an Indian factory is recorded in the:", ["Credit side of Capital Account", "Debit side of Current Account", "Visible Trade Account", "Unilateral Transfers"], 0, "FDI alters asset/liability position, hence Capital Account credit."),
        ("Remittances sent home by Indian workers abroad are classified under:", ["Current Account (Unilateral Transfers - Credit)", "Capital Account", "Visible Exports", "Errors and Omissions"], 0, "Unrequited transfers are Current Account items."),
        ("Transactions undertaken purely for profit motive, independent of BoP equilibrium, are called:", ["Autonomous Transactions (Above the line)", "Accommodating Transactions (Below the line)", "Official Reserve Transfers", "Managed Float"], 0, "Autonomous items cause BoP surplus or deficit."),
        ("Transactions undertaken by the Central Bank solely to bridge a BoP deficit or absorb a surplus are:", ["Accommodating Transactions (Below the line)", "Autonomous Transactions", "Visible Trade", "Portfolio Investments"], 0, "Accommodating items restore accounting balance."),
        ("Under a Flexible Exchange Rate system, the exchange rate is determined by:", ["Market forces of demand and supply of foreign exchange", "Central Bank decree alone", "World Trade Organization", "Gold parity only"], 0, "Floating exchange rate adjusts freely to demand & supply."),
        ("When the domestic currency (INR) loses value against USD due to market forces (e.g., Rs 80 to Rs 84/USD), it is called:", ["Currency Depreciation", "Currency Appreciation", "Currency Devaluation", "Currency Revaluation"], 0, "Market-driven fall in value = Depreciation; govt/RBI-driven = Devaluation."),
        ("Depreciation of the Indian Rupee generally makes Indian exports:", ["Cheaper for foreign buyers, tending to boost exports", "More expensive for foreign buyers", "Unchanged in foreign price", "Illegal"], 0, "Each dollar buys more rupees, making Indian goods cheaper abroad."),
        ("Managed Floating Exchange Rate system is a hybrid of:", ["Flexible exchange rate with selective Central Bank intervention", "Pure Gold Standard", "Complete barter", "Fixed peg with zero fluctuation"], 0, "Market determines rate while RBI intervenes to curb extreme volatility."),
    ]
    for q_t, opts, idx, sol in bop_concepts:
        qs.append(mcq(q_t, ECO_BOP, opts, idx, sol, topic="Balance of Payments"))

    for idx, (exp_g, imp_g, net_inv) in enumerate([
        (450, 600, 120), (700, 850, 200), (520, 480, 90), (800, 950, 100), (600, 750, 180),
        (900, 1100, 150), (400, 520, 80), (750, 700, 110), (850, 1000, 220), (650, 800, 130),
        (550, 620, 140), (950, 1050, 160), (480, 560, 100), (720, 820, 150), (680, 600, 90),
    ]):
        bot = exp_g - imp_g
        cab = bot + net_inv
        qs.append(mcq(
            f"Given Exports of Goods = Rs {exp_g} cr, Imports of Goods = Rs {imp_g} cr, and Net Invisibles = Rs {net_inv} cr, calculate the Current Account Balance.",
            ECO_BOP,
            [f"Rs {cab} cr", f"Rs {bot} cr", f"Rs {cab + 100} cr", f"Rs {exp_g + imp_g} cr"],
            0,
            f"BoT = {exp_g} - {imp_g} = {bot} cr. Current Account Balance = {bot} + {net_inv} = Rs {cab} cr.",
            topic="BoP Numericals",
        ))

    return qs
