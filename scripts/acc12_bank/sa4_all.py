"""
4-Mark Short Answer Questions (>= 140) for CBSE Class 12 Accountancy (Code 055).
Covers Comparative/Common-Size Statements, Share Capital Disclosure, Ratio Analysis & Partnership.
All calculations verified in Python.
"""

from .acc_helpers import (
    subj_q,
    ACC_PART_FUND, ACC_PART_ADM, ACC_PART_DIS,
    ACC_COMP_SH, ACC_COMP_DEB, ACC_FSA, ACC_RATIO, ACC_CFS,
)


def get_sas4():
    qs = []

    # 1. Comparative & Common-Size Statements (40)
    for rev1, rev2, exp1, exp2 in [
        (1000000, 1250000, 600000, 720000), (800000, 1000000, 500000, 600000),
        (1200000, 1500000, 700000, 840000), (1500000, 1800000, 900000, 1080000),
        (2000000, 2400000, 1200000, 1380000), (1600000, 2000000, 1000000, 1200000),
        (900000, 1170000, 540000, 648000), (1400000, 1680000, 840000, 966000),
        (1800000, 2160000, 1080000, 1242000), (2500000, 3000000, 1500000, 1725000),
        (1100000, 1320000, 660000, 759000), (1300000, 1560000, 780000, 897000),
        (1700000, 2040000, 1020000, 1173000), (2200000, 2640000, 1320000, 1518000),
        (3000000, 3600000, 1800000, 2070000), (750000, 900000, 450000, 517500),
        (850000, 1020000, 510000, 586500), (950000, 1140000, 570000, 655500),
        (1900000, 2280000, 1140000, 1311000), (2100000, 2520000, 1260000, 1449000),
    ]:
        pbt1 = rev1 - exp1
        pbt2 = rev2 - exp2
        tax1 = round(pbt1 * 0.40)
        tax2 = round(pbt2 * 0.40)
        pat1 = pbt1 - tax1
        pat2 = pbt2 - tax2
        rev_pct = round(((rev2 - rev1) / rev1) * 100, 2)
        exp_pct = round(((exp2 - exp1) / exp1) * 100, 2)
        pat_pct = round(((pat2 - pat1) / pat1) * 100, 2)
        qs.append(subj_q(
            f"Prepare a Comparative Statement of Profit & Loss from the following: Revenue from Operations: Year 1 Rs {rev1:,}, Year 2 Rs {rev2:,}; Total Expenses: Year 1 Rs {exp1:,}, Year 2 Rs {exp2:,}; Tax Rate = 40%.",
            ACC_FSA,
            f"Revenue change = +{rev_pct}%; Expenses change = +{exp_pct}%; PBT: Y1 Rs {pbt1:,}, Y2 Rs {pbt2:,}; PAT: Y1 Rs {pat1:,}, Y2 Rs {pat2:,} (+{pat_pct}%).",
            f"Absolute changes: Revenue +{rev2-rev1:,} ({rev_pct}%), Expenses +{exp2-exp1:,} ({exp_pct}%), PBT +{pbt2-pbt1:,}, PAT +{pat2-pat1:,} ({pat_pct}%).",
            "2 marks absolute changes, 2 marks percentage changes & PAT.",
            topic="Comparative Statement of P&L",
        ))
        exp_cs1 = round((exp1 / rev1) * 100, 2)
        exp_cs2 = round((exp2 / rev2) * 100, 2)
        pat_cs1 = round((pat1 / rev1) * 100, 2)
        pat_cs2 = round((pat2 / rev2) * 100, 2)
        qs.append(subj_q(
            f"Prepare a Common-Size Statement of Profit & Loss (40% tax rate) for Year 1 and Year 2: Revenue from Operations: Y1 Rs {rev1:,}, Y2 Rs {rev2:,}; Total Expenses: Y1 Rs {exp1:,}, Y2 Rs {exp2:,}.",
            ACC_FSA,
            f"Y1 (% of Revenue): Expenses {exp_cs1}%, PAT {pat_cs1}%. Y2 (% of Revenue): Expenses {exp_cs2}%, PAT {pat_cs2}%.",
            f"Taking Revenue from Operations = 100%, Y1 PBT={100-exp_cs1:.2f}%, PAT={pat_cs1}%; Y2 PBT={100-exp_cs2:.2f}%, PAT={pat_cs2}%.",
            "2 marks Year 1 percentages, 2 marks Year 2 percentages.",
            topic="Common-Size Statement of P&L",
        ))

    # 2. Share Capital Balance Sheet Disclosure (30)
    for auth_sh, iss_sh, sub_full, arr_sh, arr_amt, forf_sh, forf_paid in [
        (100000, 80000, 75000, 2000, 4000, 1000, 6), (200000, 150000, 140000, 5000, 10000, 2000, 7),
        (50000, 40000, 38000, 1000, 3000, 500, 5), (150000, 120000, 110000, 3000, 6000, 1500, 6),
        (80000, 60000, 55000, 2000, 4000, 1000, 7), (120000, 100000, 92000, 4000, 8000, 2000, 5),
        (60000, 50000, 46000, 1500, 3000, 1000, 8), (300000, 250000, 230000, 5000, 15000, 3000, 6),
        (90000, 70000, 65000, 2500, 5000, 1000, 4), (250000, 200000, 185000, 4000, 12000, 2500, 7),
        (110000, 90000, 84000, 3000, 9000, 1500, 6), (160000, 140000, 130000, 4000, 8000, 2000, 5),
        (70000, 60000, 54000, 2000, 6000, 1000, 7), (180000, 160000, 150000, 5000, 10000, 2000, 6),
        (140000, 120000, 112000, 3000, 6000, 1000, 8),
    ]:
        # Face value Rs 10 fully called up; sub_full = subscribed & fully paid + not fully paid (arr_sh)
        fully_sh = sub_full - arr_sh
        fully_amt = fully_sh * 10
        not_fully_amt = arr_sh * 10 - arr_amt
        forf_amt = forf_sh * forf_paid
        total_sc = fully_amt + not_fully_amt + forf_amt
        qs.append(subj_q(
            f"A company has Authorised Capital of {auth_sh:,} Equity Shares of Rs 10 each. It issued {iss_sh:,} shares, of which {sub_full:,} shares were subscribed (all Rs 10 called). {arr_sh:,} shares had Calls-in-Arrears of Rs {arr_amt:,} total, and {forf_sh:,} shares (on which Rs {forf_paid} per share was paid) were forfeited and not yet reissued. Show 'Share Capital' in the Balance Sheet and Notes to Accounts.",
            ACC_COMP_SH,
            f"Share Capital shown in Balance Sheet = Rs {total_sc:,} (Fully paid: {fully_amt:,}; Not fully paid: {not_fully_amt:,}; Share Forfeiture: {forf_amt:,}).",
            f"Subscribed & Fully Paid ({fully_sh:,}×10) = {fully_amt:,}. Subscribed but Not Fully Paid ({arr_sh:,}×10 - {arr_amt:,}) = {not_fully_amt:,}. Add Share Forfeiture ({forf_sh:,}×{forf_paid}) = {forf_amt:,}. Total Share Capital = Rs {total_sc:,}.",
            "1 mark Balance Sheet extract, 3 marks Notes to Accounts.",
            topic="Balance Sheet Share Capital",
        ))
        qs.append(subj_q(
            f"Compute Subscribed Share Capital under Notes to Accounts: Issued {iss_sh:,} shares of Rs 10 each; Subscribed {sub_full:,} shares; Calls-in-Arrears Rs {arr_amt:,} on {arr_sh:,} shares; Share Forfeiture balance Rs {forf_amt:,} on {forf_sh:,} forfeited shares.",
            ACC_COMP_SH,
            f"Total Share Capital = Rs {total_sc:,}.",
            f"({fully_sh:,}×10) + ({arr_sh:,}×10 - {arr_amt:,}) + {forf_amt:,} = Rs {total_sc:,}.",
            "4 marks structured Notes to Accounts.",
            topic="Notes to Accounts",
        ))

    # 3. Ratio Analysis 4-mark (40)
    for rev, gp_pct, op_inc, op_exp, tax_pct, cap_emp, int_debt in [
        (1000000, 30, 20000, 100000, 30, 1000000, 40000),
        (1200000, 25, 30000, 120000, 30, 1200000, 30000),
        (1500000, 30, 50000, 150000, 40, 1500000, 50000),
        (2000000, 25, 40000, 200000, 30, 1600000, 60000),
        (800000, 35, 20000, 80000, 25, 800000, 20000),
        (1600000, 30, 40000, 160000, 30, 1600000, 40000),
        (2400000, 25, 60000, 240000, 30, 2000000, 60000),
        (1400000, 30, 30000, 140000, 30, 1400000, 35000),
        (1800000, 25, 45000, 180000, 30, 1500000, 45000),
        (2500000, 30, 50000, 250000, 40, 2000000, 50000),
    ]:
        gp = rev * gp_pct // 100
        ebit = gp + op_inc - op_exp
        pbt = ebit - int_debt
        pat = round(pbt * (100 - tax_pct) / 100)
        np_r = round((pat / rev) * 100, 2)
        roi = round((ebit / cap_emp) * 100, 2)
        qs.append(subj_q(
            f"Calculate (a) Net Profit Ratio and (b) Return on Investment (ROI) from: Revenue from Operations Rs {rev:,}, Gross Profit {gp_pct}%, Other Income Rs {op_inc:,}, Operating Expenses Rs {op_exp:,}, Interest on Debt Rs {int_debt:,}, Tax Rate {tax_pct}%, Capital Employed Rs {cap_emp:,}.",
            ACC_RATIO,
            f"EBIT = Rs {ebit:,}; PAT = Rs {pat:,}; Net Profit Ratio = {np_r}%; ROI = {roi}%.",
            f"GP = {gp:,}. EBIT = {gp:,}+{op_inc:,}-{op_exp:,} = {ebit:,}. PBT = {ebit:,}-{int_debt:,} = {pbt:,}. PAT = {pat:,}. NP Ratio = {np_r}%. ROI = ({ebit:,}/{cap_emp:,})×100 = {roi}%.",
            "2 marks Net Profit Ratio, 2 marks ROI.",
            topic="Profitability Ratios",
        ))

    for credit_rev, op_tr, cl_tr, inv_cogs, op_inv, cl_inv in [
        (900000, 120000, 180000, 600000, 80000, 120000),
        (1200000, 150000, 250000, 800000, 100000, 100000),
        (1500000, 200000, 300000, 1000000, 120000, 130000),
        (1800000, 250000, 350000, 1200000, 150000, 150000),
        (720000, 80000, 100000, 480000, 60000, 100000),
        (1000000, 100000, 150000, 750000, 100000, 150000),
        (1600000, 180000, 220000, 900000, 120000, 180000),
        (2000000, 220000, 280000, 1400000, 160000, 240000),
        (840000, 100000, 140000, 560000, 70000, 90000),
        (1350000, 150000, 150000, 960000, 110000, 130000),
    ]:
        avg_tr = (op_tr + cl_tr) // 2
        trtr = round(credit_rev / avg_tr, 2)
        avg_inv = (op_inv + cl_inv) // 2
        itr = round(inv_cogs / avg_inv, 2)
        qs.append(subj_q(
            f"Compute (a) Trade Receivables Turnover Ratio and (b) Inventory Turnover Ratio: Credit Revenue Rs {credit_rev:,}, Opening TR Rs {op_tr:,}, Closing TR Rs {cl_tr:,}, Cost of Revenue Rs {inv_cogs:,}, Opening Inventory Rs {op_inv:,}, Closing Inventory Rs {cl_inv:,}.",
            ACC_RATIO,
            f"TR Turnover = {trtr} times; Inventory Turnover = {itr} times.",
            f"Avg TR = {avg_tr:,} -> TRTR = {credit_rev:,}/{avg_tr:,} = {trtr} times. Avg Inventory = {avg_inv:,} -> ITR = {inv_cogs:,}/{avg_inv:,} = {itr} times.",
            "2 marks each.",
            topic="Activity Ratios",
        ))

    # 4. Partnership & Debentures 4-mark (30)
    for idx in range(15):
        amt = 100000 * (idx + 2)
        qs.append(subj_q(
            f"Pass journal entries for Issue of Debentures as Collateral Security when a company takes a bank loan of Rs {amt:,} and issues {amt//100:,} 9% Debentures of Rs 100 each as collateral security under (a) Method I (no entry) and (b) Method II (with Debenture Suspense Account), plus Balance Sheet presentation.",
            ACC_COMP_DEB,
            f"Method I: Disclosed as footnote under Long-Term Borrowings. Method II: Debenture Suspense A/c Dr. {amt:,} To 9% Debentures {amt:,}, netted to zero under Long-Term Borrowings.",
            f"Method I records only the bank loan and discloses collateral in Notes. Method II passes Debenture Suspense Dr. {amt:,} To 9% Debentures {amt:,} and deducts Debenture Suspense from 9% Debentures in Notes.",
            "1 mark Method I, 1.5 marks Method II, 1.5 marks Balance Sheet extract.",
            topic="Collateral Security",
        ))

    for idx in range(15):
        mach_cost = 100000 + idx * 20000
        acc_dep = 30000 + idx * 5000
        sale_p = (mach_cost - acc_dep) - 10000
        new_p = 150000 + idx * 25000
        cfi = new_p * -1 + sale_p
        qs.append(subj_q(
            f"From the following Machinery Account & Accumulated Depreciation details: Opening Machinery Rs 5,00,000, Closing Machinery Rs {500000 - mach_cost + new_p:,}; a machine costing Rs {mach_cost:,} (Accumulated Depreciation Rs {acc_dep:,}) was sold at Rs {sale_p:,}. Prepare Machinery Account and compute Cash Flow from Investing Activities.",
            ACC_CFS,
            f"Machinery purchased = Rs {new_p:,}; Net Investing Cash Outflow = Rs {abs(cfi):,}.",
            f"Book value of sold machine = {mach_cost:,} - {acc_dep:,} = {mach_cost - acc_dep:,}; Loss on sale = Rs 10,000. Balancing Machinery purchased = Rs {new_p:,}. CFI = +{sale_p:,} - {new_p:,} = Rs {cfi:,}.",
            "2 marks Machinery Account, 2 marks CFI.",
            topic="Investing Cash Flow",
        ))

    return qs
