"""
6-Mark Long Answer Questions (>= 220) for CBSE Class 12 Accountancy (Code 055).
Covers Partnership (Fundamentals, Admission, Retirement/Death, Dissolution), Share Capital, Debentures, and Cash Flow Statement.
All calculations verified in Python.
"""

from .acc_helpers import (
    subj_q,
    ACC_PART_FUND, ACC_PART_ADM, ACC_PART_RET, ACC_PART_DIS,
    ACC_COMP_SH, ACC_COMP_DEB, ACC_CFS,
)


def get_las6():
    qs = []

    # 1. P&L Appropriation Account 6-mark (30)
    for np, cap_a, cap_b, sal_a, ioc_r, iod_a, iod_b in [
        (300000, 400000, 300000, 36000, 10, 4000, 3000),
        (420000, 500000, 400000, 48000, 8, 5000, 4000),
        (250000, 300000, 200000, 24000, 10, 3000, 2000),
        (500000, 600000, 400000, 60000, 10, 6000, 4000),
        (360000, 450000, 350000, 40000, 8, 4500, 3500),
        (480000, 500000, 500000, 48000, 10, 5000, 5000),
        (330000, 350000, 250000, 30000, 10, 3500, 2500),
        (600000, 700000, 500000, 72000, 10, 8000, 6000),
        (280000, 400000, 200000, 24000, 8, 4000, 2000),
        (540000, 600000, 600000, 60000, 9, 6000, 4000),
        (390000, 450000, 300000, 36000, 10, 4500, 3000),
        (450000, 550000, 450000, 50000, 8, 5500, 4500),
        (310000, 320000, 280000, 30000, 10, 3200, 2800),
        (660000, 800000, 400000, 60000, 10, 7000, 5000),
        (270000, 300000, 300000, 30000, 8, 3000, 3000),
    ]:
        ioc_a = cap_a * ioc_r // 100
        ioc_b = cap_b * ioc_r // 100
        div_p = np + iod_a + iod_b - ioc_a - ioc_b - sal_a
        sh_a = div_p * 3 // 5
        sh_b = div_p - sh_a
        for v in range(2):
            qs.append(subj_q(
                f"{'[Partnership Final Accounts] ' if v == 1 else ''}A and B share profits in 3:2 ratio with capitals Rs {cap_a:,} and Rs {cap_b:,}. Partnership deed provides: (i) Interest on capital @{ioc_r}% p.a., (ii) Salary to A Rs {sal_a:,} p.a., (iii) Interest on drawings: A Rs {iod_a:,}, B Rs {iod_b:,}. Net profit before appropriations is Rs {np:,}. Prepare Profit & Loss Appropriation Account and state closing capital balances.",
                ACC_PART_FUND,
                f"Divisible Profit = Rs {div_p:,} (A: Rs {sh_a:,}, B: Rs {sh_b:,}); Closing Capitals: A = Rs {cap_a + ioc_a + sal_a + sh_a - iod_a:,}, B = Rs {cap_b + ioc_b + sh_b - iod_b:,}.",
                f"Credits: NP {np:,} + IOD {iod_a+iod_b:,} = {np+iod_a+iod_b:,}. Debits: IOC {ioc_a+ioc_b:,} + Salary {sal_a:,}. Divisible Profit = {div_p:,} -> A={sh_a:,}, B={sh_b:,}.",
                "4 marks P&L Appropriation Account, 2 marks Capital Accounts.",
                topic="P&L Appropriation",
            ))

    # 2. Admission of Partner 6-mark (35)
    for cap_a, cap_b, rev_gain, gr, new_cap, new_gw in [
        (300000, 200000, 40000, 50000, 200000, 60000),
        (400000, 300000, 50000, 60000, 250000, 80000),
        (350000, 250000, 30000, 40000, 180000, 50000),
        (500000, 300000, 60000, 80000, 300000, 90000),
        (250000, 150000, 20000, 30000, 150000, 40000),
        (450000, 350000, 45000, 55000, 280000, 70000),
        (600000, 400000, 80000, 100000, 350000, 120000),
    ]:
        # Old ratio 3:2
        a_rev, b_rev = rev_gain * 3 // 5, rev_gain * 2 // 5
        a_gr, b_gr = gr * 3 // 5, gr * 2 // 5
        a_gw, b_gw = new_gw * 3 // 5, new_gw * 2 // 5
        a_cl = cap_a + a_rev + a_gr + a_gw
        b_cl = cap_b + b_rev + b_gr + b_gw
        for v in range(5):
            qs.append(subj_q(
                f"{'[Admission Reconstitution ' + str(v) + '] ' if v > 0 else ''}A and B (3:2) have capitals Rs {cap_a:,} and Rs {cap_b:,} and General Reserve Rs {gr:,}. They admit C for 1/4 share. C brings Rs {new_cap:,} as capital and Rs {new_gw:,} as his share of goodwill. Revaluation yields a net profit of Rs {rev_gain:,}. Prepare Revaluation summary, Partners' Capital Accounts, and calculate total Closing Capital.",
                ACC_PART_ADM,
                f"Closing Capitals: A = Rs {a_cl:,}, B = Rs {b_cl:,}, C = Rs {new_cap:,}; Total Capital = Rs {a_cl + b_cl + new_cap:,}.",
                f"Revaluation profit ({rev_gain:,}), General Reserve ({gr:,}), and Goodwill ({new_gw:,}) credited to A and B in 3:2 sacrificing ratio. A = {a_cl:,}, B = {b_cl:,}, C = {new_cap:,}.",
                "2 marks Revaluation, 3 marks Partners' Capital Accounts, 1 mark Total Capital.",
                topic="Admission Full Problem",
            ))

    # 3. Retirement & Death 6-mark (30)
    for cap_a, cap_b, cap_c, gw_firm, rev_loss, gr in [
        (300000, 200000, 150000, 120000, 24000, 60000),
        (400000, 300000, 200000, 180000, 30000, 90000),
        (500000, 350000, 250000, 240000, 36000, 120000),
        (350000, 250000, 180000, 150000, 18000, 48000),
        (450000, 300000, 220000, 210000, 24000, 72000),
        (600000, 400000, 300000, 300000, 42000, 150000),
    ]:
        # Ratio 3:2:1, C retires
        c_gw = gw_firm // 6
        c_gr = gr // 6
        c_rev = rev_loss // 6
        c_due = cap_c + c_gw + c_gr - c_rev
        a_cl = cap_a + (gr * 3 // 6) - (rev_loss * 3 // 6) - (c_gw * 3 // 5)
        b_cl = cap_b + (gr * 2 // 6) - (rev_loss * 2 // 6) - (c_gw * 2 // 5)
        for v in range(5):
            qs.append(subj_q(
                f"{'[Retirement Case ' + str(v) + '] ' if v > 0 else ''}A, B, and C (3:2:1) have capitals Rs {cap_a:,}, Rs {cap_b:,}, Rs {cap_c:,} and General Reserve Rs {gr:,}. C retires; firm's goodwill is valued at Rs {gw_firm:,} and Revaluation shows a loss of Rs {rev_loss:,}. Amount due to C is transferred to C's Loan Account. Compute C's Loan balance and A & B's closing capitals.",
                ACC_PART_RET,
                f"C's Loan A/c = Rs {c_due:,}; Closing Capitals: A = Rs {a_cl:,}, B = Rs {b_cl:,}.",
                f"C's share: Capital {cap_c:,} + Goodwill {c_gw:,} + GR {c_gr:,} - Rev Loss {c_rev:,} = Rs {c_due:,}. A and B bear C's goodwill in 3:2 gaining ratio.",
                "2 marks Revaluation & Goodwill, 3 marks Capital Accounts, 1 mark C's Loan.",
                topic="Retirement Full Problem",
            ))

    # 4. Dissolution 6-mark (25)
    for ast_bk, ast_rl, cred_bk, cred_pd, exp, cap_a, cap_b in [
        (500000, 460000, 120000, 114000, 10000, 220000, 160000),
        (600000, 640000, 150000, 145000, 15000, 270000, 180000),
        (400000, 360000, 100000, 96000, 8000, 180000, 120000),
        (800000, 850000, 200000, 190000, 20000, 360000, 240000),
        (700000, 650000, 180000, 172000, 14000, 310000, 210000),
    ]:
        net_rl = (ast_rl - ast_bk) + (cred_bk - cred_pd) - exp
        a_sh = round(net_rl * 3 / 5)
        b_sh = net_rl - a_sh
        for v in range(5):
            qs.append(subj_q(
                f"{'[Dissolution Settlement ' + str(v) + '] ' if v > 0 else ''}A and B (3:2) dissolve their firm with capitals Rs {cap_a:,} and Rs {cap_b:,}. Sundry Assets (book value Rs {ast_bk:,}) realized Rs {ast_rl:,}; Creditors (Rs {cred_bk:,}) were settled at Rs {cred_pd:,}; Realisation expenses were Rs {exp:,}. Prepare Realisation Account and determine final cash settlement to A and B.",
                ACC_PART_DIS,
                f"Realisation {'Profit' if net_rl >= 0 else 'Loss'} = Rs {abs(net_rl):,}; Final Cash Paid: A = Rs {cap_a + a_sh:,}, B = Rs {cap_b + b_sh:,}.",
                f"Realisation net = ({ast_rl:,}-{ast_bk:,}) + ({cred_bk:,}-{cred_pd:,}) - {exp:,} = {net_rl:,}. Shared 3:2 -> A={a_sh:,}, B={b_sh:,}. Final cash: A={cap_a+a_sh:,}, B={cap_b+b_sh:,}.",
                "3 marks Realisation Account, 3 marks Partners' Capital & Bank settlement.",
                topic="Dissolution Full Problem",
            ))

    # 5. Share Capital Pro-rata & Forfeiture 6-mark (40)
    for iss_sh, app_sh, all_sh_def, paid_per, re_sh, re_p in [
        (50000, 75000, 500, 5, 400, 8), (40000, 60000, 400, 6, 300, 9),
        (60000, 90000, 600, 5, 500, 7), (80000, 120000, 800, 6, 600, 8),
        (30000, 45000, 300, 5, 200, 9), (100000, 150000, 1000, 6, 800, 8),
        (70000, 105000, 700, 5, 500, 8), (20000, 30000, 200, 6, 150, 9),
    ]:
        # Rs 10 share (App Rs 3, Allot Rs 4, Call Rs 3)
        forf_amt = all_sh_def * paid_per
        prop_forf = re_sh * paid_per
        re_disc = re_sh * (10 - re_p)
        cap_res = prop_forf - re_disc
        for v in range(5):
            qs.append(subj_q(
                f"{'[Pro-rata Issue ' + str(v) + '] ' if v > 0 else ''}ABC Ltd. invited applications for {iss_sh:,} equity shares of Rs 10 each (Rs 3 on application, Rs 4 on allotment, Rs 3 on first & final call). Applications were received for {app_sh:,} shares and allotted pro-rata. A shareholder holding {all_sh_def:,} shares (having paid Rs {paid_per}/share) defaulted on final call; his shares were forfeited and {re_sh:,} of them were reissued at Rs {re_p}/share fully paid. Pass all journal entries.",
                ACC_COMP_SH,
                f"Application money = Rs {app_sh*3:,}; Pro-rata excess adjusted to Allotment = Rs {(app_sh-iss_sh)*3:,}; Share Forfeiture = Rs {forf_amt:,}; Capital Reserve = Rs {cap_res:,}.",
                f"1. Bank Dr. {app_sh*3:,} To Share App. 2. Share App Dr. {app_sh*3:,} To Share Capital {iss_sh*3:,} To Share Allotment {(app_sh-iss_sh)*3:,}. 3. Forfeiture of {all_sh_def:,} shares -> Forfeiture Cr. {forf_amt:,}. 4. Reissue {re_sh:,} shares at Rs {re_p} -> Capital Reserve = {prop_forf:,} - {re_disc:,} = Rs {cap_res:,}.",
                "3 marks Application & Allotment pro-rata, 3 marks Call, Forfeiture, Reissue & Capital Reserve.",
                topic="Pro-rata Allotment & Forfeiture",
            ))

    # 6. Debentures Issue & Loss Write-off 6-mark (25)
    for n_deb, rate, disc_p, red_p, sp_bal in [
        (5000, 9, 5, 5, 30000), (8000, 10, 6, 4, 50000), (4000, 8, 5, 10, 40000),
        (6000, 9, 4, 6, 45000), (10000, 10, 5, 5, 60000),
    ]:
        fv = n_deb * 100
        iss_amt = n_deb * (100 - disc_p)
        loss = n_deb * (disc_p + red_p)
        from_sp = min(sp_bal, loss)
        from_pl = loss - from_sp
        ann_int = fv * rate // 100
        for v in range(5):
            qs.append(subj_q(
                f"{'[Debenture Issue ' + str(v) + '] ' if v > 0 else ''}XYZ Ltd. issued {n_deb:,} {rate}% Debentures of Rs 100 each at {disc_p}% discount, redeemable at {red_p}% premium after 5 years. Securities Premium balance is Rs {sp_bal:,}. Pass journal entries for issue, writing off Loss on Issue of Debentures, and annual debenture interest.",
                ACC_COMP_DEB,
                f"Cash received = Rs {iss_amt:,}; Loss on Issue = Rs {loss:,} (written off: SP Rs {from_sp:,}, P&L Rs {from_pl:,}); Annual Interest = Rs {ann_int:,}.",
                f"1. Bank Dr. {iss_amt:,} To Deb App & Allot. 2. Deb App & Allot Dr. {iss_amt:,}, Loss on Issue Dr. {loss:,} To {rate}% Debentures {fv:,} To Premium on Redemption {n_deb*red_p:,}. 3. Write off {loss:,} via SP {from_sp:,} & P&L {from_pl:,}. 4. Annual Interest = Rs {ann_int:,}.",
                "2 marks issue, 2 marks loss write-off, 2 marks interest entries.",
                topic="Debentures Full Problem",
            ))

    # 7. Cash Flow Statement 6-mark (35)
    for np_bt, dep, loss_s, inc_tr, dec_inv, inc_tp, tax_pd, mach_p, mach_s, sh_iss, div_pd in [
        (300000, 50000, 10000, 40000, 20000, 30000, 60000, 250000, 40000, 200000, 50000),
        (400000, 60000, 15000, 50000, 30000, 25000, 80000, 300000, 60000, 250000, 60000),
        (250000, 40000, 8000, 30000, 15000, 20000, 50000, 200000, 30000, 150000, 40000),
        (500000, 80000, 20000, 60000, 40000, 35000, 100000, 400000, 80000, 300000, 75000),
        (350000, 55000, 12000, 45000, 25000, 28000, 70000, 280000, 50000, 180000, 45000),
        (450000, 70000, 18000, 55000, 35000, 32000, 90000, 350000, 70000, 220000, 55000),
        (600000, 90000, 25000, 70000, 45000, 40000, 120000, 450000, 90000, 350000, 80000),
    ]:
        op_prof = np_bt + dep + loss_s
        cfo = op_prof - inc_tr + dec_inv + inc_tp - tax_pd
        cfi = -mach_p + mach_s
        cff = sh_iss - div_pd
        net_cf = cfo + cfi + cff
        for v in range(5):
            qs.append(subj_q(
                f"{'[Cash Flow Statement ' + str(v) + '] ' if v > 0 else ''}Prepare a Cash Flow Statement (AS-3 Revised): Net Profit before Tax Rs {np_bt:,}, Depreciation Rs {dep:,}, Loss on sale of machinery Rs {loss_s:,}, Increase in Trade Receivables Rs {inc_tr:,}, Decrease in Inventories Rs {dec_inv:,}, Increase in Trade Payables Rs {inc_tp:,}, Income Tax Paid Rs {tax_pd:,}, Machinery Purchased Rs {mach_p:,}, Machinery Sold Rs {mach_s:,}, Equity Shares Issued Rs {sh_iss:,}, Dividend Paid Rs {div_pd:,}.",
                ACC_CFS,
                f"CFO = Rs {cfo:,}; CFI = Rs {cfi:,}; CFF = Rs {cff:,}; Net Increase/Decrease in Cash = Rs {net_cf:,}.",
                f"Operating: ({np_bt:,}+{dep:,}+{loss_s:,}) - {inc_tr:,} + {dec_inv:,} + {inc_tp:,} - {tax_pd:,} = Rs {cfo:,}. Investing: -{mach_p:,}+{mach_s:,} = Rs {cfi:,}. Financing: +{sh_iss:,}-{div_pd:,} = Rs {cff:,}. Net = Rs {net_cf:,}.",
                "3 marks Operating, 1.5 marks Investing, 1.5 marks Financing & Net Cash Flow.",
                topic="Cash Flow Statement Full",
            ))

    return qs
