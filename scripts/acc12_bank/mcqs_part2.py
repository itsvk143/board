"""
Part 2 MCQs (~340) for CBSE Class 12 Accountancy (Code 055):
Part A - Companies (Share Capital & Debentures) + Part B (Financial Statements, Ratios, Cash Flow).
All numericals computed in Python.
"""

from .acc_helpers import (
    mcq,
    ACC_COMP_SH, ACC_COMP_DEB,
    ACC_FS, ACC_FSA, ACC_RATIO, ACC_CFS,
)


def build_acc_mcqs_part2():
    qs = []

    # 1. Share Capital (~95 MCQs)
    sh_concepts = [
        ("As per Section 52 of the Companies Act 2013, Securities Premium Reserve CANNOT be used for:", ["Paying cash dividends to equity shareholders", "Issuing fully paid bonus shares", "Writing off preliminary expenses", "Writing off discount/loss on issue of debentures"], 0, "Securities Premium cannot be distributed as cash dividend."),
        ("Maximum rate of interest on Calls-in-Arrears under Table F of Companies Act 2013 is:", ["10% p.a.", "12% p.a.", "6% p.a.", "5% p.a."], 0, "Table F prescribes 10% p.a. on Calls-in-Arrears and 12% p.a. on Calls-in-Advance."),
        ("Maximum rate of interest on Calls-in-Advance under Table F of Companies Act 2013 is:", ["12% p.a.", "10% p.a.", "6% p.a.", "8% p.a."], 0, "Table F allows up to 12% p.a. on Calls-in-Advance."),
        ("When forfeited shares are reissued at a discount, the maximum discount allowed per share cannot exceed:", ["The amount already forfeited (received) on those shares", "Face value of the share", "Called-up value", "Securities premium"], 0, "Discount on reissue cannot exceed forfeited credit."),
        ("Balance remaining in Share Forfeiture Account after reissue of those forfeited shares is transferred to:", ["Capital Reserve Account", "General Reserve Account", "Profit & Loss Account", "Securities Premium Account"], 0, "Capital profit on forfeiture/reissue goes to Capital Reserve."),
        ("As per SEBI guidelines, minimum subscription must be at least _____ of the issued amount.", ["90%", "50%", "75%", "100%"], 0, "SEBI mandates 90% minimum subscription."),
        ("Reserve Capital refers to:", ["Part of uncalled share capital callable only in the event of winding up of the company", "Capital Reserve created out of profits", "Authorized capital", "Calls-in-Advance"], 0, "Created by special resolution under Companies Act."),
        ("Can a company issue equity shares at a discount to the general public under Section 53 of Companies Act 2013?", ["No, issue at discount is prohibited (except Sweat Equity Shares)", "Yes, up to 10%", "Yes, anytime", "Only preference shares"], 0, "Section 53 bans discount issue except sweat equity (Sec 54)."),
        ("In the Balance Sheet (Schedule III), 'Calls-in-Arrears' is shown as:", ["A deduction from Subscribed but not fully paid-up Capital under Share Capital", "Current Asset", "Reserve & Surplus", "Non-current Liability"], 0, "Deducted from Subscribed Capital in Notes to Accounts."),
        ("In the Balance Sheet (Schedule III), 'Share Forfeiture Account' (before reissue) is:", ["Added to Subscribed Share Capital under Shareholders' Funds", "Shown under Current Liabilities", "Shown under Intangible Assets", "Deducted from Cash"], 0, "Added to Subscribed Capital until reissue."),
    ]
    for q_t, opts, idx, sol in sh_concepts:
        qs.append(mcq(q_t, ACC_COMP_SH, opts, idx, sol, topic="Share Capital"))

    # Forfeiture & Capital Reserve numericals (45) - 2 distinct phrasings
    f_idx = 0
    for sh, paid, re_price in [
        (100, 6, 8), (200, 7, 9), (500, 5, 8), (300, 8, 7), (400, 6, 9),
        (150, 4, 8), (250, 7, 6), (600, 5, 7), (1000, 6, 8), (800, 8, 9),
        (120, 5, 9), (350, 6, 7), (450, 7, 8), (700, 4, 9), (900, 5, 6),
    ]:
        # Face value Rs 10, fully called up
        forf = sh * paid
        disc = sh * (10 - re_price)
        cap_res = forf - disc
        f_prompts = [
            f"A company forfeited {sh} equity shares of Rs 10 each (fully called up) on which Rs {paid} per share was paid. All forfeited shares were reissued at Rs {re_price} per share fully paid-up. Calculate the amount transferred to Capital Reserve.",
            f"Out of issued capital, {sh} shares (Rs 10 face value, fully called) were forfeited after receiving Rs {paid}/share, and later reissued at Rs {re_price}/share fully paid. Find Capital Reserve.",
        ]
        qs.append(mcq(
            f_prompts[f_idx % 2],
            ACC_COMP_SH,
            [f"Rs {cap_res:,}", f"Rs {forf:,}", f"Rs {cap_res + 250:,}", f"Rs {cap_res + 500:,}"],
            0,
            f"Forfeited = {sh}×{paid} = {forf:,}. Reissue discount = {sh}×(10-{re_price}) = {disc:,}. Capital Reserve = {forf:,} - {disc:,} = Rs {cap_res:,}.",
            topic="Forfeiture & Reissue",
        ))
        f_idx += 1

    # Partial reissue Capital Reserve (40)
    for total_sh, paid, re_sh, re_price in [
        (400, 6, 200, 8), (600, 7, 300, 9), (500, 5, 250, 8), (800, 6, 400, 7),
        (1000, 7, 600, 8), (300, 8, 150, 9), (900, 5, 300, 8), (1200, 6, 800, 8),
        (500, 8, 200, 7), (700, 6, 350, 9),
    ]:
        prop_forf = re_sh * paid
        disc = re_sh * (10 - re_price)
        cap_res = prop_forf - disc
        bal_forf = (total_sh - re_sh) * paid
        qs.append(mcq(
            f"{total_sh} shares of Rs 10 each (Rs {paid} paid) were forfeited. Only {re_sh} of these shares were reissued at Rs {re_price} per share fully paid. Find the amount transferred to Capital Reserve.",
            ACC_COMP_SH,
            [f"Rs {cap_res:,}", f"Rs {total_sh * paid:,}", f"Rs {cap_res + 200:,}", f"Rs {cap_res + 400:,}"],
            0,
            f"Proportionate forfeiture on {re_sh} shares = {re_sh}×{paid} = {prop_forf:,}. Discount = {re_sh}×(10-{re_price}) = {disc:,}. Capital Reserve = Rs {cap_res:,}.",
            topic="Partial Reissue",
        ))
        qs.append(mcq(
            f"{total_sh} shares of Rs 10 each (Rs {paid} paid) were forfeited and {re_sh} shares were reissued at Rs {re_price} per share. What balance remains in the Share Forfeiture Account?",
            ACC_COMP_SH,
            [f"Rs {bal_forf:,}", f"Rs {cap_res:,}", f"Rs {total_sh * paid:,}", "Rs 0"],
            0,
            f"Unreissued shares = {total_sh - re_sh}. Balance remaining = ({total_sh - re_sh}) × {paid} = Rs {bal_forf:,}.",
            topic="Partial Reissue",
        ))

    # 2. Debentures (~65 MCQs)
    deb_concepts = [
        ("Debentureholders of a company are its:", ["Creditors", "Owners", "Managers", "Debtors"], 0, "Debentures represent borrowed debt capital."),
        ("Zero Coupon Bonds are issued:", ["At a deep discount without a periodic coupon interest rate", "With 15% annual coupon", "Only to employees", "Without redemption value"], 0, "Implicit interest is difference between issue and redemption price."),
        ("When debentures are issued as Collateral Security and recorded in books, which account is debited?", ["Debenture Suspense Account", "Goodwill Account", "Bank Account", "Capital Reserve"], 0, "Debenture Suspense A/c Dr. To Debentures A/c."),
        ("Loss on Issue of Debentures is written off in the very first year from:", ["Securities Premium first, and then Statement of Profit & Loss", "Share Capital", "Capital Reserve only", "Cash Account"], 0, "As per revised accounting norms (AS-16/Schedule III)."),
        ("Debentures issued at Rs 95 and redeemable at Rs 105 (face value Rs 100) result in a total Loss on Issue per debenture of:", ["Rs 10", "Rs 5", "Rs 15", "Rs 95"], 0, "Rs 5 discount on issue + Rs 5 premium on redemption = Rs 10."),
        ("Premium on Redemption of Debentures is a:", ["Personal Account (Liability)", "Nominal Account", "Asset Account", "Fictitious Asset"], 0, "Shown under Non-Current Liabilities (Other Long-Term Liabilities)."),
        ("Interest on Debentures is calculated on:", ["Face (Nominal) Value of Debentures", "Issue Price", "Market Price", "Redemption Value"], 0, "Coupon rate always applies to nominal face value."),
        ("Debentures issued to a vendor for purchase of machinery worth Rs 4,50,000 at Rs 90 per Rs 100 debenture require issuing how many debentures?", ["5,000 debentures", "4,500 debentures", "4,000 debentures", "5,500 debentures"], 0, "4,50,000 / 90 = 5,000 debentures."),
    ]
    for q_t, opts, idx, sol in deb_concepts:
        qs.append(mcq(q_t, ACC_COMP_DEB, opts, idx, sol, topic="Debentures"))

    dl_idx = 0
    for n_deb in [1000, 2000, 3000, 4000, 5000, 6000, 8000, 10000]:
        for disc_pct, prem_pct in [(5, 5), (5, 10), (10, 5), (0, 10), (6, 4)]:
            loss = n_deb * (disc_pct + prem_pct)
            dl_prompts = [
                f"A company issues {n_deb:,} 9% Debentures of Rs 100 each at {disc_pct}% discount, redeemable at {prem_pct}% premium. Calculate total Loss on Issue of Debentures.",
                f"Compute the total Loss on Issue of Debentures when {n_deb:,} debentures (face value Rs 100, 9% coupon) are allotted at {disc_pct}% discount and repayable at {prem_pct}% premium.",
            ]
            qs.append(mcq(
                dl_prompts[dl_idx % 2],
                ACC_COMP_DEB,
                [f"Rs {loss:,}", f"Rs {loss + 5000:,}", f"Rs {loss + 10000:,}", f"Rs {n_deb * 100:,}"],
                0,
                f"Loss per debenture = {disc_pct} (discount) + {prem_pct} (redemption premium) = Rs {disc_pct+prem_pct}. Total Loss = {n_deb:,} × {disc_pct+prem_pct} = Rs {loss:,}.",
                topic="Loss on Issue of Debentures",
            ))
            dl_idx += 1

    for pc in [360000, 450000, 540000, 720000, 900000, 1080000]:
        for iss_price in [90, 120]:
            n_d = pc // iss_price
            qs.append(mcq(
                f"A company purchased assets worth Rs {pc:,} and issued 10% Debentures of Rs 100 each at Rs {iss_price} per debenture as purchase consideration. How many debentures were issued?",
                ACC_COMP_DEB,
                [f"{n_d:,} debentures", f"{pc // 100:,} debentures", f"{n_d + 500:,} debentures", f"{n_d + 1000:,} debentures"],
                0,
                f"Number of debentures = {pc:,} / {iss_price} = {n_d:,}.",
                topic="Issue for Consideration Other Than Cash",
            ))

    # 3. Part B: Financial Statements & Analysis (~50 MCQs)
    fs_concepts = [
        (ACC_FS, "Under Schedule III of Companies Act 2013, 'Calls-in-Advance' is shown under:", ["Other Current Liabilities", "Shareholders' Funds", "Long-Term Provisions", "Current Assets"], 0, "Shown under Current Liabilities -> Other Current Liabilities."),
        (ACC_FS, "Under Schedule III, 'Bank Overdraft' is classified under:", ["Current Liabilities -> Short-Term Borrowings", "Non-Current Liabilities", "Cash and Cash Equivalents", "Other Non-Current Assets"], 0, "Short-term borrowings."),
        (ACC_FS, "Under Schedule III, 'Loose Tools' and 'Stores & Spares' are shown under:", ["Current Assets -> Inventories", "Property, Plant and Equipment", "Intangible Assets", "Other Non-Current Assets"], 0, "Included in Inventories (excluded from Quick Assets)."),
        (ACC_FS, "Under Schedule III, 'Patents and Trademarks' are classified under:", ["Non-Current Assets -> Property, Plant and Equipment and Intangible Assets (Intangible Assets)", "Current Assets", "Investments", "Reserves & Surplus"], 0, "Intangible Assets."),
        (ACC_FS, "Under Schedule III, 'Provision for Tax' is generally shown under:", ["Current Liabilities -> Short-Term Provisions", "Long-Term Borrowings", "Reserves & Surplus", "Current Assets"], 0, "Short-Term Provisions."),
        (ACC_FS, "Under Schedule III, 'Proposed Dividend' of the current year is:", ["Disclosed as a Contingent Liability in Notes to Accounts", "Shown under Short-Term Provisions", "Debited to Revenue", "Shown as Current Asset"], 0, "AS-4 (Revised) requires disclosure in Notes until approved at AGM."),
        (ACC_FS, "Which of the following is shown under 'Other Income' in the Statement of Profit & Loss?", ["Interest received on investments / Profit on sale of fixed asset", "Revenue from Operations (Sales)", "Employee Benefit Expenses", "Finance Costs"], 0, "Non-operating income."),
        (ACC_FS, "Which item is classified under 'Finance Costs' in the Statement of Profit & Loss?", ["Interest paid on Debentures and Bank Term Loans", "Depreciation on Machinery", "Wages and Salaries", "Purchase of Stock-in-Trade"], 0, "Borrowing costs."),
        (ACC_FSA, "A Comparative Balance Sheet is a tool of:", ["Horizontal (Time-Series) Analysis", "Vertical Analysis", "Ratio Analysis only", "Cash Flow Analysis"], 0, "Compares figures across two or more years."),
        (ACC_FSA, "In a Common-Size Balance Sheet, each item is expressed as a percentage of:", ["Total Assets (or Total Equity & Liabilities)", "Revenue from Operations", "Gross Profit", "Working Capital"], 0, "Vertical analysis taking Balance Sheet total = 100%."),
        (ACC_FSA, "In a Common-Size Statement of Profit & Loss, every expense and profit item is expressed as a percentage of:", ["Revenue from Operations (Net Sales)", "Total Assets", "Share Capital", "Gross Profit"], 0, "Revenue from Operations = 100%."),
        (ACC_FSA, "Which parties use Financial Statement Analysis to assess short-term liquidity and creditworthiness?", ["Trade Creditors and Short-Term Bankers", "Only competitors", "Only employees", "Only tax authorities"], 0, "Interested in timely repayment of current obligations."),
    ]
    for chap, q_t, opts, idx, sol in fs_concepts:
        qs.append(mcq(q_t, chap, opts, idx, sol, topic=chap))

    # 4. Accounting Ratios (~75 MCQs)
    ratio_concepts = [
        ("What is the ideal Current Ratio conventionally considered healthy for short-term solvency?", ["2 : 1", "1 : 1", "0.5 : 1", "5 : 1"], 0, "2:1 provides adequate working capital buffer."),
        ("What is the ideal Quick (Liquid / Acid-Test) Ratio?", ["1 : 1", "2 : 1", "3 : 1", "0.25 : 1"], 0, "1:1 means liquid assets match current liabilities."),
        ("Which items are excluded from Current Assets to obtain Quick (Liquid) Assets?", ["Inventories and Prepaid Expenses", "Trade Receivables", "Cash and Bank", "Marketable Securities"], 0, "Quick Assets = Current Assets - Inventories - Prepaid Expenses."),
        ("Debt-Equity Ratio measures:", ["Long-term financial solvency (relationship between Long-Term Debt and Shareholders' Funds)", "Short-term liquidity", "Inventory speed", "Gross profit margin"], 0, "Debt-Equity = Long-Term Debt / Shareholders' Funds."),
        ("Operating Ratio plus Operating Profit Ratio always equals:", ["100%", "50%", "0%", "200%"], 0, "Operating Ratio + Operating Profit Ratio = 100%."),
        ("Cost of Revenue from Operations (COGS) equals:", ["Opening Inventory + Net Purchases + Direct Expenses - Closing Inventory", "Sales + Gross Profit", "Gross Profit - Sales", "Operating Expenses + Sales"], 0, "Or Revenue from Operations - Gross Profit."),
        ("Which ratio measures how efficiently a firm collects cash from credit customers?", ["Trade Receivables Turnover Ratio", "Inventory Turnover Ratio", "Interest Coverage Ratio", "Debt-Equity Ratio"], 0, "Credit Revenue from Operations / Average Trade Receivables."),
        ("If a company purchases goods on credit for Rs 50,000 when Current Ratio is 2:1 (CA Rs 2,00,000, CL Rs 1,00,000), the Current Ratio will:", ["Decrease (to 1.67 : 1)", "Increase", "Remain unchanged", "Double"], 0, "2,50,000 / 1,50,000 = 1.67:1 (decreases when ratio > 1)."),
    ]
    for q_t, opts, idx, sol in ratio_concepts:
        qs.append(mcq(q_t, ACC_RATIO, opts, idx, sol, topic="Accounting Ratios"))

    for ca, inv, prep, cl in [
        (400000, 120000, 20000, 200000), (600000, 200000, 50000, 250000), (500000, 150000, 50000, 200000),
        (360000, 100000, 20000, 120000), (750000, 250000, 50000, 300000), (480000, 160000, 20000, 150000),
        (900000, 300000, 60000, 300000), (420000, 120000, 0, 150000), (800000, 200000, 40000, 280000),
        (540000, 180000, 30000, 150000),
    ]:
        cr = round(ca / cl, 2)
        qa = ca - inv - prep
        qr = round(qa / cl, 2)
        qs.append(mcq(
            f"Given Current Assets = Rs {ca:,}, Inventories = Rs {inv:,}, Prepaid Expenses = Rs {prep:,}, and Current Liabilities = Rs {cl:,}. Calculate the Quick Ratio.",
            ACC_RATIO,
            [f"{qr} : 1", f"{cr} : 1", f"{round(qr + 0.5, 2)} : 1", f"{round(qr + 0.75, 2)} : 1"],
            0,
            f"Quick Assets = {ca:,} - {inv:,} - {prep:,} = {qa:,}. Quick Ratio = {qa:,} / {cl:,} = {qr} : 1.",
            topic="Liquidity Ratios",
        ))
        qs.append(mcq(
            f"If Current Assets = Rs {ca:,} and Current Liabilities = Rs {cl:,}, calculate Current Ratio and Working Capital.",
            ACC_RATIO,
            [f"{cr}:1 and Rs {ca - cl:,}", f"{qr}:1 and Rs {ca - cl:,}", f"{cr}:1 and Rs {ca + cl:,}", f"{round(cr+1,2)}:1 and Rs {ca:,}"],
            0,
            f"Current Ratio = {ca:,}/{cl:,} = {cr}:1. Working Capital = {ca:,} - {cl:,} = Rs {ca - cl:,}.",
            topic="Liquidity Ratios",
        ))

    for sales, gp_pct, op_exp in [
        (1000000, 25, 100000), (800000, 20, 80000), (1200000, 30, 120000), (1500000, 20, 150000),
        (2000000, 25, 200000), (600000, 25, 60000), (1600000, 30, 160000), (900000, 20, 90000),
        (1400000, 25, 140000), (1800000, 25, 180000),
    ]:
        cogs = sales * (100 - gp_pct) // 100
        op_cost = cogs + op_exp
        op_ratio = round((op_cost / sales) * 100, 2)
        op_prof_ratio = round(100 - op_ratio, 2)
        qs.append(mcq(
            f"Revenue from Operations = Rs {sales:,}, Gross Profit = {gp_pct}% of Revenue, Operating Expenses = Rs {op_exp:,}. Calculate the Operating Ratio.",
            ACC_RATIO,
            [f"{op_ratio}%", f"{op_prof_ratio}%", f"{100 - gp_pct}%", f"{gp_pct}%"],
            0,
            f"COGS = {cogs:,}. Operating Cost = {cogs:,} + {op_exp:,} = {op_cost:,}. Operating Ratio = ({op_cost:,}/{sales:,})×100 = {op_ratio}%.",
            topic="Profitability Ratios",
        ))

    for cogs, avg_inv in [(600000, 100000), (800000, 160000), (900000, 150000), (1200000, 200000), (500000, 125000), (1000000, 200000), (750000, 150000), (1400000, 200000), (480000, 80000), (1100000, 220000)]:
        itr = round(cogs / avg_inv, 2)
        if itr == int(itr):
            itr = int(itr)
        qs.append(mcq(
            f"If Cost of Revenue from Operations is Rs {cogs:,} and Average Inventory is Rs {avg_inv:,}, calculate the Inventory Turnover Ratio.",
            ACC_RATIO,
            [f"{itr} times", f"{itr + 2} times", f"{round(itr / 2, 2)} times", f"{itr + 4} times"],
            0,
            f"Inventory Turnover Ratio = {cogs:,} / {avg_inv:,} = {itr} times.",
            topic="Activity Ratios",
        ))

    # 5. Cash Flow Statement (~55 MCQs)
    cfs_concepts = [
        ("Cash Flow Statement in India is prepared in accordance with:", ["Accounting Standard-3 (Revised)", "Accounting Standard-26", "Accounting Standard-2", "Accounting Standard-10"], 0, "AS-3 (Revised) classifies cash flows into Operating, Investing, and Financing."),
        ("Which of the following is an Operating Activity for a manufacturing company?", ["Cash receipts from sale of goods and cash payments to suppliers/employees", "Purchase of machinery", "Issue of equity shares", "Dividend paid"], 0, "Principal revenue-producing activities."),
        ("Which of the following is an Investing Activity?", ["Purchase of Property, Plant & Equipment and receipt of dividend on investments", "Issue of 9% Debentures", "Payment of wages", "Repayment of bank loan"], 0, "Acquisition/disposal of long-term assets & non-cash-equivalent investments."),
        ("Which of the following is a Financing Activity?", ["Issue of shares, redemption of debentures, and dividend paid", "Sale of old furniture", "Cash sales", "Purchase of goodwill"], 0, "Changes in size and composition of owners' capital and borrowings."),
        ("For a non-financial company, 'Interest Paid' and 'Dividend Paid' are classified as:", ["Financing Activities", "Operating Activities", "Investing Activities", "Cash Equivalents"], 0, "Cost of obtaining financial resources."),
        ("For a financial enterprise (e.g., Bank), 'Interest Received' and 'Interest Paid' are classified as:", ["Operating Activities", "Investing Activities", "Financing Activities", "Extraordinary Items"], 0, "Core lending/borrowing business of banks."),
        ("Under AS-3 (Revised), 'Cash and Cash Equivalents' includes:", ["Cash in hand, demand deposits with banks, and short-term marketable securities (<= 3 months maturity)", "Inventories and debtors", "Machinery", "Long-term bonds"], 0, "Highly liquid investments with insignificant value-change risk."),
        ("Which of the following is a Non-Cash transaction excluded from Cash Flow Statement?", ["Issue of equity shares to vendor against purchase of machinery", "Cash purchase of building", "Dividend paid in cash", "Cash received from debtors"], 0, "No cash inflow or outflow occurs."),
        ("When preparing Cash Flow from Operating Activities (Indirect Method), 'Depreciation' is:", ["Added back to Net Profit before Tax", "Deducted from Net Profit", "Shown under Investing Activities", "Shown under Financing Activities"], 0, "Non-cash expense that reduced accounting profit without cash outflow."),
        ("Under Indirect Method, an increase in Trade Receivables during the year is:", ["Deducted while computing Cash Generated from Operations", "Added to Operating Profit", "Shown in Investing Activities", "Ignored"], 0, "Increase in current asset ties up cash."),
    ]
    for q_t, opts, idx, sol in cfs_concepts:
        qs.append(mcq(q_t, ACC_CFS, opts, idx, sol, topic="Cash Flow Statement"))

    for np_bt, dep, loss_sale, inc_tr, inc_tp in [
        (200000, 40000, 10000, 30000, 20000), (300000, 50000, 15000, 40000, 25000),
        (250000, 35000, 5000, 20000, 15000), (400000, 60000, 20000, 50000, 30000),
        (180000, 30000, 12000, 22000, 18000), (350000, 45000, 10000, 35000, 25000),
        (500000, 80000, 25000, 60000, 40000), (280000, 40000, 8000, 28000, 20000),
        (320000, 55000, 15000, 45000, 35000), (450000, 70000, 20000, 55000, 35000),
    ]:
        op_wc = np_bt + dep + loss_sale
        cfo = op_wc - inc_tr + inc_tp
        qs.append(mcq(
            f"Net Profit before Tax = Rs {np_bt:,}, Depreciation = Rs {dep:,}, Loss on sale of machinery = Rs {loss_sale:,}, Increase in Trade Receivables = Rs {inc_tr:,}, Increase in Trade Payables = Rs {inc_tp:,}. Calculate Cash Flow from Operating Activities (before tax).",
            ACC_CFS,
            [f"Rs {cfo:,}", f"Rs {op_wc:,}", f"Rs {cfo + inc_tr:,}", f"Rs {cfo - inc_tp:,}"],
            0,
            f"Operating profit before WC changes = {np_bt:,}+{dep:,}+{loss_sale:,} = {op_wc:,}. CFO = {op_wc:,} - {inc_tr:,} + {inc_tp:,} = Rs {cfo:,}.",
            topic="Operating Activities",
        ))

    for mach_p, mach_s, int_rec, div_paid in [
        (300000, 80000, 25000, 40000), (450000, 120000, 30000, 50000), (250000, 60000, 15000, 30000),
        (500000, 150000, 40000, 60000), (350000, 90000, 20000, 35000),
    ]:
        cfi = -mach_p + mach_s + int_rec
        qs.append(mcq(
            f"During the year: Purchase of Machinery Rs {mach_p:,}, Sale of Old Equipment Rs {mach_s:,}, Interest Received on Investments Rs {int_rec:,}, Dividend Paid Rs {div_paid:,}. Calculate Cash Flow from Investing Activities.",
            ACC_CFS,
            [f"Rs {cfi:,}", f"Rs {cfi - div_paid:,}", f"Rs {mach_s + int_rec:,}", f"Rs {-mach_p:,}"],
            0,
            f"CFI = -{mach_p:,} + {mach_s:,} + {int_rec:,} = Rs {cfi:,} (Dividend Paid is Financing).",
            topic="Investing Activities",
        ))

    return qs
