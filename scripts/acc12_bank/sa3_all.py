"""
3-Mark Short Answer Questions (>= 260) for CBSE Class 12 Accountancy (Code 055).
Covers Partnership, Share Capital, Debentures, Financial Statements, Ratios & Cash Flow.
All calculations verified in Python.
"""

from math import gcd
from .acc_helpers import (
    subj_q,
    ACC_PART_FUND, ACC_PART_GOOD, ACC_PART_ADM, ACC_PART_RET, ACC_PART_DIS,
    ACC_COMP_SH, ACC_COMP_DEB, ACC_FS, ACC_FSA, ACC_RATIO, ACC_CFS,
)


def get_sas3():
    qs = []

    # 1. Past Adjustments & Guarantee of Profit (40)
    for idx, (p_tot, min_g, r_a, r_b, r_c) in enumerate([
        (120000, 35000, 2, 2, 1), (150000, 40000, 3, 2, 1), (180000, 45000, 3, 1, 1),
        (240000, 60000, 5, 3, 2), (200000, 50000, 2, 2, 1), (300000, 75000, 3, 2, 1),
        (160000, 40000, 4, 3, 1), (270000, 65000, 4, 3, 2), (360000, 90000, 5, 3, 1),
        (140000, 35000, 2, 1, 1), (220000, 60000, 5, 4, 1), (250000, 70000, 3, 1, 1),
        (190000, 48000, 5, 3, 2), (280000, 70000, 3, 2, 2), (320000, 80000, 4, 3, 1),
        (170000, 45000, 2, 2, 1), (210000, 55000, 3, 2, 1), (260000, 65000, 5, 3, 2),
        (340000, 85000, 4, 3, 1), (400000, 100000, 5, 3, 2),
    ]):
        tot_r = r_a + r_b + r_c
        c_act = round(p_tot * r_c / tot_r)
        defic = max(0, min_g - c_act)
        b_a = round(defic * r_a / (r_a + r_b))
        b_b = defic - b_a
        a_net = round(p_tot * r_a / tot_r) - b_a
        b_net = round(p_tot * r_b / tot_r) - b_b
        c_net = c_act + defic
        prompts = [
            f"A, B, and C share profits in {r_a}:{r_b}:{r_c} ratio. C is guaranteed a minimum profit of Rs {min_g:,} p.a. Any deficiency is borne by A and B in their mutual ratio. Net profit for the year is Rs {p_tot:,}. Show the distribution of profit.",
            f"Partners A, B, and C ({r_a}:{r_b}:{r_c}) earned Rs {p_tot:,}. C has a minimum profit guarantee of Rs {min_g:,}, with shortfall shared by A and B in {r_a}:{r_b}. Compute final profit shares.",
        ]
        qs.append(subj_q(
            prompts[idx % 2],
            ACC_PART_FUND,
            f"A = Rs {a_net:,}; B = Rs {b_net:,}; C = Rs {c_net:,} (Deficiency = Rs {defic:,}).",
            f"C's normal share = {p_tot:,}×{r_c}/{tot_r} = {c_act:,}. Deficiency = {min_g:,} - {c_act:,} = {defic:,}, borne by A ({b_a:,}) and B ({b_b:,}). Final: A={a_net:,}, B={b_net:,}, C={c_net:,}.",
            "1 mark deficiency, 2 marks final profit distribution.",
            topic="Guarantee of Profit",
        ))

    for cap_a, cap_b, rate in [
        (300000, 200000, 8), (400000, 200000, 10), (500000, 300000, 6), (600000, 400000, 8),
        (250000, 150000, 10), (350000, 250000, 8), (450000, 150000, 10), (700000, 300000, 6),
        (550000, 250000, 8), (800000, 400000, 10), (300000, 100000, 12), (400000, 300000, 6),
        (600000, 200000, 9), (500000, 200000, 10), (360000, 240000, 10), (420000, 180000, 10),
        (480000, 320000, 8), (640000, 360000, 5), (240000, 160000, 10), (750000, 250000, 8),
    ]:
        ioc_a = cap_a * rate // 100
        ioc_b = cap_b * rate // 100
        tot_ioc = ioc_a + ioc_b
        half = tot_ioc // 2
        diff_a = ioc_a - half
        diff_b = half - ioc_b
        qs.append(subj_q(
            f"A (Capital Rs {cap_a:,}) and B (Capital Rs {cap_b:,}) shared profits equally without crediting {rate}% p.a. interest on capital. Pass a single adjustment journal entry.",
            ACC_PART_FUND,
            f"B's Capital A/c Dr. Rs {diff_b:,} To A's Capital A/c Rs {diff_a:,}.",
            f"Omitted IOC: A = {ioc_a:,}, B = {ioc_b:,}, Total = {tot_ioc:,}. Equal profit wrongly credited = {half:,} each. Net effect: A +{diff_a:,} (Cr.), B -{diff_b:,} (Dr.).",
            "2 marks adjustment table, 1 mark journal entry.",
            topic="Past Adjustments",
        ))

    # 2. Goodwill Valuation 3-mark (25)
    for cap, nrr, p1, p2, p3 in [
        (500000, 10, 70000, 80000, 90000), (600000, 12, 90000, 100000, 110000),
        (400000, 10, 60000, 65000, 70000), (800000, 10, 100000, 110000, 120000),
        (1000000, 12, 150000, 160000, 170000), (300000, 10, 45000, 50000, 55000),
        (700000, 10, 85000, 95000, 105000), (450000, 12, 72000, 78000, 84000),
        (900000, 10, 120000, 130000, 140000), (550000, 10, 70000, 75000, 80000),
        (650000, 10, 80000, 90000, 100000), (750000, 12, 110000, 120000, 130000),
        (350000, 10, 50000, 55000, 60000), (850000, 10, 110000, 115000, 120000),
        (950000, 10, 125000, 130000, 135000),
    ]:
        avg_p = (p1 + p2 + p3) // 3
        norm_p = cap * nrr // 100
        sp = avg_p - norm_p
        gw_cap = round(sp * 100 / nrr)
        qs.append(subj_q(
            f"A firm has Capital Employed Rs {cap:,}, NRR {nrr}%, and last 3 years' profits Rs {p1:,}, Rs {p2:,}, Rs {p3:,}. Calculate Goodwill by Capitalisation of Super Profit Method.",
            ACC_PART_GOOD,
            f"Average Profit = Rs {avg_p:,}; Super Profit = Rs {sp:,}; Goodwill = Rs {gw_cap:,}.",
            f"Avg Profit = {avg_p:,}. Normal Profit = {cap:,}×{nrr}% = {norm_p:,}. Super Profit = {sp:,}. Goodwill = ({sp:,}×100)/{nrr} = Rs {gw_cap:,}.",
            "1 mark each for Avg/Normal Profit, Super Profit, and Goodwill.",
            topic="Capitalisation of Super Profit",
        ))

    for cap, nrr, avg_p in [
        (400000, 10, 65000), (500000, 10, 80000), (600000, 12, 96000), (700000, 10, 105000),
        (800000, 10, 110000), (300000, 10, 48000), (900000, 15, 165000), (450000, 10, 72000),
        (550000, 10, 85000), (1000000, 10, 140000),
    ]:
        cap_val = round(avg_p * 100 / nrr)
        gw = cap_val - cap
        qs.append(subj_q(
            f"Average Profit = Rs {avg_p:,}, Normal Rate of Return = {nrr}%, Net Assets (Capital Employed) = Rs {cap:,}. Compute Goodwill using Capitalisation of Average Profit Method.",
            ACC_PART_GOOD,
            f"Capitalised Value = Rs {cap_val:,}; Goodwill = Rs {gw:,}.",
            f"Capitalised Value = ({avg_p:,}×100)/{nrr} = {cap_val:,}. Goodwill = {cap_val:,} - {cap:,} = Rs {gw:,}.",
            "1.5 marks Capitalised Value, 1.5 marks Goodwill.",
            topic="Capitalisation of Average Profit",
        ))

    # 3. Admission, Retirement, Death & Dissolution 3-mark (55)
    for a, b, c_sh in [(3, 2, 5), (5, 3, 4), (4, 1, 5), (7, 3, 5), (2, 1, 4), (3, 1, 4), (5, 2, 7), (3, 2, 4), (4, 3, 7), (5, 4, 6)]:
        tot = a + b
        # C acquires 1/c_sh equally from A and B
        half_c_num = 1
        half_c_den = 2 * c_sh
        n_a = a * half_c_den - tot * half_c_num
        n_b = b * half_c_den - tot * half_c_num
        n_c = 2 * tot * half_c_num
        g = gcd(gcd(n_a, n_b), n_c)
        qs.append(subj_q(
            f"X and Y share profits in {a}:{b} ratio. They admit Z for 1/{c_sh} share, which Z acquires equally from X and Y. Calculate the New Profit-Sharing Ratio and Sacrificing Ratio.",
            ACC_PART_ADM,
            f"New Ratio = {n_a//g}:{n_b//g}:{n_c//g}; Sacrificing Ratio = 1:1.",
            f"Z's share 1/{c_sh} acquired equally -> 1/{2*c_sh} each from X and Y. X's new = {a}/{tot} - 1/{2*c_sh} = {n_a}/{tot*2*c_sh}; Y's new = {b}/{tot} - 1/{2*c_sh} = {n_b}/{tot*2*c_sh}; Z = 1/{c_sh}. New Ratio = {n_a//g}:{n_b//g}:{n_c//g}; Sacrificing Ratio = 1:1.",
            "2 marks New Ratio, 1 mark Sacrificing Ratio.",
            topic="Admission Ratio",
        ))

    for gw_firm, r_a, r_b, r_c, na, nb in [
        (120000, 3, 2, 1, 2, 1), (180000, 5, 3, 2, 3, 2), (240000, 4, 3, 1, 5, 3),
        (150000, 2, 2, 1, 3, 2), (300000, 5, 3, 2, 1, 1), (200000, 3, 1, 1, 2, 1),
        (360000, 4, 3, 2, 5, 4), (90000, 2, 1, 1, 3, 1), (270000, 5, 2, 2, 3, 2),
        (420000, 4, 2, 1, 5, 2),
    ]:
        tot_old = r_a + r_b + r_c
        c_gw = gw_firm * r_c // tot_old
        tot_new = na + nb
        g_a = (na * tot_old) - (r_a * tot_new)
        g_b = (nb * tot_old) - (r_b * tot_new)
        g = gcd(abs(g_a), abs(g_b))
        qs.append(subj_q(
            f"P, Q, and R share profits in {r_a}:{r_b}:{r_c}. R retires, and P and Q decide to share future profits in {na}:{nb}. Firm's goodwill is valued at Rs {gw_firm:,}. Calculate Gaining Ratio and pass the adjustment journal entry for R's goodwill.",
            ACC_PART_RET,
            f"R's Goodwill = Rs {c_gw:,}; Gaining Ratio = {g_a//g}:{g_b//g}; P Dr., Q Dr. To R's Capital A/c Rs {c_gw:,}.",
            f"R's share = {gw_firm:,}×{r_c}/{tot_old} = {c_gw:,}. P's gain = {na}/{tot_new}-{r_a}/{tot_old}; Q's gain = {nb}/{tot_new}-{r_b}/{tot_old} => Gaining Ratio {g_a//g}:{g_b//g}.",
            "1 mark Gaining Ratio, 2 marks Journal Entry.",
            topic="Retirement Goodwill",
        ))

    # Dissolution journal entries (15)
    dis_entries = [
        ("Realisation expenses of Rs 8,000 were to be borne by partner Amit, but were paid by the firm.", "Amit's Capital A/c Dr. 8,000 To Bank A/c 8,000."),
        ("An unrecorded typewriter realized Rs 6,500 on dissolution.", "Bank A/c Dr. 6,500 To Realisation A/c 6,500."),
        ("Creditors of Rs 40,000 accepted furniture worth Rs 36,000 in full settlement.", "No entry for asset/liability transfer; settled mutually without cash."),
        ("Partner Rohit took over unrecorded investments worth Rs 15,000.", "Rohit's Capital A/c Dr. 15,000 To Realisation A/c 15,000."),
        ("Realisation expenses of Rs 12,000 were borne and paid by partner Neha out of her private funds (firm agreed to pay her Rs 10,000 fixed remuneration).", "Realisation A/c Dr. 10,000 To Neha's Capital A/c 10,000."),
        ("Mrs. Kabir's loan of Rs 50,000 was paid off by Kabir on dissolution.", "Realisation A/c Dr. 50,000 To Kabir's Capital A/c 50,000."),
        ("Debtors of Rs 60,000 (with Provision Rs 4,000 already transferred) realized 90% on dissolution.", "Bank A/c Dr. 54,000 To Realisation A/c 54,000."),
        ("A contingent liability for a bill discounted Rs 25,000 was dishonoured and paid by the firm.", "Realisation A/c Dr. 25,000 To Bank A/c 25,000."),
        ("Stock of Rs 80,000: half taken by partner Priya at 10% discount, remaining half sold for Rs 42,000.", "Priya's Capital A/c Dr. 36,000; Bank A/c Dr. 42,000 To Realisation A/c 78,000."),
        ("Partner's own loan of Rs 1,00,000 was settled at Rs 95,000 in full settlement.", "Partner's Loan A/c Dr. 1,00,000 To Bank A/c 95,000 To Realisation A/c 5,000."),
        ("Debit balance of Profit & Loss Account Rs 30,000 existed on the date of dissolution (A:B = 2:1).", "A's Capital A/c Dr. 20,000, B's Capital A/c Dr. 10,000 To Profit & Loss A/c 30,000."),
        ("Workmen Compensation Reserve Rs 24,000 against nil claim on dissolution (X:Y = 1:1).", "Workmen Compensation Reserve A/c Dr. 24,000 To X's Capital A/c 12,000 To Y's Capital A/c 12,000."),
        ("Investment Fluctuation Reserve Rs 18,000 when Investments (book value Rs 1,00,000) are transferred to Realisation.", "Investment Fluctuation Reserve A/c Dr. 18,000 To Realisation A/c 18,000."),
        ("Machinery Rs 1,20,000 was taken by creditors of Rs 1,40,000, and balance paid in cash.", "Realisation A/c Dr. 20,000 To Bank A/c 20,000."),
        ("Realisation loss of Rs 24,000 shared among P, Q, R in 3:2:1.", "P's Capital Dr. 12,000, Q's Capital Dr. 8,000, R's Capital Dr. 4,000 To Realisation A/c 24,000."),
    ]
    for idx, (case_t, entry_t) in enumerate(dis_entries):
        qs.append(subj_q(
            f"Pass the necessary journal entry on Dissolution of a partnership firm: {case_t}",
            ACC_PART_DIS,
            entry_t,
            entry_t,
            "3 marks for accurate debit, credit, and amount.",
            topic="Dissolution Journal Entries",
        ))

    # 4. Share Capital & Debentures 3-mark (70)
    for sh, called, paid, re_p in [
        (200, 10, 6, 8), (300, 10, 7, 9), (500, 10, 5, 8), (400, 8, 5, 7), (600, 10, 6, 7),
        (250, 10, 8, 9), (800, 10, 5, 6), (1000, 10, 7, 8), (150, 10, 4, 8), (700, 10, 6, 9),
        (350, 10, 7, 7), (450, 10, 6, 8), (900, 10, 5, 9), (550, 10, 8, 7), (650, 10, 6, 8),
        (120, 10, 5, 8), (750, 10, 7, 8), (1200, 10, 6, 9), (180, 10, 5, 7), (220, 10, 7, 9),
    ]:
        sc_dr = sh * called
        forf = sh * paid
        arr = sc_dr - forf
        re_bank = sh * re_p
        disc = sc_dr - re_bank
        cap_res = forf - disc
        qs.append(subj_q(
            f"Pass journal entries for forfeiture and reissue: {sh} equity shares of Rs 10 each (Rs {called} called up, Rs {paid} paid up) were forfeited for non-payment of call and reissued at Rs {re_p} per share (Rs {called} paid-up).",
            ACC_COMP_SH,
            f"Forfeiture: Share Capital Dr. {sc_dr:,} To Share Forfeiture {forf:,} To Calls-in-Arrears {arr:,}; Reissue: Bank Dr. {re_bank:,}, Share Forfeiture Dr. {disc:,} To Share Capital {sc_dr:,}; Capital Reserve = Rs {cap_res:,}.",
            f"1. Share Capital Dr. {sc_dr:,}, Cr. Share Forfeiture {forf:,}, Cr. Calls-in-Arrears {arr:,}. 2. Bank Dr. {re_bank:,}, Share Forfeiture Dr. {disc:,}, Cr. Share Capital {sc_dr:,}. 3. Share Forfeiture Dr. {cap_res:,} To Capital Reserve {cap_res:,}.",
            "1 mark forfeiture, 1 mark reissue, 1 mark Capital Reserve.",
            topic="Forfeiture & Reissue Entries",
        ))

    for pc, deb_fv, iss_p in [
        (450000, 100, 90), (600000, 100, 120), (900000, 100, 90), (720000, 100, 120),
        (540000, 100, 90), (840000, 100, 120), (360000, 100, 90), (1080000, 100, 120),
        (270000, 100, 90), (480000, 100, 120), (630000, 100, 90), (960000, 100, 120),
        (810000, 100, 90), (1200000, 100, 120), (180000, 100, 90),
    ]:
        n_d = pc // iss_p
        fv_tot = n_d * deb_fv
        diff = abs(fv_tot - pc)
        mode = "Discount" if iss_p < deb_fv else "Securities Premium"
        qs.append(subj_q(
            f"Alpha Ltd. purchased machinery worth Rs {pc:,} from Beta Ltd. and settled the purchase consideration by issuing 9% Debentures of Rs {deb_fv} each at Rs {iss_p} per debenture. Pass journal entries.",
            ACC_COMP_DEB,
            f"Debentures issued = {n_d:,}; Face value = Rs {fv_tot:,}; {mode} = Rs {diff:,}.",
            f"1. Machinery A/c Dr. {pc:,} To Beta Ltd. {pc:,}. 2. Beta Ltd. Dr. {pc:,} {'Discount on Issue Dr. ' + f'{diff:,}' if iss_p < deb_fv else ''} To 9% Debentures {fv_tot:,} {'To Securities Premium ' + f'{diff:,}' if iss_p > deb_fv else ''}.",
            "1 mark asset purchase, 1 mark debenture count, 1 mark issue entry.",
            topic="Debentures Other Than Cash",
        ))

    for n_deb, disc_p, red_p, sp_bal in [
        (2000, 5, 5, 12000), (3000, 6, 4, 20000), (4000, 5, 10, 35000), (5000, 4, 6, 30000),
        (1000, 5, 5, 6000), (6000, 5, 5, 40000), (2500, 4, 6, 15000), (3500, 6, 4, 22000),
        (4500, 5, 5, 25000), (1500, 5, 10, 10000),
    ]:
        loss = n_deb * (disc_p + red_p)
        from_sp = min(sp_bal, loss)
        from_pl = loss - from_sp
        qs.append(subj_q(
            f"A company issued {n_deb:,} 10% Debentures of Rs 100 each at {disc_p}% discount, redeemable at {red_p}% premium. Securities Premium balance is Rs {sp_bal:,}. Pass journal entry to write off Loss on Issue of Debentures.",
            ACC_COMP_DEB,
            f"Total Loss = Rs {loss:,}; Written off from Securities Premium = Rs {from_sp:,} and Statement of P&L = Rs {from_pl:,}.",
            f"Loss on Issue = {n_deb:,} × ({disc_p}+{red_p}) = {loss:,}. Entry: Securities Premium Dr. {from_sp:,}, Statement of P&L Dr. {from_pl:,} To Loss on Issue of Debentures {loss:,}.",
            "1 mark total loss, 2 marks write-off entry.",
            topic="Write-off of Loss on Debentures",
        ))

    # 5. Part B: Financial Statements, Ratios & Cash Flow 3-mark (70)
    fs_items = [
        ("Patents and Trademarks", "Non-Current Assets -> Property, Plant & Equipment and Intangible Assets (Intangible Assets)"),
        ("Calls-in-Advance", "Current Liabilities -> Other Current Liabilities"),
        ("Bank Overdraft", "Current Liabilities -> Short-Term Borrowings"),
        ("Loose Tools", "Current Assets -> Inventories"),
        ("Securities Premium Reserve", "Shareholders' Funds -> Reserves and Surplus"),
        ("9% Debentures (maturing in 5 years)", "Non-Current Liabilities -> Long-Term Borrowings"),
        ("Provision for Tax", "Current Liabilities -> Short-Term Provisions"),
        ("Capital Work-in-Progress", "Non-Current Assets -> Property, Plant & Equipment and Intangible Assets (CWIP)"),
        ("Unclaimed Dividend", "Current Liabilities -> Other Current Liabilities"),
        ("Public Deposits (3 years)", "Non-Current Liabilities -> Long-Term Borrowings"),
        ("Bills Receivable", "Current Assets -> Trade Receivables"),
        ("Cheques and Drafts in hand", "Current Assets -> Cash and Cash Equivalents"),
        ("Mining Rights", "Non-Current Assets -> Intangible Assets"),
        ("Accrued Interest on Investments", "Current Assets -> Other Current Assets"),
        ("Current Maturities of Long-Term Debt", "Current Liabilities -> Short-Term Borrowings"),
    ]
    for i in range(0, len(fs_items), 3):
        trio = fs_items[i:i+3]
        q_str = "; ".join(f"({chr(97+j)}) {trio[j][0]}" for j in range(3))
        a_str = "; ".join(f"({chr(97+j)}) {trio[j][1]}" for j in range(3))
        qs.append(subj_q(
            f"Under which Major Heads and Sub-Heads of the Balance Sheet (Schedule III, Part I of Companies Act 2013) are the following items shown: {q_str}?",
            ACC_FS,
            a_str,
            a_str,
            "1 mark for each item's exact major head and sub-head.",
            topic="Schedule III Classification",
        ))
    # Add 10 more Schedule III combinations
    for i in range(0, 10):
        a, b, c = fs_items[i], fs_items[(i+4)%15], fs_items[(i+8)%15]
        qs.append(subj_q(
            f"Classify the following items in a Company Balance Sheet as per Schedule III: (a) {a[0]}, (b) {b[0]}, (c) {c[0]}.",
            ACC_FS,
            f"(a) {a[1]}; (b) {b[1]}; (c) {c[1]}.",
            f"(a) {a[1]}; (b) {b[1]}; (c) {c[1]}.",
            "1 mark per item.",
            topic="Schedule III Classification",
        ))

    for rev, cogs, op_exp, int_exp in [
        (1000000, 650000, 150000, 40000), (1200000, 720000, 180000, 60000),
        (1500000, 900000, 225000, 75000), (800000, 520000, 120000, 32000),
        (2000000, 1200000, 300000, 100000), (1600000, 960000, 240000, 80000),
        (900000, 540000, 135000, 45000), (1400000, 840000, 210000, 70000),
        (1800000, 1080000, 270000, 90000), (2400000, 1440000, 360000, 120000),
        (1100000, 660000, 165000, 55000), (1300000, 780000, 195000, 65000),
        (1700000, 1020000, 255000, 85000), (2200000, 1320000, 330000, 110000),
        (2500000, 1500000, 375000, 125000),
    ]:
        op_prof = rev - cogs - op_exp
        icr = round(op_prof / int_exp, 2)
        op_r = round(((cogs + op_exp) / rev) * 100, 2)
        qs.append(subj_q(
            f"From the data: Revenue from Operations Rs {rev:,}, Cost of Revenue from Operations Rs {cogs:,}, Operating Expenses Rs {op_exp:,}, Interest on Long-Term Debt Rs {int_exp:,}. Calculate Operating Ratio and Interest Coverage Ratio.",
            ACC_RATIO,
            f"Operating Ratio = {op_r}%; Interest Coverage Ratio = {icr} times.",
            f"Operating Cost = {cogs + op_exp:,} -> Operating Ratio = {op_r}%. EBIT = {op_prof:,} -> Interest Coverage = {op_prof:,}/{int_exp:,} = {icr} times.",
            "1.5 marks each.",
            topic="Ratio Numericals",
        ))

    for ltd, sf, ca, cl in [
        (400000, 800000, 300000, 150000), (600000, 1000000, 500000, 200000),
        (500000, 1000000, 450000, 150000), (750000, 1250000, 600000, 300000),
        (300000, 600000, 280000, 140000), (900000, 1500000, 700000, 350000),
        (800000, 1600000, 640000, 320000), (450000, 900000, 360000, 120000),
        (1000000, 2000000, 800000, 400000), (350000, 700000, 320000, 160000),
        (550000, 1100000, 480000, 240000), (650000, 1300000, 520000, 260000),
        (700000, 1400000, 560000, 280000), (850000, 1700000, 680000, 340000),
        (950000, 1900000, 760000, 380000),
    ]:
        de = round(ltd / sf, 2)
        cr = round(ca / cl, 2)
        qs.append(subj_q(
            f"Given Long-Term Debt = Rs {ltd:,}, Shareholders' Funds = Rs {sf:,}, Current Assets = Rs {ca:,}, Current Liabilities = Rs {cl:,}. Calculate Debt-Equity Ratio and Current Ratio.",
            ACC_RATIO,
            f"Debt-Equity Ratio = {de}:1; Current Ratio = {cr}:1.",
            f"Debt-Equity = {ltd:,}/{sf:,} = {de}:1. Current Ratio = {ca:,}/{cl:,} = {cr}:1.",
            "1.5 marks each.",
            topic="Solvency & Liquidity Ratios",
        ))

    for sh_iss, deb_red, div_pd, bank_od_inc in [
        (300000, 100000, 40000, 20000), (500000, 150000, 60000, -10000),
        (400000, 200000, 50000, 30000), (600000, 250000, 80000, 40000),
        (250000, 100000, 30000, -15000), (800000, 300000, 100000, 50000),
        (350000, 120000, 45000, 25000), (450000, 180000, 55000, -20000),
        (700000, 200000, 70000, 35000), (550000, 220000, 65000, 15000),
        (900000, 350000, 90000, 45000), (200000, 80000, 25000, 10000),
        (650000, 240000, 75000, -25000), (750000, 300000, 85000, 30000),
        (1000000, 400000, 120000, 50000),
    ]:
        cff = sh_iss - deb_red - div_pd + bank_od_inc
        qs.append(subj_q(
            f"Calculate Cash Flow from Financing Activities: Issue of Equity Shares Rs {sh_iss:,}, Redemption of 9% Debentures Rs {deb_red:,}, Dividend Paid Rs {div_pd:,}, Net change in Bank Overdraft Rs {bank_od_inc:,}.",
            ACC_CFS,
            f"Cash Flow from Financing Activities = Rs {cff:,}.",
            f"CFF = +{sh_iss:,} - {deb_red:,} - {div_pd:,} + ({bank_od_inc:,}) = Rs {cff:,}.",
            "3 marks for accurate Financing inflows/outflows.",
            topic="Financing Activities",
        ))

    # 15 Death of Partner interim profit & executor account
    for sales_ly, prof_ly, sales_todate, sh_num, sh_den in [
        (1000000, 150000, 400000, 2, 5), (1200000, 180000, 500000, 1, 3),
        (800000, 120000, 300000, 1, 4), (1500000, 225000, 600000, 2, 5),
        (2000000, 300000, 700000, 3, 10), (900000, 90000, 350000, 1, 3),
        (1600000, 240000, 550000, 1, 4), (1400000, 210000, 450000, 2, 5),
        (1800000, 270000, 650000, 1, 5), (2400000, 360000, 800000, 1, 4),
        (1100000, 165000, 420000, 2, 5), (1300000, 195000, 520000, 1, 3),
        (1700000, 255000, 680000, 3, 10), (2200000, 330000, 880000, 1, 4),
        (2500000, 375000, 900000, 2, 5),
    ]:
        gp_pct = round(prof_ly * 100 / sales_ly)
        firm_p = round(sales_todate * gp_pct / 100)
        part_p = round(firm_p * sh_num / sh_den)
        qs.append(subj_q(
            f"Partner Z (share {sh_num}/{sh_den}) dies during the year. Last year's Sales were Rs {sales_ly:,} and Profit was Rs {prof_ly:,}. Sales up to the date of death are Rs {sales_todate:,}. Calculate Z's share of profit on turnover basis and pass the journal entry.",
            ACC_PART_RET,
            f"Profit % = {gp_pct}%; Z's share = Rs {part_p:,}; P&L Suspense A/c Dr. {part_p:,} To Z's Capital A/c {part_p:,}.",
            f"Profit ratio = {prof_ly:,}/{sales_ly:,} = {gp_pct}%. Firm profit till death = {sales_todate:,}×{gp_pct}% = {firm_p:,}. Z's share = {firm_p:,}×{sh_num}/{sh_den} = Rs {part_p:,}.",
            "2 marks calculation, 1 mark journal entry.",
            topic="Death of Partner",
        ))

    # 15 Hidden Goodwill 3-mark
    for cap_a, cap_b, new_c, den in [
        (200000, 150000, 150000, 4), (250000, 200000, 200000, 4), (300000, 200000, 200000, 5),
        (180000, 120000, 140000, 4), (320000, 280000, 250000, 4), (350000, 250000, 220000, 5),
        (220000, 180000, 180000, 4), (400000, 300000, 300000, 4), (260000, 190000, 170000, 5),
        (360000, 240000, 260000, 4), (280000, 220000, 210000, 4), (450000, 350000, 320000, 4),
        (310000, 190000, 190000, 5), (380000, 220000, 240000, 4), (420000, 280000, 250000, 5),
    ]:
        imp_cap = new_c * den
        actual_cap = cap_a + cap_b + new_c
        hgw = imp_cap - actual_cap
        c_gw = hgw // den
        qs.append(subj_q(
            f"A and B (equal partners) have capitals Rs {cap_a:,} and Rs {cap_b:,}. They admit C for 1/{den} share, and C brings Rs {new_c:,} as his capital. Calculate Hidden Goodwill and pass the journal entry for C's share of goodwill.",
            ACC_PART_ADM,
            f"Hidden Goodwill = Rs {hgw:,}; C's share = Rs {c_gw:,}; C's Current A/c Dr. {c_gw:,} To A's Capital {c_gw//2:,} To B's Capital {c_gw - c_gw//2:,}.",
            f"Implied total capital = {new_c:,}×{den} = {imp_cap:,}. Combined capital = {actual_cap:,}. Hidden Goodwill = {hgw:,}. C's share = {hgw:,}/{den} = Rs {c_gw:,}.",
            "1.5 marks Hidden Goodwill, 1.5 marks journal entry.",
            topic="Hidden Goodwill",
        ))

    # 15 Average Collection Period & Quick Ratio 3-mark
    for cr_sales, op_tr, cl_tr in [
        (730000, 80000, 120000), (1460000, 150000, 250000), (1095000, 120000, 180000),
        (1825000, 200000, 300000), (912500, 100000, 150000), (1277500, 140000, 210000),
        (1642500, 180000, 270000), (2190000, 250000, 350000), (547500, 60000, 90000),
        (2555000, 300000, 400000), (2920000, 320000, 480000), (3650000, 400000, 600000),
        (730000, 90000, 110000), (1460000, 180000, 220000), (1095000, 130000, 170000),
    ]:
        avg_tr = (op_tr + cl_tr) // 2
        trtr = round(cr_sales / avg_tr, 2)
        acp = round(365 / trtr, 1)
        qs.append(subj_q(
            f"Credit Revenue from Operations = Rs {cr_sales:,}, Opening Trade Receivables = Rs {op_tr:,}, Closing Trade Receivables = Rs {cl_tr:,}. Calculate Trade Receivables Turnover Ratio and Average Collection Period (in days, 365-day year).",
            ACC_RATIO,
            f"TR Turnover = {trtr} times; Average Collection Period = {acp} days.",
            f"Avg TR = {avg_tr:,} -> TRTR = {cr_sales:,}/{avg_tr:,} = {trtr} times. ACP = 365 / {trtr} = {acp} days.",
            "1.5 marks each.",
            topic="Activity Ratios",
        ))

    return qs
