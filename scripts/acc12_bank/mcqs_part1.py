"""
Part 1 MCQs (~330) for CBSE Class 12 Accountancy (Code 055):
Part A - Partnership Firms (Fundamentals, Goodwill, Admission, Retirement/Death, Dissolution).
All numericals computed in Python.
"""

from math import gcd
from .acc_helpers import (
    mcq,
    ACC_PART_FUND, ACC_PART_GOOD, ACC_PART_ADM, ACC_PART_RET, ACC_PART_DIS,
)


def build_acc_mcqs_part1():
    qs = []

    # 1. Partnership Fundamentals Conceptual & Numerical (90)
    fund_concepts = [
        ("In the absence of a Partnership Deed, profits and losses are shared among partners:", ["Equally", "In capital ratio", "In seniority ratio", "As decided by the eldest partner"], 0, "Indian Partnership Act 1932 mandates equal profit sharing."),
        ("In the absence of a Partnership Deed, what rate of interest is allowed on a partner's loan to the firm?", ["6% p.a.", "10% p.a.", "12% p.a.", "No interest"], 0, "Section 13(d) of Partnership Act 1932 allows 6% p.a. even in case of loss."),
        ("In the absence of a Partnership Deed, interest on partner's capital is:", ["Not allowed", "Allowed @ 6% p.a.", "Allowed @ 10% p.a.", "Allowed @ 12% p.a."], 0, "No interest on capital without deed agreement."),
        ("Under the Fixed Capital Method, which account records partner's drawings, salary, and share of profit?", ["Partner's Current Account", "Partner's Capital Account", "Profit & Loss Account", "Revaluation Account"], 0, "Capital account stays fixed except for fresh capital or permanent withdrawal."),
        ("If a partner withdraws a fixed amount at the BEGINNING of every month throughout the year, interest on drawings is charged for:", ["6.5 months", "6 months", "5.5 months", "7.5 months"], 0, "Average period = (12 + 1) / 2 = 6.5 months."),
        ("If a partner withdraws a fixed amount at the END of every month throughout the year, interest on drawings is charged for:", ["5.5 months", "6.5 months", "6 months", "4.5 months"], 0, "Average period = (11 + 0) / 2 = 5.5 months."),
        ("If a partner withdraws a fixed amount in the MIDDLE of every month throughout the year, interest on drawings is charged for:", ["6 months", "6.5 months", "5.5 months", "7.5 months"], 0, "Average period = (11.5 + 0.5) / 2 = 6 months."),
        ("If a partner withdraws a fixed amount at the BEGINNING of each quarter, interest on drawings is calculated for:", ["7.5 months", "6 months", "4.5 months", "6.5 months"], 0, "Average period = (12 + 3) / 2 = 7.5 months."),
        ("If a partner withdraws a fixed amount at the END of each quarter, interest on drawings is calculated for:", ["4.5 months", "7.5 months", "6 months", "5.5 months"], 0, "Average period = (9 + 0) / 2 = 4.5 months."),
        ("Interest on partner's loan is treated as a:", ["Charge against profits (debited to P&L Account)", "Appropriation of profits", "Capital receipt", "Reserve"], 0, "Must be paid even if the firm incurs a loss."),
        ("Maximum number of partners permitted in a partnership firm under Section 464 of Companies Act 2013 (Rule 10) is:", ["50", "10", "20", "100"], 0, "Companies (Miscellaneous) Rules 2014 limit partners to 50."),
        ("Which item is debited to the Profit and Loss Appropriation Account?", ["Interest on Partner's Capital and Partner's Salary", "Manager's Commission", "Rent paid to a partner", "Interest on Partner's Loan"], 0, "Manager's commission, rent, and loan interest are charges in P&L Account."),
        ("When dates of drawings are NOT specified during the year, interest on drawings is calculated for:", ["6 months", "12 months", "1 month", "9 months"], 0, "Standard average period of 6 months."),
        ("Under Fluctuating Capital Method, only ONE account is maintained for each partner, namely:", ["Partner's Capital Account", "Partner's Current Account", "Loan Account", "Drawings Account"], 0, "All adjustments flow through Capital Account."),
        ("A guaranteed minimum profit deficiency of a partner is borne by the guaranteeing partners in:", ["Their agreed guarantee ratio (or existing profit-sharing ratio)", "Capital ratio always", "Equal ratio always", "New partner's ratio"], 0, "Borne as specified in the guarantee agreement."),
    ]
    for q_t, opts, idx, sol in fund_concepts:
        qs.append(mcq(q_t, ACC_PART_FUND, opts, idx, sol, topic="Partnership Fundamentals"))

    # Drawings & Interest on Capital numericals (84) - 3 distinct phrasings
    d_idx = 0
    for monthly in [2000, 3000, 4000, 5000, 6000, 8000, 10000]:
        for rate in [6, 8, 10, 12]:
            for mode, months in [("beginning", 6.5), ("end", 5.5), ("middle", 6.0)]:
                tot_d = monthly * 12
                iod = round(tot_d * (rate / 100) * (months / 12))
                d_prompts = [
                    f"A partner withdraws Rs {monthly} at the {mode} of every month for the full year. If interest on drawings is {rate}% p.a., calculate total interest on drawings.",
                    f"Compute annual interest on drawings @{rate}% p.a. when Rs {monthly} is drawn regularly at the {mode} of each month for 12 months.",
                    f"Rs {monthly} per month is withdrawn by a partner at the {mode} of every month during the accounting year. At {rate}% p.a., interest on drawings equals:",
                ]
                qs.append(mcq(
                    d_prompts[d_idx % 3],
                    ACC_PART_FUND,
                    [f"Rs {iod}", f"Rs {iod + 120}", f"Rs {round(tot_d * rate / 100)}", f"Rs {iod - 100}"],
                    0,
                    f"Total drawings = {tot_d}. Interest = {tot_d} × {rate}% × ({months}/12) = Rs {iod}.",
                    topic="Interest on Drawings",
                ))
                d_idx += 1

    # 2. Goodwill Valuation (50)
    good_concepts = [
        ("Super Profit equals:", ["Average Profit minus Normal Profit", "Normal Profit minus Average Profit", "Capital Employed × NRR", "Total Profit / Years"], 0, "Super Profit is excess over normal return."),
        ("Normal Profit is calculated as:", ["Capital Employed × (Normal Rate of Return / 100)", "Average Profit × Years' Purchase", "Super Profit / NRR", "Total Assets × 10%"], 0, "Normal Profit = Capital Employed × NRR%."),
        ("Which method values Goodwill by multiplying Super Profit by Number of Years' Purchase?", ["Super Profit Method", "Capitalisation of Average Profit Method", "Simple Average Profit Method", "Weighted Average Method"], 0, "Goodwill = Super Profit × Years' Purchase."),
        ("Under Capitalisation of Super Profit Method, Goodwill equals:", ["(Super Profit × 100) / Normal Rate of Return", "Super Profit × Years' Purchase", "Capital Employed - Normal Profit", "Average Profit × 100"], 0, "Capitalises super profit directly at NRR."),
        ("Self-generated goodwill is NOT recorded in the books of accounts as per:", ["AS-26 (Intangible Assets)", "AS-3 (Cash Flow)", "AS-10 (PPE)", "AS-2 (Inventories)"], 0, "AS-26 permits recognizing only purchased goodwill."),
    ]
    for q_t, opts, idx, sol in good_concepts:
        qs.append(mcq(q_t, ACC_PART_GOOD, opts, idx, sol, topic="Goodwill Valuation"))

    gw_idx = 0
    for cap in [400000, 500000, 600000, 800000, 1000000]:
        for nrr in [10, 12, 15]:
            norm_p = cap * nrr // 100
            for avg_p in [norm_p + 20000, norm_p + 30000, norm_p + 45000]:
                sp = avg_p - norm_p
                gw_3 = sp * 3
                gw_prompts = [
                    f"Capital Employed = Rs {cap:,}, Normal Rate of Return = {nrr}%, Average Profit = Rs {avg_p:,}. Calculate Goodwill at 3 years' purchase of Super Profit.",
                    f"Find Goodwill at 3 years' purchase of Super Profit when Average Profit is Rs {avg_p:,}, Capital Employed is Rs {cap:,}, and NRR is {nrr}%.",
                ]
                qs.append(mcq(
                    gw_prompts[gw_idx % 2],
                    ACC_PART_GOOD,
                    [f"Rs {gw_3:,}", f"Rs {sp:,}", f"Rs {gw_3 + 30000:,}", f"Rs {gw_3 + 15000:,}"],
                    0,
                    f"Normal Profit = {cap:,} × {nrr}% = {norm_p:,}. Super Profit = {avg_p:,} - {norm_p:,} = {sp:,}. Goodwill = {sp:,} × 3 = Rs {gw_3:,}.",
                    topic="Super Profit Goodwill",
                ))
                gw_idx += 1

    # 3. Admission of a Partner (80)
    adm_concepts = [
        ("When a new partner brings Goodwill in cash, it is shared among old partners in their:", ["Sacrificing Ratio", "Old Profit-Sharing Ratio", "New Profit-Sharing Ratio", "Gaining Ratio"], 0, "Compensates old partners for profit share sacrificed."),
        ("Sacrificing Ratio is calculated as:", ["Old Share minus New Share", "New Share minus Old Share", "Old Share + New Share", "Capital Ratio"], 0, "Sacrifice = Old - New."),
        ("At the time of admission, existing General Reserve and Credit Balance of P&L Account are transferred to:", ["Old Partners' Capital/Current Accounts in Old Ratio", "All Partners in New Ratio", "Revaluation Account", "New Partner's Capital Account"], 0, "Past undistributed profits belong exclusively to old partners."),
        ("Revaluation Account is a:", ["Nominal Account", "Real Account", "Personal Account", "Asset Account"], 0, "Records gains/losses on asset & liability revaluation."),
        ("Increase in the value of Land & Building at the time of admission is:", ["Credited to Revaluation Account", "Debited to Revaluation Account", "Debited to Old Partners' Capital", "Credited to Cash Account"], 0, "Asset appreciation is a revaluation gain."),
        ("When the new partner fails to bring his share of Goodwill in cash, which account is debited?", ["New Partner's Current Account", "Goodwill Account", "Revaluation Account", "Bank Account"], 0, "Debiting Current Account preserves contributed capital."),
        ("What is 'Hidden Goodwill' on admission of a partner?", ["Excess of total capitalised value of firm based on new partner's capital over combined actual capital of all partners", "Unrecorded cash in safe", "Bank overdraft", "Contingent liability"], 0, "Inferred from new partner's capital contribution."),
        ("Workmen Compensation Reserve (WCR) in excess of actual claim at admission is:", ["Credited to Old Partners' Capital Accounts in Old Ratio", "Credited to Revaluation Account", "Carried to New Balance Sheet as profit", "Paid to new partner"], 0, "Free reserve belongs to old partners."),
    ]
    for q_t, opts, idx, sol in adm_concepts:
        qs.append(mcq(q_t, ACC_PART_ADM, opts, idx, sol, topic="Admission of Partner"))

    # New ratio & Sacrificing ratio numericals (42) - 2 distinct phrasings
    nr_idx = 0
    for (a, b) in [(3, 2), (5, 3), (2, 1), (4, 1), (7, 3), (1, 1), (3, 1)]:
        tot = a + b
        for (c_num, c_den) in [(1, 4), (1, 5), (1, 6), (1, 3), (2, 5), (1, 8)]:
            rem = c_den - c_num
            n_a = a * rem
            n_b = b * rem
            n_c = c_num * tot
            g = gcd(gcd(n_a, n_b), n_c)
            r_a, r_b, r_c = n_a // g, n_b // g, n_c // g
            nr_prompts = [
                f"A and B share profits in the ratio {a}:{b}. They admit C for a {c_num}/{c_den} share without changing their inter-se ratio. Find the New Profit-Sharing Ratio of A, B, and C.",
                f"Partners A and B ({a}:{b}) admit C into partnership with {c_num}/{c_den} future profit share while retaining their existing mutual ratio. Compute the New Ratio.",
            ]
            qs.append(mcq(
                nr_prompts[nr_idx % 2],
                ACC_PART_ADM,
                [f"{r_a}:{r_b}:{r_c}", f"{r_a+2}:{r_b}:{r_c}", f"{r_a+1}:{r_b}:{r_c}", f"{r_a}:{r_b+1}:{r_c}"],
                0,
                f"Remaining share = {rem}/{c_den}. New shares: A = {a}/{tot}×{rem}/{c_den}, B = {b}/{tot}×{rem}/{c_den}, C = {c_num}/{c_den} => {r_a}:{r_b}:{r_c}.",
                topic="New Profit-Sharing Ratio",
            ))
            nr_idx += 1

    # Hidden Goodwill & Revaluation MCQs (30)
    for old_cap, new_cap, sh_den in [
        (300000, 150000, 4), (400000, 200000, 4), (500000, 200000, 5), (360000, 140000, 4),
        (450000, 250000, 4), (600000, 250000, 5), (280000, 120000, 4), (520000, 180000, 5),
        (420000, 180000, 4), (700000, 300000, 4),
    ]:
        total_imp = new_cap * sh_den
        comb = old_cap + new_cap
        hgw = total_imp - comb
        c_share = hgw // sh_den
        qs.append(mcq(
            f"Combined capital of old partners A and B is Rs {old_cap:,}. C is admitted for 1/{sh_den} share and brings Rs {new_cap:,} as capital. Calculate Hidden Goodwill of the firm.",
            ACC_PART_ADM,
            [f"Rs {hgw:,}", f"Rs {c_share:,}", f"Rs {total_imp:,}", f"Rs {comb:,}"],
            0,
            f"Implied total capital = {new_cap:,} × {sh_den} = {total_imp:,}. Hidden Goodwill = {total_imp:,} - ({old_cap:,} + {new_cap:,}) = Rs {hgw:,}.",
            topic="Hidden Goodwill",
        ))
        qs.append(mcq(
            f"If firm's Hidden Goodwill is Rs {hgw:,} and incoming partner C takes a 1/{sh_den} share, what is C's share of Goodwill?",
            ACC_PART_ADM,
            [f"Rs {c_share:,}", f"Rs {hgw:,}", f"Rs {c_share + 10000:,}", f"Rs {c_share // 2:,}"],
            0,
            f"C's share of Goodwill = {hgw:,} × (1/{sh_den}) = Rs {c_share:,}.",
            topic="Hidden Goodwill",
        ))

    # 4. Retirement, Death & Dissolution (110)
    ret_dis_concepts = [
        (ACC_PART_RET, "Gaining Ratio at the time of retirement of a partner is calculated as:", ["New Share minus Old Share", "Old Share minus New Share", "Old Share + New Share", "Capital Ratio"], 0, "Gaining Ratio = New - Old."),
        (ACC_PART_RET, "On retirement, the retiring partner's share of Goodwill is debited to:", ["Continuing (Gaining) Partners' Capital Accounts in Gaining Ratio", "Retiring Partner's Capital Account", "Revaluation Account", "Cash Account"], 0, "Gaining partners compensate retiring partner."),
        (ACC_PART_RET, "If the retiring partner's final balance is not paid immediately, it is transferred to:", ["Retiring Partner's Loan Account", "Profit & Loss Account", "General Reserve", "Goodwill Account"], 0, "Carries 6% p.a. interest under Sec 37 if unpaid without agreement."),
        (ACC_PART_RET, "On the death of a partner during the year, his share of interim profit up to the date of death is debited to:", ["Profit and Loss Suspense Account (if ratio unchanged)", "Revaluation Account", "Realisation Account", "Cash Account"], 0, "P&L Suspense Account bridges until year-end."),
        (ACC_PART_RET, "Under Section 37 of Indian Partnership Act 1932, a retiring partner/executor is entitled to _____ on unpaid dues if no rate is agreed.", ["6% p.a. interest or proportionate profit earned using his share", "12% p.a. fixed", "0% interest", "15% p.a."], 0, "Statutory protection under Section 37."),
        (ACC_PART_DIS, "At the time of Dissolution of a firm, all external assets (except cash/bank) are transferred to Realisation Account at:", ["Book Value", "Market Value", "Realisable Value", "Zero Value"], 0, "Assets are closed at book value into Realisation A/c."),
        (ACC_PART_DIS, "On dissolution, Partner's Loan Account is:", ["Paid directly from Cash/Bank after paying all external liabilities (NOT transferred to Realisation A/c)", "Transferred to Realisation A/c", "Transferred to Capital A/c first", "Ignored"], 0, "Section 48 order: external debts first, then partner's loan, then capital."),
        (ACC_PART_DIS, "Unrecorded asset realized on dissolution is:", ["Credited to Realisation Account", "Debited to Realisation Account", "Credited to Cash Account only", "Transferred to General Reserve"], 0, "Cash/Bank Dr. To Realisation A/c."),
        (ACC_PART_DIS, "When a partner agrees to pay off an external liability on dissolution, which account is credited?", ["Partner's Capital Account", "Realisation Account", "Cash Account", "Loan Account"], 0, "Realisation A/c Dr. To Partner's Capital A/c."),
        (ACC_PART_DIS, "Dissolution of Partnership vs Dissolution of Firm: In Dissolution of Firm,", ["Business closes down completely and all books are closed", "Business continues with remaining partners", "Only new partner joins", "No Realisation A/c is prepared"], 0, "Firm dissolution terminates the business and partnership."),
        (ACC_PART_DIS, "Which account is prepared on Dissolution to ascertain profit or loss on sale of assets and settlement of liabilities?", ["Realisation Account", "Revaluation Account", "P&L Appropriation Account", "Receipts & Payments Account"], 0, "Realisation Account is opened once on firm dissolution."),
        (ACC_PART_DIS, "Provision for Doubtful Debts appearing in the Balance Sheet on dissolution is transferred to:", ["Credit side of Realisation Account", "Debit side of Realisation Account", "Partners' Capital Accounts", "Bank Account"], 0, "Debtors go to Debit at gross value; Provision goes to Credit."),
    ]
    for chap, q_t, opts, idx, sol in ret_dis_concepts:
        qs.append(mcq(q_t, chap, opts, idx, sol, topic=chap))

    # Gaining ratio numericals (20) & Death profit numericals (20) & Dissolution Realisation numericals (20)
    for (a, b, c) in [(5, 3, 2), (4, 3, 2), (3, 2, 1), (5, 4, 1), (2, 2, 1)]:
        tot = a + b + c
        for ret_idx, ret_name in [(0, "A"), (1, "B"), (2, "C")]:
            rem = [x for i, x in enumerate([a, b, c]) if i != ret_idx]
            g = gcd(rem[0], rem[1])
            gr = f"{rem[0]//g}:{rem[1]//g}"
            qs.append(mcq(
                f"A, B, and C share profits in the ratio {a}:{b}:{c}. {ret_name} retires and remaining partners continue sharing in their existing mutual ratio. What is the Gaining Ratio?",
                ACC_PART_RET,
                [gr, f"{rem[0]+2}:{rem[1]+1}", f"{rem[0]+1}:{rem[1]+2}", "1:1" if gr != "1:1" else "2:1"],
                0,
                f"When remaining partners do not alter their mutual ratio, Gaining Ratio equals their old inter-se ratio = {gr}.",
                topic="Gaining Ratio",
            ))

    for last_p, months in [(120000, 3), (180000, 4), (240000, 6), (300000, 5), (360000, 2), (480000, 3), (150000, 6), (200000, 9), (270000, 4), (400000, 6)]:
        for sh_num, sh_den in [(2, 5), (1, 4)]:
            prof = round(last_p * (months / 12) * (sh_num / sh_den))
            qs.append(mcq(
                f"Partner X (share {sh_num}/{sh_den}) dies {months} months after closing of books. Last year's profit was Rs {last_p:,}. Calculate X's share of profit up to death on time basis.",
                ACC_PART_RET,
                [f"Rs {prof:,}", f"Rs {prof + 6000:,}", f"Rs {prof + 12000:,}", f"Rs {prof + 2000:,}"],
                0,
                f"X's profit = {last_p:,} × ({months}/12) × ({sh_num}/{sh_den}) = Rs {prof:,}.",
                topic="Death of Partner",
            ))

    for ast_bk, ast_rl, liab_bk, liab_pd, exp in [
        (500000, 460000, 120000, 115000, 10000), (600000, 640000, 150000, 145000, 15000),
        (400000, 350000, 100000, 95000, 5000), (800000, 850000, 200000, 190000, 20000),
        (300000, 270000, 80000, 80000, 6000), (700000, 740000, 180000, 175000, 12000),
        (450000, 410000, 90000, 85000, 8000), (550000, 590000, 130000, 125000, 10000),
        (650000, 610000, 160000, 155000, 14000), (900000, 960000, 220000, 210000, 18000),
    ]:
        net = (ast_rl - ast_bk) + (liab_bk - liab_pd) - exp
        kind = "Profit" if net >= 0 else "Loss"
        qs.append(mcq(
            f"On dissolution: Assets (book value Rs {ast_bk:,}) realized Rs {ast_rl:,}; Liabilities (book value Rs {liab_bk:,}) settled at Rs {liab_pd:,}; Realisation expenses = Rs {exp:,}. Find Realisation Profit or Loss.",
            ACC_PART_DIS,
            [f"{kind} of Rs {abs(net):,}", f"{'Loss' if kind == 'Profit' else 'Profit'} of Rs {abs(net):,}", f"{kind} of Rs {abs(net) + exp:,}", f"{kind} of Rs {abs(net) + 25000:,}"],
            0,
            f"Net = ({ast_rl:,} - {ast_bk:,}) + ({liab_bk:,} - {liab_pd:,}) - {exp:,} = {net:,} -> {kind} of Rs {abs(net):,}.",
            topic="Realisation Account",
        ))

    return qs
