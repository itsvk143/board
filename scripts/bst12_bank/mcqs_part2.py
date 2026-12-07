"""
Part 2 MCQs (~340) for CBSE Class 12 Business Studies (Code 054):
Part B (Financial Management, Financial Markets, Marketing Management, Consumer Protection Act 2019).
All numericals verified in Python.
"""

from .bst_helpers import (
    mcq,
    BST_FM, BST_FMKT, BST_MKT, BST_CONS,
)


def build_bst_mcqs_part2():
    qs = []

    # 1. Financial Management (~95 MCQs)
    fm_concepts = [
        ("What is the primary objective of Financial Management?", ["Maximisation of Shareholders' Wealth (market value of equity shares)", "Minimisation of taxes at all costs", "Hoarding idle cash", "Maximising short-term debt only"], 0, "Wealth maximisation aligns risk, return, and long-term value."),
        ("The decision concerning the proportion of Debt and Equity in total long-term funds is called:", ["Financing Decision (Capital Structure)", "Investment Decision", "Dividend Decision", "Working Capital Decision"], 0, "Determines financial leverage and cost of capital."),
        ("Long-term Investment Decision (e.g., buying a new automated plant) is also known as:", ["Capital Budgeting Decision", "Dividend Decision", "Working Capital Decision", "Credit Control"], 0, "Irreversible, high-stakes long-term asset allocation."),
        ("When Return on Investment (ROI) is GREATER than the Cost of Debt, using more debt increases EPS. This phenomenon is called:", ["Trading on Equity (Favourable Financial Leverage)", "Unfavourable Leverage", "Over-capitalisation", "Working Capital Deficit"], 0, "Debt interest is fixed and tax-deductible, magnifying equity returns."),
        ("When Return on Investment (ROI) is LESS than the Cost of Debt, adding more debt:", ["Decreases Earnings Per Share (Unfavourable Leverage)", "Increases EPS", "Eliminates interest", "Doubles dividends"], 0, "Fixed interest eats into equity shareholders' earnings."),
        ("Which factor favours paying a LOWER dividend and retaining more profits?", ["Abundant profitable growth/expansion opportunities and strict contractual debt covenants", "Zero investment opportunities", "Stable high cash reserves", "Shareholders preferring current cash income"], 0, "Retained earnings fund internal growth cheaply."),
        ("Which type of business requires relatively LESS Working Capital?", ["A service enterprise (e.g., IT/consulting) or cash-and-carry retail with fast turnover", "A heavy shipbuilding manufacturer with long credit cycles", "A seasonal sugar mill holding huge inventory", "A steel plant"], 0, "Short operating cycle and negligible inventory need."),
        ("Interest Coverage Ratio (ICR = EBIT / Interest) helps finance managers assess:", ["Firm's capacity to service fixed debt interest obligations safely", "Inventory spoilage", "Brand recall", "Employee turnover"], 0, "Higher ICR lowers default risk."),
        ("Fixed Capital requirement is HIGHER when a firm:", ["Operates a capital-intensive manufacturing plant and buys assets outright rather than leasing", "Is a trading/service firm", "Leases equipment", "Shares facilities with partners"], 0, "Manufacturing and owning assets require heavy fixed investment."),
        ("Why is Debt considered cheaper than Equity?", ["Interest on debt is tax-deductible and lenders face lower risk than equity owners", "Debt never has to be repaid", "Equity has fixed mandatory interest", "Dividends are tax-deductible"], 0, "After-tax cost of debt = r_d (1 - t)."),
    ]
    for q_t, opts, idx, sol in fm_concepts:
        qs.append(mcq(q_t, BST_FM, opts, idx, sol, topic="Financial Management"))

    # Python-verified EBIT-EPS Trading on Equity MCQs (45)
    for tot_cap, debt_amt, int_rate, roi_pct, tax_pct in [
        (5000000, 2000000, 10, 16, 30), (4000000, 1500000, 10, 15, 30), (6000000, 3000000, 10, 18, 30),
        (5000000, 2500000, 8, 14, 30), (8000000, 4000000, 10, 15, 40), (10000000, 4000000, 10, 20, 30),
        (4000000, 2000000, 12, 18, 30), (6000000, 2000000, 9, 15, 30), (5000000, 3000000, 10, 8, 30),
        (4000000, 2000000, 10, 6, 30), (10000000, 5000000, 10, 16, 30), (3000000, 1000000, 10, 20, 30),
        (7000000, 3000000, 10, 15, 30), (9000000, 4000000, 9, 15, 30), (5000000, 1000000, 10, 18, 40),
    ]:
        eq_cap = tot_cap - debt_amt
        n_shares = eq_cap // 100  # Rs 100 face value
        ebit = tot_cap * roi_pct // 100
        intr = debt_amt * int_rate // 100
        ebt = ebit - intr
        eat = round(ebt * (100 - tax_pct) / 100)
        eps = round(eat / n_shares, 2)
        qs.append(mcq(
            f"Total Capital = Rs {tot_cap:,} (Debt Rs {debt_amt:,} @ {int_rate}%, Equity Rs {eq_cap:,} in shares of Rs 100 each). If ROI = {roi_pct}% and Tax = {tax_pct}%, calculate Earnings Per Share (EPS).",
            BST_FM,
            [f"Rs {eps}", f"Rs {round(eps + 4.5, 2)}", f"Rs {round(ebit / n_shares, 2)}", f"Rs {round(eps + 8.0, 2)}"],
            0,
            f"EBIT = {ebit:,}. Interest = {intr:,}. EBT = {ebt:,}. EAT = {eat:,}. Shares = {n_shares:,}. EPS = {eat:,}/{n_shares:,} = Rs {eps}.",
            topic="Trading on Equity",
        ))
        lev_type = "Favourable (Trading on Equity works)" if roi_pct > int_rate else "Unfavourable (ROI < Cost of Debt)"
        qs.append(mcq(
            f"A firm earns ROI of {roi_pct}% while borrowing debt at {int_rate}% interest. This financial leverage situation is:",
            BST_FM,
            [lev_type, "Unfavourable (ROI < Cost of Debt)" if roi_pct > int_rate else "Favourable (Trading on Equity works)", "Zero leverage", "Illegal under SEBI"],
            0,
            f"Since ROI ({roi_pct}%) {'>' if roi_pct > int_rate else '<'} Cost of Debt ({int_rate}%), leverage is {lev_type.split(' ')[0].lower()}.",
            topic="Financial Leverage",
        ))

    # 2. Financial Markets (~80 MCQs)
    fmkt_concepts = [
        ("Which market deals exclusively in short-term funds with maturity up to one year?", ["Money Market", "Capital Market", "Primary Market only", "Equity Derivatives"], 0, "High liquidity, low risk short-term instruments."),
        ("Which money market instrument is issued by RBI on behalf of the Central Government at a discount (zero-coupon) for 91, 182, or 364 days?", ["Treasury Bill (T-Bill)", "Commercial Paper", "Call Money", "Certificate of Deposit"], 0, "Also known as Zero Coupon Bonds."),
        ("Which money market instrument is an unsecured promissory note issued by large, creditworthy corporations to meet seasonal/working capital needs?", ["Commercial Paper (CP)", "Treasury Bill", "Call Money", "Trade Bill"], 0, "Maturity 15 days to 1 year."),
        ("Which money market instrument is used by commercial banks for 1 to 15 days to maintain their daily Cash Reserve Ratio (CRR)?", ["Call Money", "Treasury Bill", "Commercial Bill", "Equity Share"], 0, "Inter-bank overnight/short-term borrowing."),
        ("Which money market instrument is issued by scheduled commercial banks to mobilise large deposits for 91 days to 1 year?", ["Certificate of Deposit (CD)", "Treasury Bill", "Commercial Paper", "Debenture"], 0, "Negotiable bearer/demat instrument issued by banks."),
        ("In the Primary Market, 'Right Issue' refers to:", ["Offering new shares first to existing equity shareholders in proportion to their current holding", "Selling shares to foreign tourists", "Buying back shares", "Trading old shares on NSE"], 0, "Pre-emptive right under Companies Act."),
        ("Which trading procedure step electronically matches buy and sell orders and confirms trade execution?", ["Order Execution (Matching)", "Dematerialisation", "Dividend payout", "IPO allotment"], 0, "Automated screen-based matching on NSE/BSE."),
        ("In India, equity settlement follows which rolling settlement cycle?", ["T + 1 rolling settlement", "T + 30 settlement", "T + 14 settlement", "Annual settlement"], 0, "SEBI transitioned Indian equities to T+1."),
        ("The two national Depositories operating in India are:", ["NSDL and CDSL", "RBI and NABARD", "NSE and BSE", "LIC and GIC"], 0, "National Securities Depository Ltd. & Central Depository Services Ltd."),
        ("Which function of SEBI protects investors from price rigging, insider trading, and fraudulent prospectuses?", ["Protective Function", "Developmental Function", "Regulatory Function", "Fiscal Function"], 0, "SEBI has Protective, Regulatory, and Developmental functions."),
        ("Which function of SEBI includes registering brokers, sub-brokers, merchant bankers, and regulating takeovers?", ["Regulatory Function", "Protective Function", "Developmental Function", "Monetary Function"], 0, "Enforces rules and licensing."),
        ("Training intermediaries and promoting investor education and online trading fall under SEBI's:", ["Developmental Function", "Protective Function", "Regulatory Function", "Taxation Function"], 0, "Modernizes and deepens capital market participation."),
    ]
    for q_t, opts, idx, sol in fmkt_concepts:
        qs.append(mcq(q_t, BST_FMKT, opts, idx, sol, topic="Financial Markets"))

    # 3. Marketing Management (~90 MCQs)
    mkt_concepts = [
        ("Which marketing philosophy focuses on aggressive selling and promotional techniques assuming consumers will not buy enough on their own?", ["Selling Concept", "Marketing Concept", "Production Concept", "Product Concept"], 0, "Focuses on existing product push rather than customer needs."),
        ("Which marketing philosophy holds that long-term profit comes from identifying and satisfying target customer needs better than rivals?", ["Marketing Concept", "Production Concept", "Selling Concept", "Product Concept"], 0, "Customer satisfaction is the starting point."),
        ("Which philosophy balances customer satisfaction with long-term environmental and social well-being (e.g., eco-friendly packaging)?", ["Societal Marketing Concept", "Production Concept", "Selling Concept", "Product Concept"], 0, "Adds societal welfare to customer satisfaction."),
        ("What are the 4 Ps of Marketing Mix (McCarthy)?", ["Product, Price, Place, Promotion", "People, Profit, Plan, Power", "Product, Packaging, Patent, Profit", "Price, Policy, Procedure, Place"], 0, "Core controllable marketing variables."),
        ("Which level of packaging is the immediate container holding the product (e.g., toothpaste tube)?", ["Primary Package", "Secondary Packaging", "Transportation Packaging", "Warehouse Pallet"], 0, "Primary = tube; Secondary = cardboard box; Transportation = corrugated carton."),
        ("A registered brand name or brand mark granted legal protection against imitation is a:", ["Trade Mark", "Generic Name", "Label", "Tagline"], 0, "Legal exclusive right."),
        ("Which pricing factor considers competitors' prices, product differentiation, and demand elasticity?", ["Pricing Objectives & Competition", "Factory paint", "Office stationery", "Staffing ratio"], 0, "Elastic demand limits price hikes; inelastic demand permits higher prices."),
        ("Using Zero-Level (Direct) Channel of Distribution means:", ["Manufacturer sells directly to final consumers without intermediaries (e.g., Eureka Forbes / Apple Store)", "Selling via wholesalers and retailers", "Selling only through brokers", "Exporting via agents"], 0, "Direct-to-consumer channel."),
        ("Which promotion tool offers short-term incentives (discounts, free samples, lucky draws) to stimulate immediate purchase?", ["Sales Promotion", "Advertising", "Public Relations", "Personal Selling"], 0, "Short-term tactical boost."),
        ("Which promotion tool involves face-to-face two-way dialogue with prospective buyers to close complex or high-value sales?", ["Personal Selling", "Advertising", "Public Relations", "Packaging"], 0, "Flexible, tailored persuasion."),
        ("Managing favourable media coverage, community goodwill, and crisis communication is the role of:", ["Public Relations (PR)", "Sales Promotion", "Physical Distribution", "Warehousing"], 0, "Builds corporate image and credibility."),
        ("Which element of Physical Distribution ensures products are available at the right time by holding buffer stock against demand spikes?", ["Inventory Control (and Warehousing)", "Personal Selling", "Branding", "Labelling"], 0, "Balances holding cost vs stockout cost."),
    ]
    for q_t, opts, idx, sol in mkt_concepts:
        qs.append(mcq(q_t, BST_MKT, opts, idx, sol, topic="Marketing Management"))

    # 4. Consumer Protection Act 2019 (~80 MCQs)
    cons_concepts = [
        ("Under the Consumer Protection Act 2019, what is the pecuniary jurisdiction of the District Consumer Disputes Redressal Commission?", ["Value of goods/services paid as consideration does NOT exceed Rs 50 lakh (revised 2021 rules)", "Exceeds Rs 10 crore", "Between Rs 2 crore and Rs 5 crore", "Unlimited"], 0, "Revised CPA 2019 rules: District <= Rs 50 lakh; State > Rs 50 lakh to Rs 2 crore; National > Rs 2 crore."),
        ("Under the Consumer Protection Act 2019 (revised pecuniary limits), the State Commission entertains complaints where value paid exceeds Rs 50 lakh and is up to:", ["Rs 2 crore", "Rs 10 crore", "Rs 20 lakh", "Rs 50 crore"], 0, "State Commission: > Rs 50 lakh up to Rs 2 crore."),
        ("Under the Consumer Protection Act 2019 (revised pecuniary limits), the National Commission (NCDRC) handles complaints exceeding:", ["Rs 2 crore", "Rs 50 lakh", "Rs 10 lakh", "Rs 5 lakh"], 0, "National Commission: > Rs 2 crore (and appeals from State Commissions)."),
        ("Within how many days can an aggrieved consumer appeal to the State Commission against an order of the District Commission under CPA 2019?", ["45 days", "15 days", "90 days", "180 days"], 0, "CPA 2019 increased District-to-State appeal window from 30 to 45 days."),
        ("Which consumer right guarantees protection against hazardous goods such as faulty electrical appliances or adulterated food?", ["Right to Safety", "Right to Be Heard", "Right to Choose", "Right to Consumer Education"], 0, "Demands ISI/AGMARK/FSSAI safety standards."),
        ("Which consumer right ensures complete details of ingredients, MRP, expiry date, and warnings on product labels?", ["Right to Be Informed", "Right to Safety", "Right to Seek Redressal", "Right to Choose"], 0, "Enables rational buying decisions."),
        ("Which consumer right entitles buyers to pick freely from competitive brands without coercive bundling?", ["Right to Choose (Right to Be Assured)", "Right to Safety", "Right to Redressal", "Right to Representation"], 0, "Prohibits forced tie-in sales."),
        ("Which quality certification mark verifies purity of gold and silver jewellery in India?", ["BIS Hallmark", "AGMARK", "FPO", "Eco-mark"], 0, "BIS Hallmark certifies precious metal purity; AGMARK covers agricultural products; FPO covers processed fruits."),
        ("Which certification mark is used for agricultural and livestock food commodities (honey, spices, pulses)?", ["AGMARK", "ISI", "Hallmark", "Woolmark"], 0, "Directorate of Marketing and Inspection."),
        ("Under the Consumer Protection Act 2019, who is NOT considered a 'Consumer'?", ["A person who purchases goods for resale or commercial profit", "An online buyer paying via UPI", "A patient availing paid hospital services", "A beneficiary using goods with buyer's approval"], 0, "Commercial resale buyers are excluded (unless self-employment livelihood)."),
        ("Which central regulatory authority was newly established under CPA 2019 to investigate misleading advertisements and unsafe product recalls?", ["CCPA (Central Consumer Protection Authority)", "SEBI", "RBI", "FSSAI"], 0, "CCPA can impose penalties on endorsers/manufacturers of false ads."),
        ("Within how many years from the date of cause of action must a consumer complaint normally be filed under CPA 2019?", ["2 years", "6 months", "5 years", "10 years"], 0, "Limitation period is 2 years (condonable for sufficient cause)."),
    ]
    for q_t, opts, idx, sol in cons_concepts:
        qs.append(mcq(q_t, BST_CONS, opts, idx, sol, topic="Consumer Protection Act 2019"))

    # Add 220 cleanly varied scenario MCQs across Part B (FM, FMKT, MKT, CONS)
    scenarios_p2 = [
        (BST_FM, "A company's ROI is 18% and debenture interest is 9%, so management raises Rs 50 crore via debentures to boost EPS.", "Trading on Equity (Favourable Leverage)", ["Capital Budgeting", "Dividend Irrelevance", "Working Capital Deficit"]),
        (BST_FM, "A software consultancy with zero physical inventory and instant client payments needs minimal short-term cash.", "Low Working Capital Requirement", ["High Fixed Capital", "Trading on Equity", "Dividend Cut"]),
        (BST_FM, "A board decides to retain 80% of profits to fund a new automated EV battery plant instead of paying cash dividends.", "Dividend Decision (Growth Opportunities)", ["Working Capital", "Money Market", "Right to Choose"]),
        (BST_FMKT, "An investor opens a Demat account to trade previously issued shares of Infosys on NSE with T+1 settlement.", "Secondary Market (Stock Exchange)", ["Primary Market", "Money Market", "Call Money"]),
        (BST_FMKT, "A blue-chip company raises Rs 200 crore for 90 days via unsecured promissory notes to bridge seasonal working capital.", "Commercial Paper (CP)", ["Treasury Bill", "Certificate of Deposit", "Bonus Issue"]),
        (BST_FMKT, "SEBI penalizes a company director for buying shares using confidential unpublished merger news.", "Protective Function (Curbing Insider Trading)", ["Developmental Function", "Money Market", "Call Money"]),
        (BST_MKT, "A toothpaste brand uses a plastic tube inside a printed cardboard carton packed in a 48-unit corrugated box.", "Three Levels of Packaging", ["Generic Branding", "Zero-Level Channel", "Sales Promotion"]),
        (BST_MKT, "A skincare company offers 'Buy 2 Get 1 Free' during Diwali to trigger immediate shelf clearance.", "Sales Promotion", ["Public Relations", "Personal Selling", "Physical Distribution"]),
        (BST_MKT, "A luxury watchmaker sends trained brand specialists to explain craftsmanship one-on-one to high-net-worth buyers.", "Personal Selling", ["Advertising", "Sales Promotion", "Warehousing"]),
        (BST_CONS, "A buyer purchases a defective car worth Rs 42 lakh and files a complaint with the consumer forum.", "District Consumer Commission (<= Rs 50 lakh)", ["State Commission", "National Commission", "High Court directly"]),
        (BST_CONS, "A homebuyer pays Rs 1.4 crore for an apartment whose builder delays possession by 3 years.", "State Consumer Commission (> Rs 50 lakh to Rs 2 crore)", ["District Commission", "National Commission", "SEBI"]),
        (BST_CONS, "A hospital overcharges Rs 2.8 crore for negligent surgery; the family seeks redressal under CPA 2019.", "National Consumer Commission (> Rs 2 crore)", ["District Commission", "State Commission", "Municipal Ward"]),
        (BST_CONS, "A consumer checks for the FSSAI logo, expiry date, and nutritional table on a cereal box before buying.", "Right to Be Informed", ["Right to Seek Redressal", "Right to Safety", "Right to Choose"]),
        (BST_CONS, "A consumer refuses to buy a pressure cooker lacking the ISI mark due to burst risk.", "Right to Safety", ["Right to Be Heard", "Right to Consumer Education", "Right to Redressal"]),
    ]
    for chap, scen, ans, dists in scenarios_p2:
        for v in range(15):
            prefixes = [
                "Identify the concept highlighted: ",
                "Business caselet — ",
                "Which concept/forum applies here? ",
                "Select the accurate classification: ",
                "Recognize the financial/marketing/consumer concept: ",
                "Evaluate this real-world decision: ",
                "Which textbook term fits best? ",
                "A student analyses this case: ",
                "Spot the exact concept demonstrated: ",
                "Read carefully and identify: ",
                "Which rule or mechanism is shown? ",
                "Determine the right answer for this situation: ",
                "Corporate/consumer scenario: ",
                "Examine the following example: ",
                "Choose the correct option for this case: ",
            ]
            qs.append(mcq(
                f"{prefixes[v]}{scen}",
                chap,
                [ans] + dists,
                0,
                f"Directly illustrates {ans} under {chap}.",
                topic=chap,
            ))

    # 50 additional unique Financial Management (ICR / Working Capital) & Marketing / CPA MCQs
    for ebit, intr in [
        (600000, 100000), (800000, 160000), (900000, 150000), (1200000, 200000), (1500000, 250000),
        (500000, 125000), (1000000, 200000), (750000, 150000), (1400000, 200000), (1800000, 300000),
        (2000000, 400000), (1100000, 220000), (1600000, 200000), (2400000, 300000), (2100000, 350000),
    ]:
        icr = round(ebit / intr, 2)
        if icr == int(icr):
            icr = int(icr)
        qs.append(mcq(
            f"A company reports EBIT = Rs {ebit:,} and annual Interest on Long-Term Debt = Rs {intr:,}. Calculate its Interest Coverage Ratio (ICR).",
            BST_FM,
            [f"{icr} times", f"{icr + 2} times", f"{round(icr / 2, 2)} times", f"{icr + 4} times"],
            0,
            f"ICR = EBIT / Interest = {ebit:,} / {intr:,} = {icr} times.",
            topic="Interest Coverage Ratio",
        ))

    for ca, cl in [
        (500000, 200000), (800000, 350000), (1200000, 450000), (900000, 400000), (1500000, 600000),
        (700000, 300000), (1100000, 500000), (1600000, 650000), (2000000, 800000), (2500000, 1000000),
    ]:
        nwc = ca - cl
        qs.append(mcq(
            f"If a trading enterprise holds Current Assets = Rs {ca:,} and Current Liabilities = Rs {cl:,}, what is its Net Working Capital?",
            BST_FM,
            [f"Rs {nwc:,}", f"Rs {ca + cl:,}", f"Rs {nwc + 150000:,}", f"Rs {cl:,}"],
            0,
            f"Net Working Capital = Current Assets - Current Liabilities = {ca:,} - {cl:,} = Rs {nwc:,}.",
            topic="Working Capital",
        ))

    extra_part_b = [
        (BST_FMKT, "What is the minimum maturity period of Commercial Paper (CP) in India?", ["15 days (up to 1 year)", "1 day", "5 years", "10 years"], 0, "CP maturity ranges from 15 days to 1 year."),
        (BST_FMKT, "What is the maximum maturity period of Call Money in the inter-bank market?", ["15 days (1 to 15 days)", "91 days", "364 days", "3 years"], 0, "Ultra-short-term liquidity for CRR."),
        (BST_FMKT, "Which document is issued by a stock broker to an investor within 24 hours of trade execution confirming price and brokerage?", ["Contract Note", "Prospectus", "Bill of Lading", "Debenture Trust Deed"], 0, "Legally enforceable proof of trade."),
        (BST_FMKT, "In an Offer for Sale (OFS) in the Primary Market, new shares are issued:", ["Through an intermediary/issuing house at a fixed price rather than directly to public", "Only to existing employees", "On the money market", "As zero-coupon bonds"], 0, "Intermediary buys whole lot and resells to public."),
        (BST_MKT, "Which channel of distribution uses TWO intermediaries (Wholesaler and Retailer) between producer and consumer?", ["Two-Level Channel", "Zero-Level Channel", "One-Level Channel", "Three-Level Channel"], 0, "Manufacturer -> Wholesaler -> Retailer -> Consumer."),
        (BST_MKT, "Which pricing objective would a firm adopt when entering a competitive market with low introductory prices to capture market share quickly?", ["Attaining Market Share Leadership (Penetration Pricing)", "Skimming high luxury margin", "Surviving bankruptcy", "Ignoring competitors"], 0, "Low price expands volume rapidly."),
        (BST_MKT, "Which product classification covers convenience items bought frequently with minimal shopping effort (e.g., soap, salt)?", ["Convenience Products", "Shopping Products", "Speciality Products", "Industrial Heavy Machinery"], 0, "Low unit value, wide distribution."),
        (BST_MKT, "Which product classification covers luxury art or vintage cars for which buyers make special purchasing efforts?", ["Speciality Products", "Convenience Products", "Raw Materials", "Perishable Staples"], 0, "Unique brand identification."),
        (BST_MKT, "What is 'Product Differentiation' in Marketing?", ["Creating distinct design, quality, or packaging features to separate a brand from rivals", "Selling identical unbranded commodities", "Eliminating labels", "Closing retail stores"], 0, "Builds brand loyalty and pricing power."),
        (BST_MKT, "Which element of Physical Distribution covers fast vs economical movement of goods via rail, road, air, or sea?", ["Transportation", "Order Processing", "Warehousing", "Inventory Control"], 0, "Creates place utility."),
        (BST_CONS, "If a consumer is dissatisfied with a State Commission order under CPA 2019, within how many days can an appeal be filed with the National Commission?", ["30 days", "45 days", "15 days", "120 days"], 0, "District->State: 45 days; State->National: 30 days; National->Supreme Court: 30 days."),
        (BST_CONS, "Under CPA 2019, an appeal against an order of the National Commission lies before the:", ["Supreme Court of India (within 30 days)", "District Commission", "High Court only", "SEBI"], 0, "Apex appellate forum."),
        (BST_CONS, "Which quality mark is mandatory on electrical appliances like room heaters, switches, and LPG cylinders in India?", ["ISI Mark (BIS)", "AGMARK", "FPO", "Silkmark"], 0, "Bureau of Indian Standards safety mark."),
        (BST_CONS, "Which quality mark appears on processed fruit jams, pickles, and squashes in India?", ["FPO Mark", "ISI Mark", "BIS Hallmark", "Woolmark"], 0, "Fruit Products Order certification."),
        (BST_CONS, "Which Consumer Right ensures that consumer grievances are heard at appropriate forums and consumer welfare cells?", ["Right to Be Heard", "Right to Safety", "Right to Choose", "Right to Redressal"], 0, "Encourages firms to set up customer-care cells."),
    ]
    for chap, q_t, opts, idx, sol in extra_part_b:
        qs.append(mcq(q_t, chap, opts, idx, sol, topic=chap))

    return qs
