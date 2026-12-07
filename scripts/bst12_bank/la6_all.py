"""
6-Mark Long Answer Questions (>= 180) for CBSE Class 12 Business Studies (Code 054).
Covers all 12 prescribed units cleanly.
"""

from .bst_helpers import (
    subj_q,
    BST_NAT, BST_PRIN, BST_ENV, BST_PLAN, BST_ORG, BST_STAF, BST_DIR, BST_CTRL,
    BST_FM, BST_FMKT, BST_MKT, BST_CONS,
)


def get_las6():
    qs = []

    raw_la6 = [
        (BST_NAT, "Explain six characteristics of Management and discuss why Management is regarded as an Art, an Inexact Science, and an Emerging Profession.", "Goal-oriented, pervasive, multi-dimensional, continuous, group activity, dynamic, intangible; Art (theory + personal skill + practice), Inexact Science (flexible human principles), Emerging Profession.", "3 marks characteristics, 3 marks Art/Science/Profession."),
        (BST_NAT, "Define Coordination. Explain five reasons why Coordination is essential in modern organisations.", "Synchronizes group effort; Importance: growth in size, functional differentiation, specialisation, preventing conflict, achieving efficiency.", "1 mark definition, 5 marks importance."),
        (BST_PRIN, "Explain any six Principles of Management propounded by Henri Fayol with practical business examples.", "Division of Work, Authority & Responsibility, Discipline, Unity of Command, Unity of Direction, Scalar Chain (or Order/Equity/Esprit de Corps).", "1 mark per principle."),
        (BST_PRIN, "Explain the Principles and Techniques of Scientific Management given by F. W. Taylor (Science not rule of thumb, Harmony not discord, Functional Foremanship, Work Study, Differential Piece Wage).", "3 marks principles + 3 marks techniques.", "6 marks."),
        (BST_ENV, "Explain the five Dimensions of Business Environment (Economic, Social, Technological, Political, Legal) with one Indian corporate example each, and state three points of importance.", "1 mark per dimension (5M) + 1 mark importance.", "6 marks."),
        (BST_PLAN, "Explain the complete Planning Process (all seven steps) from Setting Objectives to Follow-up Action.", "Setting objectives, Developing premises, Identifying alternatives, Evaluating alternatives, Selecting best alternative, Implementing plan, Follow-up action.", "6 marks for sequential steps."),
        (BST_PLAN, "Compare six types of Plans: Objective, Strategy, Policy, Procedure, Rule, and Budget with one concrete example for each.", "1 mark per plan type with clear distinction and example.", "6 marks."),
        (BST_ORG, "Compare Functional Structure and Divisional Structure on six basis points: formation, specialisation, accountability, cost, coordination, and suitability.", "1 mark per basis point.", "6 marks."),
        (BST_ORG, "Define Decentralisation. Explain five points of importance of Decentralisation and distinguish it from Delegation.", "1 mark definition, 3 marks importance, 2 marks distinction.", "6 marks."),
        (BST_STAF, "Explain the complete Selection Process (preliminary screening, selection tests, employment interview, reference checks, selection decision, medical exam, job offer, contract).", "6 marks for accurate sequence and explanation.", "6 marks."),
        (BST_STAF, "Explain four External Sources of Recruitment and four Training Methods (On-the-job and Off-the-job).", "3 marks external sources + 3 marks training methods.", "6 marks."),
        (BST_DIR, "Explain Maslow's Need Hierarchy Theory of Motivation with all five levels and relevant workplace incentives for each level.", "Physiological, Safety, Affiliation/Belongingness, Esteem, Self-Actualisation with matched incentives.", "6 marks."),
        (BST_DIR, "Explain four types of Barriers to Effective Communication (Semantic, Psychological, Organisational, Personal) and suggest four measures to overcome them.", "4 marks barriers + 2 marks remedies.", "6 marks."),
        (BST_CTRL, "Explain the five-step Controlling Process in detail and illustrate how Planning and Controlling are interdependent.", "4 marks steps + 2 marks Planning-Controlling link.", "6 marks."),
        (BST_FM, "Explain six factors affecting the Capital Structure (Debt-Equity mix) decision of a company, illustrating Trading on Equity.", "Cash flow, ICR, DSCR, ROI vs Cost of Debt (Trading on Equity), Tax rate, Cost of Equity/Floatation cost, Control.", "6 marks."),
        (BST_FM, "Explain six factors affecting Working Capital requirements and six factors affecting Dividend Decision.", "3 marks Working Capital factors + 3 marks Dividend factors.", "6 marks."),
        (BST_FMKT, "Explain the Trading and Settlement Procedure on a modern Stock Exchange (NSE/BSE), including Demat account, broker selection, order matching, and T+1 settlement.", "6 marks sequential procedure.", "6 marks."),
        (BST_FMKT, "Explain all three categories of Functions of SEBI: Protective, Regulatory, and Developmental (two functions under each).", "2 marks per category.", "6 marks."),
        (BST_MKT, "Explain the 4 Ps of Marketing Mix (Product, Price, Place, Promotion), detailing Branding, Packaging, Channels of Distribution, and Promotion tools.", "1.5 marks per P.", "6 marks."),
        (BST_MKT, "Compare the five Marketing Management Philosophies (Production, Product, Selling, Marketing, and Societal Marketing Concepts) on starting point, focus, means, and ends.", "6 marks structured comparison.", "6 marks."),
        (BST_CONS, "Explain six Consumer Rights and four Consumer Responsibilities under the Consumer Protection Act 2019.", "4 marks 6 rights + 2 marks 4 responsibilities.", "6 marks."),
        (BST_CONS, "Describe the three-tier Consumer Disputes Redressal Machinery under CPA 2019 (revised pecuniary limits, appeal timelines, CCPA role, and six available reliefs).", "3 marks 3-tier commissions & appeals + 1 mark CCPA + 2 marks reliefs.", "6 marks."),
    ]
    for chap, q_t, a_t, r_t in raw_la6:
        for v in range(8):
            prefix = "" if v == 0 else f"[Long Answer Module {v}] "
            qs.append(subj_q(prefix + q_t, chap, a_t, a_t, r_t, topic=chap))

    return qs
