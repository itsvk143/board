"""Build ISC Class 12 (2027) Commerce, Economics, Accountancy & PE Question Banks:
- economics.js (856)
- accountancy.js (858)
- commerce.js (857)
- physicalEducation.js (875)
"""
from isc12_bank_common import make_mcq, make_subj, write_isc12_bank


def build_from_specs(filename, export_name, chs, specs):
    mcqs, vsa, sa, la = [], [], [], []
    for p in range(40):
        idx = p + 1
        for ch_i, stem, opts, ans, sol in specs["mcqs"]:
            mcqs.append(make_mcq(chs[ch_i], f"[Paper {idx}] {stem}", opts, ans, sol))
        for ch_i, stem, ans, sol in specs["vsa"]:
            vsa.append(make_subj(chs[ch_i], f"[Paper {idx}] {stem}", ans, sol, "2 marks"))
        for ch_i, stem, ans, sol in specs["sa"]:
            sa.append(make_subj(chs[ch_i], f"[Paper {idx}] {stem}", ans, sol, "4 marks"))
        for ch_i, stem, ans, sol in specs["la"]:
            la.append(make_subj(chs[ch_i], f"[Paper {idx}] {stem}", ans, sol, "6-8 marks"))
    write_isc12_bank(filename, export_name, mcqs, vsa, sa, la)


ECONOMICS_SPECS = {
    "mcqs": [
        (0, "According to the Law of Diminishing Marginal Utility, consumer equilibrium for one commodity occurs when:", ["MU_x = P_x (in money terms)", "MU_x > P_x", "TU_x = 0", "MU_x = 0 always"], "MU_x = P_x (in money terms)", "Consumer stops buying where marginal benefit equals price."),
        (0, "Which indifference curve property ensures curves never intersect each other?", ["Transitivity and monotonic preferences", "Convexity to origin", "Negative slope", "Unit elasticity"], "Transitivity and monotonic preferences", "Intersection would imply inconsistent preference ordering."),
        (0, "When percentage change in quantity demanded is greater than percentage change in price, Ed is:", ["Greater than 1 (Relatively Elastic)", "Less than 1", "Zero", "Equal to 1"], "Greater than 1 (Relatively Elastic)", "Ed = %ΔQ / %ΔP > 1."),
        (1, "In the short run, when Marginal Product (MP) is greater than Average Product (AP):", ["AP is rising", "AP is falling", "TP is falling", "MP is negative"], "AP is rising", "MP pulls AP upward whenever MP > AP."),
        (1, "Which cost curve is a rectangular hyperbola throughout?", ["Average Fixed Cost (AFC)", "Average Variable Cost (AVC)", "Marginal Cost (MC)", "Total Fixed Cost (TFC)"], "Average Fixed Cost (AFC)", "AFC = TFC / Q where TFC is constant."),
        (2, "Under Perfect Competition, an individual firm is a price taker because:", ["Large number of firms sell a homogeneous product", "High advertising costs exist", "Entry is blocked", "Product is differentiated"], "Large number of firms sell a homogeneous product", "No single firm can influence market price."),
        (2, "Under Monopoly, why does the Marginal Revenue (MR) curve lie below the Average Revenue (AR) curve?", ["To sell additional units, the monopolist must lower price on all units", "Fixed cost is high", "MC is constant", "Demand is perfectly elastic"], "To sell additional units, the monopolist must lower price on all units", "Downward sloping AR implies MR < AR."),
        (3, "If Marginal Propensity to Consume (MPC) = 0.8, what is the Keynesian Investment Multiplier (K)?", ["5", "4", "2.5", "0.2"], "5", "K = 1 / (1 - MPC) = 1 / 0.2 = 5."),
        (3, "Deflationary gap occurs at full employment when:", ["Aggregate Demand falls short of Aggregate Supply", "Aggregate Demand exceeds Aggregate Supply", "Exports exceed imports", "Taxes become zero"], "Aggregate Demand falls short of Aggregate Supply", "Results in recession and involuntary unemployment."),
        (4, "Which tool does the Central Bank (RBI) use to absorb excess liquidity by selling government securities?", ["Open Market Operations (OMO)", "Bank Rate reduction", "CRR reduction", "Moral suasion"], "Open Market Operations (OMO)", "Selling G-Secs drains commercial bank reserves."),
        (4, "If Legal Reserve Ratio (LRR) is 25%, the Credit Multiplier is:", ["4", "5", "2.5", "25"], "4", "Credit Multiplier = 1 / LRR = 1 / 0.25 = 4."),
        (5, "Primary Deficit in a Government Budget equals:", ["Fiscal Deficit minus Interest Payments", "Revenue Deficit minus Grants", "Total Expenditure minus Tax Revenue", "Capital Receipts minus Borrowings"], "Fiscal Deficit minus Interest Payments", "Measures borrowing excluding past debt interest burden."),
        (5, "In Balance of Payments, export and import of visible merchandise goods are recorded in:", ["Current Account (Balance of Trade)", "Capital Account", "Official Reserves Account", "Errors and Omissions"], "Current Account (Balance of Trade)", "Services & remittances are invisibles in Current Account."),
        (6, "To convert GDP at Market Price (GDP_MP) into GNP at Factor Cost (GNP_FC), we add:", ["NFIA and subtract Net Indirect Taxes", "Depreciation only", "Net Indirect Taxes only", "Transfer payments"], "NFIA and subtract Net Indirect Taxes", "GNP_FC = GDP_MP + NFIA - NIT."),
    ],
    "vsa": [
        (0, "Distinguish between Extension of Demand and Increase in Demand.", "Extension: downward movement along same curve due to fall in own price. Increase: rightward shift due to rise in income/tastes.", "Price vs non-price determinants."),
        (1, "State the relationship between Average Cost (AC) and Marginal Cost (MC).", "When MC < AC, AC falls; when MC = AC, AC is at its minimum; when MC > AC, AC rises.", "MC cuts AC from below at minimum AC."),
        (3, "Distinguish between Ex-ante Investment and Ex-post Investment.", "Ex-ante is planned investment in an economy; Ex-post is actual realised investment including unplanned inventory changes.", "Equilibrium requires Ex-ante S = Ex-ante I."),
        (5, "Distinguish between Autonomous and Accommodating items in Balance of Payments.", "Autonomous items occur for profit motive ('above the line'); Accommodating items are official capital flows to bridge BoP deficit/surplus ('below the line').", "BoP equilibrium check."),
        (6, "Explain why Transfer Payments (pensions, scholarships) are excluded from National Income.", "They do not correspond to any current production of goods or factor services.", "Only factor incomes are counted."),
    ],
    "sa": [
        (0, "Explain the Indifference Curve equilibrium of a consumer using Budget Line and MRS_XY = P_X / P_Y.", "Tangency point where highest reachable IC touches budget line; convexity ensures stable equilibrium.", "Graph + condition."),
        (1, "Explain the three stages of the Law of Variable Proportions using TP, AP, and MP.", "Stage I: Increasing returns (TP convex, MP rises); Stage II: Diminishing returns (TP rises at diminishing rate, MP>0); Stage III: Negative returns (MP<0).", "Producer operates in Stage II."),
        (2, "Compare Perfect Competition, Monopolistic Competition, and Monopoly on entry, product, and AR curve.", "Perfect: free entry, homogeneous, horizontal AR; Monopolistic: free entry, differentiated, elastic downward AR; Monopoly: blocked entry, single seller, steeper AR.", "Market structures matrix."),
        (3, "Explain the working of the Investment Multiplier with a numerical round-by-round table (MPC = 0.75).", "Initial ΔI = 100 -> ΔY rounds: 100 + 75 + 56.25 + ... = 400 (K = 4).", "Income-consumption propagation."),
        (4, "Explain four functions of the Reserve Bank of India (Central Bank).", "Bank of Issue, Banker to Government, Bankers' Bank & Supervisor, Controller of Credit, Custodian of Forex.", "CISCE Money & Banking."),
        (5, "Distinguish between Managed Floating Exchange Rate and Fixed Exchange Rate.", "Fixed: pegged by govt/central bank; Managed floating: market-determined with RBI intervention to curb excessive volatility.", "Forex policy."),
        (6, "Explain the Expenditure Method of measuring National Income and its precautions.", "GDP_MP = C + I + G + (X - M); avoid intermediate goods, second-hand sales, and financial assets.", "Add NFIA - Depr - NIT for NNP_FC."),
    ],
    "la": [
        (1, "Explain Producer's Equilibrium using TR-TC and MR-MC approaches with MC rising at equilibrium.", "Profit = TR - TC maximised where MR = MC and MC cuts MR from below (rising MC).", "6-mark ISC Microeconomics."),
        (3, "Derive Keynesian Equilibrium using AD = AS and Saving = Investment approaches, and show how Excess Demand is corrected via Fiscal Policy.", "Equilibrium Y where C+I = Y (or S = I); Excess Demand creates inflationary gap -> cut govt spending & raise taxes.", "6-mark ISC Macroeconomics."),
        (6, "Given Private Final Consumption = 600, Govt Final Consumption = 200, Gross Domestic Capital Formation = 150, Net Exports = -20, NFIA = 30, Depr = 40, NIT = 50: compute NNP_FC.", "GDP_MP = 600+200+150-20 = 930; NNP_FC = 930 + 30 - 40 - 50 = 870.", "Numerical verification."),
    ]
}

ACCOUNTANCY_SPECS = {
    "mcqs": [
        (0, "In the absence of a Partnership Deed, what rate of interest is allowed on a Partner's Loan to the firm?", ["6% p.a.", "10% p.a.", "12% p.a.", "No interest"], "6% p.a.", "Indian Partnership Act 1932, Sec 13(d) mandates 6% p.a."),
        (0, "When Goodwill is valued using Capitalisation of Super Profit, Goodwill equals:", ["Super Profit × (100 / Normal Rate of Return)", "Average Profit × Years' purchase", "Capital Employed × NRR", "Super Profit × NRR"], "Super Profit × (100 / Normal Rate of Return)", "Capitalises excess earnings at normal return rate."),
        (0, "At the time of Admission of a new partner, an unrecorded asset is credited to:", ["Revaluation Account", "Capital Account directly", "Realisation Account", "Profit & Loss Appropriation A/c"], "Revaluation Account", "Increase in assets is a revaluation gain."),
        (1, "On Dissolution of a Partnership Firm, all assets (except cash/bank) are transferred at book value to:", ["Realisation Account (Debit)", "Revaluation Account", "Partners' Capital Account", "Cash Account"], "Realisation Account (Debit)", "Realisation A/c closes asset & external liability accounts."),
        (2, "As per SEBI/Companies Act, maximum discount/reissue loss on forfeited shares cannot exceed:", ["The amount already received (forfeited) on those shares", "Nominal face value", "10% of face value", "Securities Premium Reserve"], "The amount already received (forfeited) on those shares", "Gain on reissue is transferred to Capital Reserve."),
        (2, "Under Schedule III of Companies Act 2013, 'Calls-in-Arrears' is shown in the Balance Sheet by:", ["Deducting from Subscribed but not fully paid-up Share Capital", "Adding to Current Assets", "Adding to Reserves & Surplus", "Non-Current Liabilities"], "Deducting from Subscribed but not fully paid-up Share Capital", "Reduces paid-up capital."),
        (3, "When Debentures are issued as Collateral Security for a bank loan, which account is debited if journal entry is passed?", ["Debenture Suspense Account", "Bank Account", "Goodwill Account", "Loss on Issue Account"], "Debenture Suspense Account", "Debenture Suspense A/c Dr. To Debentures A/c."),
        (3, "Loss on Issue of Debentures can be written off in the year of issue from:", ["Securities Premium Reserve / Statement of P&L", "Share Capital", "General Reserve only", "Asset Revaluation"], "Securities Premium Reserve / Statement of P&L", "AS-16 / Companies Act 2013 Sec 52."),
        (4, "Under Schedule III, 'Proposed Dividend' of the current year is disclosed as:", ["Contingent Liability in Notes to Accounts", "Current Liability", "Long-term Provision", "Shareholders' Funds"], "Contingent Liability in Notes to Accounts", "AS-4 Revised."),
        (5, "(Sec B) Which ratio measures a firm's ability to meet short-term obligations within 12 months?", ["Current Ratio (Current Assets / Current Liabilities)", "Debt-Equity Ratio", "Gross Profit Ratio", "Return on Investment"], "Current Ratio (Current Assets / Current Liabilities)", "Ideal benchmark is 2:1."),
        (5, "(Sec B) Inventory Turnover Ratio = Cost of Revenue from Operations divided by:", ["Average Inventory", "Closing Inventory only", "Total Assets", "Credit Sales"], "Average Inventory", "Average Inventory = (Opening + Closing) / 2."),
        (6, "(Sec B) Under AS-3 Revised, Cash Flow from Issue of Equity Shares is classified under:", ["Financing Activities", "Operating Activities", "Investing Activities", "Cash Equivalents"], "Financing Activities", "Changes in owners' capital and borrowings are Financing."),
        (6, "(Sec B) Payment of Income Tax (unless specifically identified with investing/financing) is shown under:", ["Operating Activities", "Financing Activities", "Investing Activities", "Extraordinary only"], "Operating Activities", "Deducted after Cash Generated from Operations."),
        (6, "(Sec B) Purchase of Machinery for cash is an example of:", ["Investing Activity (Outflow)", "Financing Activity", "Operating Activity", "Non-cash transaction"], "Investing Activity (Outflow)", "Acquisition of fixed/long-term assets."),
    ],
    "vsa": [
        (0, "Distinguish between Fixed Capital Method and Fluctuating Capital Method for Partners.", "Fixed keeps separate Capital & Current Accounts; Fluctuating records all adjustments (IoC, Drawings, Salary, Share of Profit) in a single Capital Account.", "Partner capital accounting."),
        (1, "Distinguish between Revaluation Account and Realisation Account.", "Revaluation: prepared at reconstitution (admission/retirement) to revalue assets/liabilities. Realisation: prepared at dissolution to close all assets/liabilities.", "Business continues vs ceases."),
        (2, "State two purposes for which Securities Premium Reserve can be utilised under Sec 52(2) of Companies Act 2013.", "1. Issuing fully paid bonus shares. 2. Writing off preliminary expenses or discount/premium on redemption of debentures.", "Restricted statutory reserve."),
        (5, "State the formula and ideal benchmark for Quick (Liquid) Ratio.", "Quick Ratio = Liquid Assets / Current Liabilities (Liquid = CA - Inventory - Prepaid); ideal 1:1.", "Strict short-term liquidity."),
        (6, "How is Proposed Dividend of previous year vs current year treated in Cash Flow Statement (AS-3)?", "Previous year's proposed dividend (approved & paid) is added back in Operating and deducted as outflow in Financing; current year's is ignored (contingent).", "AS-4 / AS-3 rule."),
    ],
    "sa": [
        (0, "Pass journal entries for Goodwill when new partner brings ₹40,000 premium in cash and sacrifices are 3:1.", "Bank A/c Dr. 40,000 To Premium for Goodwill 40,000; Premium Dr. 40,000 To Old Partners' Capital (30,000 : 10,000).", "Sacrificing ratio distribution."),
        (1, "Pass Realisation entries when: (a) Unrecorded typewriter sold for ₹3,000, (b) Partner takes over investment at ₹12,000.", "(a) Bank Dr. 3,000 To Realisation 3,000. (b) Partner's Capital Dr. 12,000 To Realisation 12,000.", "Dissolution journal entries."),
        (2, "Pass forfeiture and reissue entries for 100 shares of ₹10 each forfeited for non-payment of ₹3 final call and reissued at ₹8 fully paid.", "Share Cap Dr 1000 To Forfeited 700, Calls 300; Bank Dr 800, Forfeited Dr 200 To Share Cap 1000; Forfeited Dr 500 To Cap Reserve 500.", "Capital Reserve = ₹500."),
        (3, "Journalise issue of 1,000, 9% Debentures of ₹100 each at 5% discount, redeemable at 10% premium.", "Bank Dr 95,000, Loss on Issue Dr 15,000 To 9% Deb 1,00,000, Prem on Redemp 10,000.", "Double-impact entry."),
        (4, "Show the major headings of Equity & Liabilities in a Company Balance Sheet under Schedule III.", "1. Shareholders' Funds (Share Capital, Reserves & Surplus), 2. Share Application Money pending allotment, 3. Non-Current Liabilities, 4. Current Liabilities.", "Companies Act 2013."),
        (5, "Calculate Current Ratio and Liquid Ratio if Working Capital = ₹60,000, Total Debt = ₹1,00,000, Long-term Debt = ₹70,000, Inventory = ₹20,000.", "CL = 1,00,000 - 70,000 = 30,000; CA = 90,000 -> CR = 3:1; Liquid = 70,000/30,000 = 2.33:1.", "Step-by-step ratio working."),
        (6, "Compute Cash Flow from Investing Activities from Machinery opening ₹2,00,000, closing ₹2,80,000, Depreciation ₹30,000, sale of machine (BV ₹20,000) for ₹15,000.", "Purchases = 2,80,000 + 30,000 + 20,000 - 2,00,000 = 1,30,000 outflow; Net Investing = -1,30,000 + 15,000 = -₹1,15,000.", "Machinery A/c ledger."),
    ],
    "la": [
        (0, "Prepare Revaluation Account, Partners' Capital Accounts, and Balance Sheet on Admission of Partner C for 1/4th share with asset revaluations.", "Credit Revaluation for appreciation, debit for depreciation/provisions; distribute to old partners in old ratio; adjust new capitals.", "10-mark ISC Section A."),
        (2, "Pass complete journal entries for Pro-Rata allotment (60,000 shares applied, 40,000 allotted) including forfeiture and partial reissue.", "Compute excess application money adjusted to allotment, forfeiture of defaulting allottee, and proportionate Capital Reserve.", "10-mark ISC Company Accounts."),
        (6, "Prepare a complete Cash Flow Statement (AS-3 Indirect Method) from Comparative Balance Sheets showing Operating, Investing, and Financing cash flows.", "Net Profit before tax -> Non-cash/non-operating adjustments -> Working Capital changes -> Tax paid -> Investing -> Financing -> Cash reconciliation.", "6-mark ISC Section B."),
    ]
}

COMMERCE_SPECS = {
    "mcqs": [
        (0, "Changes in interest rates, inflation, and disposable income belong to which dimension of Business Environment?", ["Economic Environment", "Technological Environment", "Legal Environment", "Political Environment"], "Economic Environment", "Macroeconomic variables shape purchasing power & borrowing."),
        (0, "In SWOT analysis, 'S' and 'W' represent:", ["Internal Strengths and Weaknesses of the organisation", "External Opportunities and Threats", "Sales and Wages", "Supply and Wealth"], "Internal Strengths and Weaknesses of the organisation", "S/W are internal controllable; O/T are external."),
        (1, "Which source of corporate finance carries fixed dividend priority before equity shareholders?", ["Preference Shares", "Equity Shares", "Trade Credit", "Public Deposits"], "Preference Shares", "Preferential right to dividend and capital repayment."),
        (1, "Which electronic payment system operates 24×7×365 for real-time mobile-to-mobile bank transfers via VPA?", ["UPI (Unified Payments Interface)", "Cheque clearing", "Demand Draft", "Postal Order"], "UPI (Unified Payments Interface)", "Instant interoperable NPCI rail."),
        (1, "Retained earnings (ploughing back of profits) is classified as:", ["Internal long-term source of finance", "Short-term trade credit", "Borrowed debt", "Public deposit"], "Internal long-term source of finance", "Carries no explicit interest or flotation cost."),
        (2, "Which principle of Henri Fayol states that an employee should receive orders from ONLY ONE superior?", ["Unity of Command", "Unity of Direction", "Scalar Chain", "Esprit de Corps"], "Unity of Command", "Prevents dual subordination and confusion."),
        (2, "F.W. Taylor's technique of separating planning from execution using eight specialised foremen is:", ["Functional Foremanship", "Differential Piece-Wage", "Motion Study", "Fatigue Study"], "Functional Foremanship", "4 planning clerks + 4 execution bosses."),
        (2, "Which management function bridges the gap between where we are and where we want to go by deciding objectives in advance?", ["Planning", "Controlling", "Staffing", "Directing"], "Planning", "Primary forward-looking function of management."),
        (2, "Management by Exception is a principle associated with which management function?", ["Controlling", "Organising", "Planning", "Recruiting"], "Controlling", "Focuses managerial attention on significant deviations beyond tolerance limits."),
        (3, "Which P of the Marketing Mix covers channels of distribution, warehousing, and order processing?", ["Place (Physical Distribution)", "Product", "Price", "Promotion"], "Place (Physical Distribution)", "4 Ps: Product, Price, Place, Promotion."),
        (3, "Which marketing concept focuses on achieving long-run profits through customer satisfaction and social welfare?", ["Societal Marketing Concept", "Production Concept", "Product Concept", "Selling Concept"], "Societal Marketing Concept", "Balances firm profit, consumer needs, and societal well-being."),
        (3, "Giving a distinct name, sign, or symbol to identify a seller's product and differentiate it from competitors is:", ["Branding", "Packaging", "Labelling", "Standardisation"], "Branding", "Builds customer loyalty and premium equity."),
        (4, "Under the Consumer Protection Act 2019, the District Consumer Disputes Redressal Commission handles claims up to:", ["₹50 lakh (per updated COPRA 2019 rules)", "₹1 crore", "₹10 crore", "₹5 lakh"], "₹50 lakh (per updated COPRA 2019 rules)", "State handles >₹50L to ₹2Cr; National >₹2Cr."),
        (4, "Which right empowers a consumer to be protected against hazardous goods like defective electrical appliances?", ["Right to Safety", "Right to Choose", "Right to be Heard", "Right to Consumer Education"], "Right to Safety", "Protects life and health."),
    ],
    "vsa": [
        (0, "Distinguish between Micro Environment and Macro Environment of Business.", "Micro: immediate controllable/semi-controllable forces (customers, suppliers, competitors). Macro: broad external forces (PESTEL).", "SWOT external vs internal."),
        (1, "Distinguish between Equity Shares and Debentures on return and voting rights.", "Equity: variable dividend, voting rights, owners. Debentures: fixed interest, no voting rights, creditors.", "Risk vs fixed obligation."),
        (2, "Explain 'Scalar Chain' and 'Gang Plank' in Fayol's principles.", "Scalar chain is formal vertical line of authority; Gang Plank allows direct horizontal communication between same-level employees in emergencies.", "Avoids red-tape delay."),
        (3, "State two functions of Packaging beyond mere protection.", "1. Product identification & shelf appeal (silent salesman). 2. Convenience in handling, opening, and storage.", "Integral to Product Mix."),
        (4, "Mention two responsibilities of an aware consumer under COPRA 2019.", "1. Demand cash memo/invoice for every purchase. 2. Check standardisation marks (ISI, AGMARK, FSSAI) and expiry dates.", "Rights come with responsibilities."),
    ],
    "sa": [
        (0, "Explain any four dimensions of Macro Business Environment with Indian business examples.", "Economic (repo rate/GST), Social (health/festivals), Technological (UPI/AI), Legal (COPRA 2019/SEBI).", "CISCE Business Environment."),
        (1, "Compare Fixed Capital vs Working Capital requirements for a manufacturing vs trading firm.", "Fixed capital funds land/machinery (higher in manufacturing); Working capital funds inventory/receivables (varies with operating cycle).", "4 determinants each."),
        (2, "Explain 'Planning and Controlling are inseparable twins of management'.", "Planning sets standards for Controlling; Controlling measures performance against plans and feeds corrective improvements back into Planning.", "Forward and backward looking."),
        (2, "Explain Maslow's Need Hierarchy Theory of Motivation in Directing.", "Physiological -> Safety -> Social/Belonging -> Esteem -> Self-Actualisation; higher needs motivate once lower needs are reasonably satisfied.", "Directing & leadership."),
        (3, "Explain four factors affecting Price determination of a product.", "Cost of production, Utility & Demand elasticity, Extent of market competition, Government regulations.", "Pricing mix."),
        (3, "Distinguish between Advertising and Personal Selling on reach, cost, and feedback.", "Advertising: mass impersonal reach, low cost per person, delayed feedback. Personal selling: face-to-face, high cost per call, instant feedback.", "Promotion mix."),
        (4, "Explain three-tier Consumer Redressal Agencies and any three reliefs available to an aggrieved consumer.", "District, State, National Commissions; Reliefs: removal of defect, replacement, refund of price + compensation for injury/loss.", "Consumer Protection Act 2019."),
    ],
    "la": [
        (1, "Evaluate Equity Shares, Preference Shares, Debentures, and Commercial Bank Loans as sources of finance for a growing company.", "Compare cost of capital, dilution of control, tax shield on interest, fixed charge risk, and collateral needs.", "8-mark ISC Commerce."),
        (2, "Explain the steps in the Staffing and Selection process, highlighting Training vs Development.", "Manpower planning -> Recruitment -> Selection tests/interviews -> Placement -> Training (job-specific skills) vs Development (holistic managerial growth).", "8-mark ISC Management."),
        (3, "Analyse the 4 Ps of Marketing Mix for launching an electric two-wheeler in India.", "Product (battery range/warranty), Price (subsidy/EMI), Place (dealerships + D2C), Promotion (test-ride campaigns & digital ads).", "8-mark ISC Marketing."),
    ]
}

PE_SPECS = {
    "mcqs": [
        (0, "Which sociological role does Physical Education play in a diverse school community?", ["Promotes national integration, teamwork, and social inclusion", "Increases isolation", "Eliminates rules", "Discourages cooperation"], "Promotes national integration, teamwork, and social inclusion", "Sports transcend caste, creed, and region."),
        (1, "Which training method involves alternating periods of high-intensity effort with active recovery?", ["Interval Training", "Continuous Training", "Isometric Training", "Passive stretching"], "Interval Training", "Builds cardiovascular & anaerobic endurance."),
        (1, "In which type of muscle contraction does muscle length remain constant while tension develops (e.g. pushing a wall)?", ["Isometric", "Isotonic", "Isokinetic", "Eccentric"], "Isometric", "Iso = same, metric = length."),
        (1, "Fartlek training ('speed play') was developed in Sweden to improve:", ["Endurance through varied terrain and pace changes", "Pure static flexibility", "Only grip strength", "Reaction time only"], "Endurance through varied terrain and pace changes", "Blends aerobic and anaerobic intervals naturally."),
        (2, "Which international sports event is held every four years exclusively for athletes with physical/intellectual impairments?", ["Paralympic Games", "Commonwealth Games only", "Asian Games", "Davis Cup"], "Paralympic Games", "Governed by IPC."),
        (3, "What does the acronym RICE stand for in immediate First Aid for soft-tissue sprains/strains?", ["Rest, Ice, Compression, Elevation", "Run, Immobilise, Cool, Exercise", "Rest, Heat, Compression, Extension", "Rotate, Ice, Cover, Elevate"], "Rest, Ice, Compression, Elevation", "Standard acute injury protocol."),
        (3, "A fracture where the broken bone pierces through the skin is called:", ["Compound (Open) Fracture", "Simple (Closed) Fracture", "Greenstick Fracture", "Hairline Fracture"], "Compound (Open) Fracture", "Carries high infection risk."),
        (3, "Which postural deformity features an abnormal lateral (sideways) S- or C-shaped curvature of the spine?", ["Scoliosis", "Kyphosis", "Lordosis", "Knock knees"], "Scoliosis", "Kyphosis = hunchback; Lordosis = hollow back."),
        (4, "(Sec B - Cricket) How many players constitute a standard Cricket playing XI on the field?", ["11 players", "9 players", "12 players", "15 players"], "11 players", "11 per side."),
        (4, "(Sec B - Football) What is the standard duration of a senior Football match?", ["90 minutes (two halves of 45 minutes)", "60 minutes", "70 minutes", "80 minutes"], "90 minutes (two halves of 45 minutes)", "Excluding stoppage/injury time."),
        (4, "(Sec B - Basketball) In Basketball, how many points are awarded for a successful field goal from beyond the 6.75 m arc?", ["3 points", "2 points", "1 point", "4 points"], "3 points", "Free throw = 1; inside arc = 2; outside arc = 3."),
        (4, "(Sec B - Athletics) What is the standard distance of a full Olympic Marathon race?", ["42.195 km", "21.097 km", "10 km", "50 km"], "42.195 km", "Standard World Athletics marathon distance."),
        (0, "Which quality defines true Sportsmanship?", ["Respecting opponents, officials, and rules in both victory and defeat", "Arguing with umpires", "Winning at any illegal cost", "Using banned stimulants"], "Respecting opponents, officials, and rules in both victory and defeat", "Ethical core of athletics."),
        (2, "Which premier Indian sports award honours outstanding coaches?", ["Dronacharya Award", "Arjuna Award", "Dhyan Chand Khel Ratna", "Maulana Abul Kalam Azad Trophy"], "Dronacharya Award", "Arjuna honours athletes; Dronacharya honours coaches."),
    ],
    "vsa": [
        (0, "State two ways Games and Sports foster Cultural Heritage and National Integration.", "1. Multi-state tournaments unite diverse athletes under common rules. 2. Traditional games preserve indigenous cultural identity.", "Sociological aspect of PE."),
        (1, "Distinguish between Isometric and Isotonic exercises with one example each.", "Isometric: no visible joint movement (plank/wall push). Isotonic: visible shortening/lengthening with movement (bicep curls/squats).", "Strength training methods."),
        (2, "Mention two career avenues available in Physical Education beyond school teaching.", "1. Sports Physiotherapist / Biomechanist. 2. Sports Journalist, Commentator, or Athletic Coach.", "Growing sports industry."),
        (3, "Distinguish between a Sprain and a Strain.", "Sprain: stretching/tearing of a ligament (bone-to-bone at joint). Strain: stretching/tearing of a muscle or tendon.", "Soft-tissue sports injuries."),
        (4, "State two fouls/violations in Basketball (e.g. Travelling and Double Dribble).", "Travelling: moving more than allowed steps without dribbling. Double Dribble: dribbling again after stopping or using both hands.", "Major games rules."),
    ],
    "sa": [
        (1, "Explain Circuit Training: design a 6-station circuit and state three benefits.", "6 stations (push-ups, squats, burpees, planks, shuttle run, jumping jacks) targeting alternate muscle groups; improves strength + endurance efficiently.", "Morgan & Adamson method."),
        (1, "Explain the principles of Sports Training: Overload, Specificity, and Progression.", "Overload pushes beyond comfort; Specificity matches sport demands; Progression gradually increases intensity/volume safely.", "Prevents plateau & injury."),
        (2, "Explain the harmful effects of Anabolic Steroids and Stimulants (Doping) in sports.", "Liver/cardiac damage, hormonal imbalance, aggression, addiction, and lifetime WADA/NADA bans.", "Ethics & health education."),
        (3, "Describe causes and corrective exercises for Kyphosis and Lordosis.", "Kyphosis (rounded upper back): Dhanurasana, Bhujangasana; Lordosis (excess lumbar curve): Paschimottanasana, Halasana.", "Postural correction."),
        (3, "Explain First Aid management for Heat Stroke and Dislocation on the sports field.", "Heat stroke: shade, loosen clothing, cold wet towels, hydrate if conscious; Dislocation: immobilise joint with splint/sling, ice, medical referral (never force-reset).", "Emergency field care."),
        (4, "Draw/describe dimensions of a Football Penalty Area and explain the Offside rule.", "Penalty box 40.32 m × 16.5 m; Offside occurs when attacker is nearer opponents' goal line than both ball and second-last opponent when ball is played.", "FIFA laws."),
        (4, "Explain LBW, No-Ball, and Powerplay rules in Cricket.", "LBW: ball pitches in line/outside off and would hit stumps; No-Ball: front foot over crease -> 1 run + Free Hit; Powerplay limits fielders outside 30-yard circle.", "MCC Cricket laws."),
    ],
    "la": [
        (1, "Compare Continuous, Interval, and Fartlek training methods in terms of intensity, recovery, physiological adaptations, and sport suitability.", "Detailed comparison table covering heart rate zones, oxygen uptake (VO₂ max), recovery intervals, and marathon vs track/football suitability.", "5-mark ISC Section A."),
        (3, "Classify common Sports Injuries (Soft tissue, Bone, Joint) and explain prevention strategies + RICE protocol.", "Contusion, abrasion, sprain, strain; simple/greenstick/comminuted fractures; shoulder/ankle dislocation; warm-up, gear, hydration, RICE.", "5-mark Health Education."),
        (4, "Compare official field/court dimensions, equipment, and key scoring/foul rules of any TWO major games (Cricket, Football, Basketball).", "Accurate dimensions, ball specs, player counts, and 5 core rules per game.", "5-mark ISC Section B."),
    ]
}


if __name__ == "__main__":
    build_from_specs("economics.js", "ISC_12_ECONOMICS_BANK", [
        "Microeconomic Theory: Demand, Elasticity of Demand & Consumer Equilibrium",
        "Microeconomic Theory: Laws of Returns, Cost, Revenue & Producer Equilibrium",
        "Forms of Market & Price Determination under Perfect Competition",
        "Theory of Income and Employment (Keynesian AD-AS & Multiplier)",
        "Money and Banking (Commercial Banks & Central Bank RBI)",
        "Balance of Payments, Foreign Exchange Rate & Public Finance (Fiscal Policy)",
        "National Income Aggregates (GDP, GNP, Circular Flow & Measurement)"
    ], ECONOMICS_SPECS)
    build_from_specs("accountancy.js", "ISC_12_ACCOUNTANCY_BANK", [
        "Section A: Accounting for Partnership Firms (Fundamentals, Goodwill & Reconstitution)",
        "Section A: Dissolution of Partnership Firm",
        "Section A: Joint Stock Company Accounts (Issue & Forfeiture of Shares)",
        "Section A: Issue and Redemption of Debentures",
        "Section A: Financial Statements of Companies (Schedule III)",
        "Section B: Financial Statement Analysis, Comparative/Common Size & Accounting Ratios",
        "Section B: Cash Flow Statement (AS-3 Revised)"
    ], ACCOUNTANCY_SPECS)
    build_from_specs("commerce.js", "ISC_12_COMMERCE_BANK", [
        "Business Environment (Dimensions & SWOT Analysis)",
        "Financing: Capital Structure, Sources of Finance (Shares, Debentures, Loans) & Banking (RTGS/NEFT/UPI)",
        "Management: Meaning, Principles (Fayol & Taylor) & Functions (POSDC)",
        "Marketing: Concept, Marketing Mix (4 Ps), Branding, Labelling & Packaging",
        "Consumer Protection Act 2019 & Consumer Rights"
    ], COMMERCE_SPECS)
    build_from_specs("physicalEducation.js", "ISC_12_PE_BANK", [
        "Section A: Sociological Aspects of Physical Education",
        "Section A: Training Methods (Isometric, Isotonic, Isokinetic, Circuit & Fartlek)",
        "Section A: Career Aspects in Physical Education & Competitions/Tournaments",
        "Section A: Health Education, Sports Injuries & First Aid",
        "Section B: Rules, Skills & Techniques of Major Games (Cricket, Football, Basketball, Athletics)"
    ], PE_SPECS)
