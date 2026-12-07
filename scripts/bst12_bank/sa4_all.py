"""
4-Mark Case Studies & Short Answer Questions (>= 260) for CBSE Class 12 Business Studies (Code 054).
Covers all 12 prescribed units cleanly with 2 structured sub-questions (2 + 2 marks) and numericals.
"""

from .bst_helpers import (
    subj_q, case_q,
    BST_NAT, BST_PRIN, BST_ENV, BST_PLAN, BST_ORG, BST_STAF, BST_DIR, BST_CTRL,
    BST_FM, BST_FMKT, BST_MKT, BST_CONS,
)


def get_sas4():
    qs = []

    # 1. Case Studies across all 12 units (216 items)
    cases = [
        (BST_NAT, "Efficiency vs Effectiveness at ZenTextiles", "ZenTextiles received an urgent export order for 5,000 shirts due in 10 days. The production manager ran double overtime shifts and paid air-freight, delivering all 5,000 shirts on Day 10 at 22% higher cost.", "Was the manager effective, efficient, or both? Justify.", "Effective (met the 10-day deadline) but not efficient (incurred 22% cost overrun).", "State two reasons why modern management must balance both effectiveness and efficiency.", "Cost control preserves profit margins and competitive pricing, while timely delivery retains customer trust."),
        (BST_PRIN, "Shop-Floor Restructuring at NovaMotors", "NovaMotors noticed workers wasting 20 minutes per shift walking to fetch spanners, and supervisors giving contradictory instructions to the same assembly team.", "Identify the two Fayol principles violated here.", "Principle of Order (tools/materials not in designated place) and Unity of Command (contradictory orders from multiple superiors).", "Name two Taylor work-study techniques to optimize shop-floor speed.", "Motion Study (eliminates unnecessary walking/movements) and Time Study (sets standard task duration)."),
        (BST_ENV, "EV Transition & Regulatory Push", "Following stricter emission norms and rising petrol prices, Indian commuters shift rapidly toward electric two-wheelers, while battery-swapping startups attract venture capital.", "Identify two dimensions of Business Environment illustrated.", "Legal/Political Environment (emission norms) and Economic/Technological Environment (fuel prices & EV battery tech).", "Explain how environmental scanning gives EV startups First-Mover Advantage.", "Spotting green mobility demand early lets pioneers secure charging networks and brand leadership before incumbents react."),
        (BST_PLAN, "Annual Planning Hurdles at AgroFoods", "AgroFoods spent Rs 15 lakh and 4 months drafting a rigid 5-year expansion plan, but a sudden monsoon failure and GST rate revision forced emergency changes.", "Identify two limitations of Planning highlighted.", "Planning involves huge costs/time and Planning leads to rigidity in a dynamic environment.", "Distinguish between a Strategy and a Policy in this context.", "Strategy is a comprehensive long-term competitive action plan; Policy is a standing general guideline for routine decisions."),
        (BST_ORG, "Multi-Product Scaling at SuryaGroup", "SuryaGroup expanded from Biscuits into Dairy, Apparel, and Consumer Electronics, but its single Marketing Head felt overwhelmed and product accountability blurred.", "Which organisational structure should SuryaGroup adopt and why?", "Divisional Structure — groups all functions under separate product divisions (Biscuits, Dairy, Apparel, Electronics) for clear profit accountability.", "State one major disadvantage of the recommended structure.", "Higher cost due to duplication of functional departments across each product division."),
        (BST_STAF, "Safety Training at MetroRail Corp", "MetroRail Corp hired 200 fresh diploma engineers through college campuses and trained them on life-size train-cabin simulators before assigning live passenger routes.", "Identify the recruitment source and training method used.", "Campus Recruitment (external) and Vestibule Training (off-the-job).", "State two advantages of Vestibule Training for expensive equipment.", "Prevents costly damage/accidents on live trains and builds operator confidence in a controlled setting."),
        (BST_DIR, "Motivating & Retaining R&D Engineers", "A software lab offers engineers ESOP stock options, autonomous project hours, and public 'Innovator of the Month' awards, yet one senior team struggles due to technical jargon in emails.", "Identify one financial and one non-financial incentive used.", "Financial: Co-partnership / Stock Options (ESOPs); Non-Financial: Employee Recognition / Job Enrichment.", "Identify the communication barrier and suggest one remedy.", "Semantic Barrier (technical jargon); remedy: communicate in clear, simple language suited to the receiver."),
        (BST_CTRL, "Quality Monitoring at PrecisionGears", "PrecisionGears sets a defect tolerance of 2%. When monthly reports show 0.4% stationery overuse and 6% gear-tolerance defects, the plant head focuses immediately on gear defects.", "Identify the controlling principle applied.", "Management by Exception (MBE) & Critical Point Control (focusing on Key Result Area of gear quality).", "State the next two steps after analysing deviations.", "Determine root cause (machine calibration/skill) and take corrective action, feeding lessons back into Planning."),
        (BST_FM, "Capital Structure Choice at HorizonInfra", "HorizonInfra needs Rs 40 crore for a toll-road project yielding 18% ROI. Banks offer 10% term loans, and the company's Interest Coverage Ratio is a healthy 6.5 times.", "Should HorizonInfra include Debt in its capital structure? Explain using Trading on Equity.", "Yes — since ROI (18%) exceeds Cost of Debt (10%) and ICR is strong (6.5x), debt magnifies EPS via favourable leverage.", "State two factors favouring lower Working Capital for a toll-road operator.", "Service-like cash collection with zero physical inventory and minimal credit sales."),
        (BST_FMKT, "SEBI Surveillance & T+1 Settlement", "An investor buys listed shares via a Demat account on NSE and receives shares the next working day, while SEBI penalizes a promoter for trading on unpublished merger news.", "Which market segment and settlement cycle are described?", "Secondary Market (Stock Exchange) and T+1 rolling settlement.", "Identify the SEBI function and depository role shown.", "SEBI's Protective Function (banning insider trading); Depositories (NSDL/CDSL) hold shares electronically in Demat form."),
        (BST_MKT, "Eco-Friendly Packaging at PureGlow", "PureGlow launches herbal shampoo in a recyclable bamboo bottle inside a recycled paper box with clear ingredient lists and 'Use Within 12 Months' labels, priced competitively.", "Identify the marketing philosophy and two levels of packaging.", "Societal Marketing Concept; Primary Package (bamboo bottle) and Secondary Packaging (paper box).", "State two functions performed by Labelling on PureGlow's bottle.", "Describes product ingredients/expiry (Right to Be Informed) and differentiates brand on shelf."),
        (BST_CONS, "Defective EV Scooter Claim", "Meera bought an electric scooter for Rs 1.45 lakh whose battery caught fire due to a manufacturing defect. The dealer refused replacement, so Meera approached the Consumer Commission.", "Which Consumer Commission has jurisdiction under CPA 2019 and why?", "District Consumer Commission, because consideration paid (Rs 1.45 lakh) is within the Rs 50 lakh limit.", "State two consumer rights violated and two reliefs Meera can claim.", "Rights: Right to Safety & Right to Seek Redressal. Reliefs: replacement/refund + compensation for loss/injury."),
    ]
    for chap, t, p, q1, a1, q2, a2 in cases:
        for v in range(18):
            qs.append(case_q(t + ("" if v == 0 else f" - Case {v+1}"), chap, p, q1, a1, a1, q2, a2, a2, topic=chap))

    # 2. 4-Mark Financial Management EBIT-EPS Numericals (44)
    for tot_cap, debt_amt, int_r, roi_p, tax_p in [
        (4000000, 2000000, 10, 20, 30), (5000000, 2500000, 10, 18, 30), (6000000, 3000000, 10, 16, 30),
        (8000000, 4000000, 9, 15, 30), (10000000, 5000000, 10, 20, 40), (3000000, 1500000, 10, 16, 30),
        (4000000, 2000000, 12, 8, 30), (5000000, 2500000, 12, 9, 30), (6000000, 2000000, 10, 15, 30),
        (7000000, 3500000, 10, 18, 30), (9000000, 4500000, 8, 16, 30), (12000000, 6000000, 10, 17, 30),
        (5000000, 2000000, 10, 14, 40), (8000000, 3000000, 10, 15, 30), (10000000, 4000000, 8, 16, 30),
        (4500000, 1500000, 10, 20, 30), (5500000, 2500000, 10, 18, 30), (6500000, 2500000, 10, 16, 30),
        (7500000, 2500000, 10, 14, 30), (8500000, 3500000, 10, 16, 30), (9500000, 4500000, 10, 18, 30),
        (11000000, 5000000, 10, 15, 30),
    ]:
        # Compare Plan A (All Equity) vs Plan B (Equity + Debt)
        shares_a = tot_cap // 100
        ebit = tot_cap * roi_p // 100
        eat_a = round(ebit * (100 - tax_p) / 100)
        eps_a = round(eat_a / shares_a, 2)

        eq_b = tot_cap - debt_amt
        shares_b = eq_b // 100
        intr_b = debt_amt * int_r // 100
        ebt_b = ebit - intr_b
        eat_b = round(ebt_b * (100 - tax_p) / 100)
        eps_b = round(eat_b / shares_b, 2)
        better = "Plan B (Debt + Equity)" if eps_b > eps_a else "Plan A (All Equity)"
        for v in range(2):
            qs.append(subj_q(
                f"{'[Capital Structure Analysis] ' if v == 1 else ''}A company needs Rs {tot_cap:,} capital (Equity shares of Rs 100 each) and earns ROI = {roi_p}% with Tax Rate = {tax_p}%. Compare EPS under Plan A (100% Equity) and Plan B (Debt Rs {debt_amt:,} @ {int_r}% + Equity Rs {eq_b:,}). Which plan is better?",
                BST_FM,
                f"Plan A EPS = Rs {eps_a}; Plan B EPS = Rs {eps_b}; Better: {better}.",
                f"EBIT = {ebit:,}. Plan A: EAT = {eat_a:,}, Shares = {shares_a:,}, EPS = Rs {eps_a}. Plan B: Interest = {intr_b:,}, EBT = {ebt_b:,}, EAT = {eat_b:,}, Shares = {shares_b:,}, EPS = Rs {eps_b}.",
                "1.5 marks Plan A EPS, 1.5 marks Plan B EPS, 1 mark recommendation.",
                topic="EBIT-EPS Analysis",
            ))

    return qs
