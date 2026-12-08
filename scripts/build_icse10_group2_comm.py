"""Build ICSE Class 10 (2027) Group II Commerce Question Banks:
- icse-economics (Code 64)
- icse-commercial-studies (Code 63)
"""
from icse10_bank_common import make_mcq, make_vsa, make_case, write_bank_js


def build_economics():
    e1 = "The Productive Mechanism (Factors of Production: Land, Labour, Capital, Entrepreneur)"
    e2 = "Theory of Demand and Elasticity of Demand"
    e3 = "Theory of Supply and Market Structures"
    e4 = "Meaning and Functions of Money & Inflation"
    e5 = "Commercial Banks and Central Bank (RBI)"
    e6 = "Public Finance (Public Revenue, Taxes, Public Expenditure & Debt)"
    e7 = "Consumer Awareness and Rights"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        p1, p2 = 10 + p, 12 + p
        q1, q2 = 100, 80
        ped = round(((q2 - q1) / q1) / ((p2 - p1) / p1), 2)
        mcqs.extend([
            make_mcq(e1, f"[Set {idx}] Which factor of production is completely immobile geographically and fixed in total supply?", ["Land", "Labour", "Capital", "Entrepreneur"], "Land", "Land has zero geographical mobility and is a free gift of nature."),
            make_mcq(e1, f"[Set {idx}] Who bears the non-insurable risks and uncertainties in a business enterprise?", ["Entrepreneur", "Landlord", "Wage earner", "Debenture holder"], "Entrepreneur", "Bearing uncertainty/risk is the primary function of the entrepreneur."),
            make_mcq(e2, f"[Set {idx}] When price rises from ₹{p1} to ₹{p2}, quantity demanded falls from {q1} to {q2} units. Price Elasticity of Demand (magnitude) is:", [f"{abs(ped)}", f"{round(abs(ped) + 0.5, 2)}", f"{round(abs(ped) * 2, 2)}", "0.10"], f"{abs(ped)}", f"Ed = (%ΔQ)/(%ΔP) = (-20%) / ({round((p2 - p1) / p1 * 100, 2)}%) = {abs(ped)}."),
            make_mcq(e2, f"[Set {idx}] Goods whose demand falls when consumer income rises are called:", ["Inferior goods", "Normal goods", "Giffen goods only", "Complementary goods"], "Inferior goods", "Inferior goods have negative income elasticity of demand."),
            make_mcq(e2, f"[Set {idx}] Tea and Coffee are classic examples of:", ["Substitute goods", "Complementary goods", "Public goods", "Capital goods"], "Substitute goods", "A rise in price of tea increases demand for coffee."),
            make_mcq(e3, f"[Set {idx}] Which market form has a single seller with no close substitutes and high barriers to entry?", ["Monopoly", "Perfect Competition", "Monopolistic Competition", "Duopoly"], "Monopoly", "Monopoly features one firm controlling total market supply."),
            make_mcq(e3, f"[Set {idx}] In Perfect Competition, what is the shape of the demand curve facing an individual firm?", ["Horizontal (perfectly elastic)", "Vertical (perfectly inelastic)", "Downward sloping", "Upward sloping"], "Horizontal (perfectly elastic)", "Individual firms are price takers at the industry equilibrium price."),
            make_mcq(e4, f"[Set {idx}] Which primary function of money eliminates the 'double coincidence of wants' of barter?", ["Medium of exchange", "Store of value", "Standard of deferred payments", "Transfer of value"], "Medium of exchange", "Money acts as a universally accepted intermediary in trade."),
            make_mcq(e4, f"[Set {idx}] 'Demand-pull inflation' occurs primarily when:", ["Aggregate demand exceeds aggregate supply at full employment", "Cost of raw materials falls", "Taxes rise sharply", "Productivity doubles"], "Aggregate demand exceeds aggregate supply at full employment", "Too much money chasing too few goods pushes prices up."),
            make_mcq(e5, f"[Set {idx}] Which quantitative credit control tool requires commercial banks to keep a fraction of NDTL as cash with RBI?", ["Cash Reserve Ratio (CRR)", "Repo Rate", "Moral Suasion", "Margin Requirement"], "Cash Reserve Ratio (CRR)", "CRR is statutory cash reserve held with the Central Bank."),
            make_mcq(e5, f"[Set {idx}] Which institution acts as the 'Lender of Last Resort' to commercial banks in India?", ["Reserve Bank of India (RBI)", "State Bank of India", "NABARD", "SEBI"], "Reserve Bank of India (RBI)", "RBI supports solvent banks facing temporary liquidity shortages."),
            make_mcq(e6, f"[Set {idx}] Which of the following is an example of a Direct Tax in India?", ["Income Tax", "Goods and Services Tax (GST)", "Customs Duty", "Excise Duty"], "Income Tax", "Direct tax burden cannot be shifted to another person."),
            make_mcq(e6, f"[Set {idx}] A tax where the rate increases as the tax base (income) increases is called:", ["Progressive tax", "Regressive tax", "Proportional tax", "Degressive tax"], "Progressive tax", "Higher income brackets pay a higher percentage."),
            make_mcq(e7, f"[Set {idx}] Which certification mark guarantees purity and quality of agricultural products in India?", ["AGMARK", "ISI", "FPO", "HALLMARK"], "AGMARK", "AGMARK certifies agricultural commodities; BIS Hallmark certifies gold."),
            make_mcq(e7, f"[Set {idx}] Under the Consumer Protection Act, which right empowers consumers to seek redressal against unfair trade practices?", ["Right to Seek Redressal", "Right to Safety", "Right to Choose", "Right to be Informed"], "Right to Seek Redressal", "Consumers can file complaints in District/State/National Commissions."),
        ])
        vsa.extend([
            make_vsa(e1, f"[Set {idx}] Distinguish between Fixed Capital and Circulating (Working) Capital with one example each.", "Fixed capital (e.g. machinery) is used repeatedly over years; Circulating capital (e.g. raw cotton, coal) is consumed in a single production cycle.", "Both are forms of physical capital."),
            make_vsa(e4, f"[Set {idx}] State two harmful effects of mild-to-high Creeping/Running Inflation on fixed-income earners.", "1. Erodes real purchasing power of fixed salaries/pensions. 2. Discourages voluntary household savings as real returns fall.", "Creditors also lose while debtors gain."),
            make_vsa(e6, f"[Set {idx}] Distinguish between Impact and Incidence of a tax.", "Impact is the initial point of tax payment to government; Incidence is the final money burden after shifting.", "For direct taxes, impact and incidence fall on the same person."),
        ])
        cases.extend([
            make_case(e1, f"Factors of Production & Division of Labour ({idx})", f"An agro-processing unit expands output by specialising worker tasks and upgrading machinery (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "State three advantages of Division of Labour.", "answer": "Higher efficiency/dexterity, time saved switching tasks, scope for mechanisation."},
                {"subId": "(ii)", "marks": 3, "questionText": "Explain why efficiency of labour varies across regions.", "answer": "Education/training, climate, nutrition/health, wages, and modern tools."},
                {"subId": "(iii)", "marks": 4, "questionText": "Describe the stages of Capital Formation.", "answer": "Creation of savings -> Mobilisation of savings by banks -> Investment in capital goods."},
            ]),
            make_case(e2, f"Demand, Supply & Elasticity ({idx})", f"Price of a commodity changes from ₹{p1} to ₹{p2} while market demand shifts from {q1} to {q2} units (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "State the Law of Demand and two exceptions to it.", "answer": "Ceteris paribus, quantity demanded varies inversely with price. Exceptions: Giffen goods, Veblen status goods."},
                {"subId": "(ii)", "marks": 4, "questionText": "Differentiate between Contraction of Demand and Decrease in Demand.", "answer": "Contraction: upward movement along same demand curve due to own price rise. Decrease: leftward shift due to fall in income/tastes."},
                {"subId": "(iii)", "marks": 3, "questionText": "Explain why necessities like salt have inelastic demand.", "answer": "Essential for life, negligible share of budget, no close substitutes."},
            ]),
            make_case(e4, f"Money & Banking Functions ({idx})", f"Commercial banks accept deposits of ₹{10000 + p * 500} and maintain a 20% CRR (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Explain the Secondary Functions of Money.", "answer": "Standard of deferred payments, store of value, transfer of value."},
                {"subId": "(ii)", "marks": 4, "questionText": "Calculate the credit multiplier and total credit created.", "answer": f"Multiplier = 1/0.20 = 5; Total credit = 5 × ₹{10000 + p * 500} = ₹{5 * (10000 + p * 500)}."},
                {"subId": "(iii)", "marks": 3, "questionText": "Distinguish between Central Bank (RBI) and Commercial Banks.", "answer": "RBI has currency-issue monopoly and regulates money supply without profit motive; commercial banks deal with public for profit."},
            ]),
            make_case(e5, f"RBI Monetary Policy Tools ({idx})", f"To curb rising food and fuel inflation, RBI tightens monetary policy (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "How does raising the Bank Rate / Repo Rate control inflation?", "answer": "Makes borrowing costlier for commercial banks, raising lending rates and reducing credit/aggregate demand."},
                {"subId": "(ii)", "marks": 3, "questionText": "Explain Open Market Operations (OMO) during inflation.", "answer": "RBI sells government securities to banks/public, absorbing excess liquidity."},
                {"subId": "(iii)", "marks": 4, "questionText": "State two qualitative (selective) credit control methods.", "answer": "Change in Margin Requirements, Moral Suasion, Credit Rationing."},
            ]),
            make_case(e6, f"Public Finance & Taxation ({idx})", f"The Union Budget allocates funds to highways, education, and debt servicing using GST and Income Tax revenues (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Compare Direct Taxes vs Indirect Taxes on progressivity and evasion.", "answer": "Direct taxes are progressive and equitable; Indirect taxes (GST) are easy to collect, wide-based, but regressive."},
                {"subId": "(ii)", "marks": 3, "questionText": "Distinguish between Developmental and Non-Developmental public expenditure.", "answer": "Developmental boosts productive capacity (schools, roads, irrigation); Non-developmental covers defence, administration, interest."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain Productive vs Unproductive Public Debt.", "answer": "Productive debt creates revenue-yielding assets (railways, power plants); Unproductive debt funds war/relief without asset creation."},
            ]),
            make_case(e7, f"Consumer Awareness & Exploitation ({idx})", f"A buyer discovers adulterated spices without an FSSAI/AGMARK seal and a faulty weight scale at a local shop (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "State three common ways consumers are exploited in markets.", "answer": "Under-weighing, adulteration, hoarding/black marketing, misleading advertisements."},
                {"subId": "(ii)", "marks": 3, "questionText": "Name three consumer rights under COPRA.", "answer": "Right to Safety, Right to be Informed, Right to Choose, Right to Consumer Education."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain the three-tier Consumer Disputes Redressal machinery.", "answer": "District Commission, State Commission, and National Commission (NCDRC) based on claim value."},
            ]),
        ])
    write_bank_js("icse10EconomicsBank.js", "ICSE_10_ECONOMICS_BANK", mcqs, vsa, cases)


def build_comm_studies():
    s1 = "Stakeholders in Commercial Organisations"
    s2 = "Marketing and Sales (Product, Pricing, Advertising & Consumer Protection)"
    s3 = "Finance and Accounting (Capital & Revenue, Final Accounts, Costs & Budgeting)"
    s4 = "Human Resources (Recruitment, Selection, Training & Industrial Relations)"
    s5 = "Logistics (Transportation, Warehousing & Insurance)"
    s6 = "Banking, E-Commerce & Government Initiatives"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        sales = 50000 + p * 2000
        cogs = 30000 + p * 1000
        gp = sales - cogs
        mcqs.extend([
            make_mcq(s1, f"[Set {idx}] Which stakeholder group supplies equity capital and expects fair dividends and capital appreciation?", ["Shareholders (Owners)", "Suppliers", "Creditors", "Competitors"], "Shareholders (Owners)", "Shareholders are internal primary stakeholders expecting return on equity."),
            make_mcq(s1, f"[Set {idx}] Which stakeholders expect timely payment of invoices and repeat bulk orders?", ["Suppliers", "Employees", "Government", "Local community"], "Suppliers", "Suppliers provide raw materials/inputs and expect prompt settlement."),
            make_mcq(s2, f"[Set {idx}] Which pricing strategy sets a low initial price to capture mass market share quickly?", ["Penetration pricing", "Price skimming", "Prestige pricing", "Cost-plus only"], "Penetration pricing", "Penetration pricing enters low to build volume rapidly."),
            make_mcq(s2, f"[Set {idx}] What distinguishes Marketing from Selling?", ["Marketing starts with customer needs and continues after sale; Selling focuses on pushing existing stock.", "Marketing ignores profit.", "Selling includes market research.", "They are identical."], "Marketing starts with customer needs and continues after sale; Selling focuses on pushing existing stock.", "Marketing is customer-oriented; Selling is product-oriented."),
            make_mcq(s3, f"[Set {idx}] Expenditure incurred on purchasing new factory machinery (₹{sales}) is classified as:", ["Capital Expenditure", "Revenue Expenditure", "Deferred Revenue Expenditure", "Operating Loss"], "Capital Expenditure", "Acquiring long-term fixed assets is Capital Expenditure."),
            make_mcq(s3, f"[Set {idx}] If Net Sales = ₹{sales} and Cost of Goods Sold = ₹{cogs}, Gross Profit in Trading Account is:", [f"₹{gp}", f"₹{sales + cogs}", f"₹{gp // 2}", f"₹{cogs}"], f"₹{gp}", f"Gross Profit = Sales - COGS = {sales} - {cogs} = ₹{gp}."),
            make_mcq(s3, f"[Set {idx}] Which cost remains unchanged in total regardless of short-run output level (e.g. factory rent)?", ["Fixed Cost", "Variable Cost", "Marginal Cost", "Direct Material Cost"], "Fixed Cost", "Fixed costs do not vary with production volume."),
            make_mcq(s4, f"[Set {idx}] Which process is called a 'negative process' because it rejects unsuitable applicants from the pool?", ["Selection", "Recruitment", "Orientation", "Appraisal"], "Selection", "Recruitment attracts candidates (positive); Selection screens out misfits (negative)."),
            make_mcq(s4, f"[Set {idx}] Which off-the-job training method simulates actual workplace machinery in a separate training room?", ["Vestibule training", "Apprenticeship", "Job rotation", "Internship"], "Vestibule training", "Vestibule training uses duplicate equipment away from production floor."),
            make_mcq(s4, f"[Set {idx}] Which statutory fund provides retirement security to salaried employees via matching employer-employee contributions?", ["Provident Fund (EPF)", "Gratuity only", "Bonus", "Workmen's Compensation"], "Provident Fund (EPF)", "EPF accumulates joint monthly contributions for retirement."),
            make_mcq(s5, f"[Set {idx}] Which insurance principle prevents an insured person from making a profit out of a fire/marine loss?", ["Principle of Indemnity", "Principle of Subrogation only", "Causa Proxima", "Mitigation of Loss"], "Principle of Indemnity", "Indemnity restores the insured to pre-loss financial position, no more."),
            make_mcq(s5, f"[Set {idx}] Which warehouse stores imported goods until customs duty is paid by the importer?", ["Bonded Warehouse", "Private Warehouse", "Cold Storage", "Cooperative Warehouse"], "Bonded Warehouse", "Bonded warehouses operate under customs bond near ports/airports."),
            make_mcq(s6, f"[Set {idx}] Which electronic fund transfer system settles high-value inter-bank transactions individually in real time?", ["RTGS (Real Time Gross Settlement)", "NEFT", "Cheque clearing", "Demand Draft"], "RTGS (Real Time Gross Settlement)", "RTGS processes transactions continuously one-by-one without batching."),
            make_mcq(s6, f"[Set {idx}] Selling products directly from a manufacturer's website to individual shoppers is which e-commerce model?", ["B2C (Business-to-Consumer)", "B2B", "C2C", "G2B"], "B2C (Business-to-Consumer)", "B2C connects businesses directly with end consumers."),
            make_mcq(s6, f"[Set {idx}] Which government agency registers and enforces food safety and hygiene standards in India?", ["FSSAI", "RBI", "IRDAI", "TRAI"], "FSSAI", "Food Safety and Standards Authority of India (FSSAI)."),
        ])
        vsa.extend([
            make_vsa(s3, f"[Set {idx}] Distinguish between Capital Receipts and Revenue Receipts with one example each.", "Capital Receipts create liability or reduce fixed assets (e.g. bank loan, issue of shares). Revenue Receipts arise from normal operations (e.g. cash sales, commission received).", "Shown in Balance Sheet vs P&L Account."),
            make_vsa(s4, f"[Set {idx}] State two advantages of Internal Sources of Recruitment (Promotion & Transfer).", "1. Boosts employee morale and loyalty. 2. Saves recruitment, advertising, and induction costs.", "Familiarity with company culture reduces orientation time."),
            make_vsa(s5, f"[Set {idx}] Explain the principle of 'Utmost Good Faith (Uberrimae Fidei)' in Insurance.", "Both insurer and insured must disclose all material facts truthfully; concealment renders the contract voidable.", "Applies to life, fire, and marine insurance."),
        ])
        cases.extend([
            make_case(s1, f"Stakeholders & Social Responsibility ({idx})", f"A manufacturing company balances expectations of Shareholders, Employees, Customers, and Society (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Distinguish between Internal and External Stakeholders.", "answer": "Internal: Owners, employees, managers (inside firm). External: Suppliers, creditors, customers, government, community."},
                {"subId": "(ii)", "marks": 3, "questionText": "State three expectations of Employees from the firm.", "answer": "Fair wages, safe working conditions, job security and career growth."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain Corporate Social Responsibility (CSR) towards the environment.", "answer": "Effluent treatment, pollution control, eco-friendly packaging, energy conservation."},
            ]),
            make_case(s2, f"Marketing, Advertising & Consumer Rights ({idx})", f"A firm launches an eco-friendly home appliance using digital advertising and dealer promotions (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "State three objectives of Advertising.", "answer": "Introduce new products, create brand recall/demand, educate consumers and support dealers."},
                {"subId": "(ii)", "marks": 3, "questionText": "Compare Advertising vs Sales Promotion.", "answer": "Advertising builds long-term brand image (pull); Sales Promotion uses short-term incentives (discounts, coupons) for immediate purchase."},
                {"subId": "(iii)", "marks": 4, "questionText": "Describe four features of a good Advertisement.", "answer": "Attention-grabbing, truthful/ethical, memorable, and clear call-to-action."},
            ]),
            make_case(s3, f"Final Accounts & Budgeting ({idx})", f"From Trading data: Sales = ₹{sales}, COGS = ₹{cogs}, Indirect Expenses = ₹5,000 (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Compute Gross Profit and Net Profit.", "answer": f"Gross Profit = ₹{gp}; Net Profit = ₹{gp - 5000}."},
                {"subId": "(ii)", "marks": 3, "questionText": "Distinguish between Trading Account and Profit & Loss Account.", "answer": "Trading A/c records direct expenses/purchases/sales for Gross Profit; P&L records indirect expenses/incomes for Net Profit."},
                {"subId": "(iii)", "marks": 4, "questionText": "State three uses of a Cash Budget for a business.", "answer": "Predicts cash surpluses/deficits, arranges timely working capital loans, controls unnecessary cash outflow."},
            ]),
            make_case(s4, f"Human Resource Management & Trade Unions ({idx})", f"An IT firm conducts campus recruitment, aptitude tests, and structured onboarding (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Outline three steps in the Employee Selection Procedure.", "answer": "Preliminary screening, Selection tests (aptitude/trade), Personal interview & medical/reference check."},
                {"subId": "(ii)", "marks": 3, "questionText": "Compare On-the-Job Training vs Off-the-Job Training.", "answer": "On-the-job: learning while working (apprenticeship, job rotation); Off-the-job: classroom/vestibule away from work."},
                {"subId": "(iii)", "marks": 4, "questionText": "State three functions of Trade Unions in Industrial Relations.", "answer": "Collective bargaining for wages, protecting workers against unfair dismissal, welfare & legal aid."},
            ]),
            make_case(s5, f"Logistics: Warehousing & Insurance ({idx})", f"An exporter ships textiles via sea freight and stores goods in a port warehouse (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "State three functions of Warehousing.", "answer": "Time utility (seasonal storage), price stabilisation, grading/packaging & financing via warehouse receipts."},
                {"subId": "(ii)", "marks": 3, "questionText": "Explain 'Causa Proxima' (Proximate Cause) in Marine/Fire Insurance.", "answer": "Insurer is liable only when loss is caused directly by an insured peril, not a remote excluded cause."},
                {"subId": "(iii)", "marks": 4, "questionText": "Compare Rail Transport vs Air Transport for commercial logistics.", "answer": "Rail suits heavy/bulky goods over long land routes economically; Air suits high-value, perishable, urgent cargo."},
            ]),
            make_case(s6, f"E-Commerce, ERP & Digital Banking ({idx})", f"A retail chain adopts UPI, NEFT, and Enterprise Resource Planning (ERP) modules (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "State three benefits of E-Commerce over traditional brick-and-mortar retail.", "answer": "24×7 global reach, lower overhead/rent, instant price comparison and digital payments."},
                {"subId": "(ii)", "marks": 3, "questionText": "Explain any three modules of ERP.", "answer": "Finance & Accounting, Human Resources (Payroll), Supply Chain & Inventory Management."},
                {"subId": "(iii)", "marks": 4, "questionText": "Distinguish between Credit Card and Debit Card.", "answer": "Debit card deducts directly from bank balance immediately; Credit card provides short-term revolving credit billed monthly."},
            ]),
        ])
    write_bank_js("icse10CommercialStudiesBank.js", "ICSE_10_COMMERCIAL_STUDIES_BANK", mcqs, vsa, cases)


if __name__ == "__main__":
    build_economics()
    build_comm_studies()
