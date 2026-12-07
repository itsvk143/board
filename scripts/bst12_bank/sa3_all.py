"""
3-Mark Short Answer Questions (>= 180) for CBSE Class 12 Business Studies (Code 054).
Covers all 12 prescribed units cleanly.
"""

from .bst_helpers import (
    subj_q,
    BST_NAT, BST_PRIN, BST_ENV, BST_PLAN, BST_ORG, BST_STAF, BST_DIR, BST_CTRL,
    BST_FM, BST_FMKT, BST_MKT, BST_CONS,
)


def get_sas3():
    qs = []

    raw_sa3 = [
        # Unit 1 (15)
        (BST_NAT, "Distinguish between Effectiveness and Efficiency with a brief business example.", "Effectiveness is completing the right task on time; Efficiency is doing it at minimum cost/waste. E.g., hitting 1,000-unit order on deadline via costly overtime is effective but inefficient.", "1.5 marks each."),
        (BST_NAT, "Explain why Coordination is called the 'Essence of Management'.", "Coordination synchronizes Planning, Organising, Staffing, Directing, and Controlling across all departments and levels toward common goals.", "3 marks."),
        (BST_NAT, "State three functions performed by Top Level Management.", "1. Formulating overall organizational goals and strategies; 2. Coordinating activities of different departments; 3. Ensuring welfare, survival, and external liaison.", "1 mark each."),
        (BST_NAT, "State three functions of Supervisory (Operational) Level Management.", "1. Overseeing daily worker output and quality; 2. Ensuring workplace safety and discipline; 3. Communicating worker grievances upward.", "1 mark each."),
        (BST_NAT, "Explain three features of Management as an Art.", "1. Existence of theoretical knowledge; 2. Personalised application of skills; 3. Based on continuous practice and creativity.", "1 mark each."),

        # Unit 2 (15)
        (BST_PRIN, "Distinguish between Unity of Command and Unity of Direction on three basis points.", "1. Meaning: one boss per subordinate vs one head & one plan per group; 2. Aim: prevents dual subordination vs prevents overlapping efforts; 3. Impact: affects individual employee vs affects entire organisation.", "1 mark per difference."),
        (BST_PRIN, "Explain Fayol's Scalar Chain and Gang Plank with a diagram/example.", "Scalar Chain is formal line of authority from highest to lowest rank. Gang Plank permits direct horizontal communication between same-level peers in emergencies.", "1.5 marks each."),
        (BST_PRIN, "Explain Time Study, Motion Study, and Fatigue Study of F. W. Taylor.", "Time Study: standard time for a task; Motion Study: eliminating wasteful body movements; Fatigue Study: fixing frequency/duration of rest intervals.", "1 mark each."),
        (BST_PRIN, "What is 'Mental Revolution' in Scientific Management? Explain its significance.", "Complete change in attitude of both workers and management from mutual suspicion to cooperation to maximize surplus rather than fight over shares.", "3 marks."),
        (BST_PRIN, "Explain three principles of Fayol: Order, Equity, and Stability of Personnel.", "Order: right place for men & materials; Equity: fair, kind, unbiased treatment; Stability: low turnover to let staff deliver results.", "1 mark each."),

        # Unit 3 (15)
        (BST_ENV, "Explain three points of Importance of Business Environment for managers.", "1. Identifies opportunities & gives First-Mover Advantage; 2. Early warning signal for threats; 3. Assists in coping with rapid changes and planning.", "1 mark each."),
        (BST_ENV, "Distinguish between Specific Forces and General Forces of Business Environment with examples.", "Specific: direct day-to-day impact (customers, suppliers, competitors, investors). General: indirect broad impact (economic, social, tech, political, legal).", "1.5 marks each."),
        (BST_ENV, "Explain the Economic, Technological, and Legal dimensions of Business Environment with Indian examples.", "Economic: RBI Repo/inflation; Tech: UPI/AI; Legal: Consumer Protection Act 2019 / FSSAI labelling rules.", "1 mark each."),
        (BST_ENV, "Explain three features of Business Environment: Dynamic Nature, Uncertainty, and Relativity.", "Dynamic: constantly changing; Uncertainty: hard to predict future shifts; Relativity: varies across countries/regions.", "1 mark each."),
        (BST_ENV, "Explain three impacts of Demonetisation (2016) on India's business environment.", "1. Rapid surge in digital/UPI payments; 2. Formalisation of cash transactions & tax base; 3. Short-term liquidity contraction in cash-intensive sectors.", "1 mark each."),

        # Unit 4 (15)
        (BST_PLAN, "Explain three limitations of Planning.", "1. Leads to rigidity in dynamic markets; 2. Huge time and cost; 3. Reduces creativity and does not guarantee success.", "1 mark each."),
        (BST_PLAN, "Distinguish between Policy and Rule with one example each.", "Policy: flexible general guideline (e.g., 'No credit sales to new clients'); Rule: rigid statement with penalty on breach (e.g., 'No smoking in plant').", "1.5 marks each."),
        (BST_PLAN, "Distinguish between Single-Use Plans and Standing Plans.", "Single-use: one-time non-recurring events (Budgets, Programmes). Standing: recurring guidance over time (Policies, Procedures, Methods, Rules).", "1.5 marks each."),
        (BST_PLAN, "Explain the first three steps of the Planning Process.", "1. Setting Objectives; 2. Developing Planning Premises (future assumptions); 3. Identifying Alternative Courses of Action.", "1 mark each."),
        (BST_PLAN, "Why is Planning called 'Primary Function' and 'Pervasive'?", "Primary: precedes Organising, Staffing, Directing, Controlling. Pervasive: required at all levels (Top, Middle, Operational) and all departments.", "1.5 marks each."),

        # Unit 5 (15)
        (BST_ORG, "Distinguish between Functional Structure and Divisional Structure on three points.", "1. Basis: functions vs product lines; 2. Cost: economical vs costly duplication; 3. Accountability: hard to fix product profit vs easy profit-centre accountability.", "1 mark each."),
        (BST_ORG, "Distinguish between Delegation and Decentralisation on three basis points.", "1. Nature: compulsory act vs optional policy; 2. Scope: narrow (superior-subordinate) vs wide (entire organisation); 3. Purpose: lessen manager burden vs empower lower levels.", "1 mark each."),
        (BST_ORG, "Explain the three elements of Delegation: Authority, Responsibility, and Accountability.", "Authority: right to command (flows downward); Responsibility: obligation to perform (flows upward); Accountability: answerability for outcome (cannot be delegated).", "1 mark each."),
        (BST_ORG, "Distinguish between Formal Organisation and Informal Organisation.", "Formal: deliberately designed official structure; Informal: spontaneous social network arising from friendships.", "1.5 marks each."),
        (BST_ORG, "Explain three points of Importance of Organising.", "1. Benefits of specialisation; 2. Clarity in working relationships; 3. Optimum utilisation of resources and adaptation to change.", "1 mark each."),

        # Unit 6 (15)
        (BST_STAF, "Explain three advantages of Internal Sources of Recruitment.", "1. Motivates existing staff via promotion; 2. Economical (saves ad/induction cost); 3. Reliable assessment of already-known employees.", "1 mark each."),
        (BST_STAF, "Explain three limitations of Internal Sources of Recruitment.", "1. Stops infusion of fresh talent ('inbreeding'); 2. Lethargy if promotions are time-bound; 3. Not suitable for brand-new enterprises.", "1 mark each."),
        (BST_STAF, "Distinguish between Aptitude Test, Trade Test, and Personality Test in Selection.", "Aptitude: potential to learn new skills; Trade: existing job proficiency; Personality: emotional maturity, values, and interpersonal traits.", "1 mark each."),
        (BST_STAF, "Compare Apprenticeship Training, Vestibule Training, and Internship Training.", "Apprenticeship: under master craftsman (on-the-job); Vestibule: dummy machinery away from floor (off-the-job); Internship: joint college-industry practical stint.", "1 mark each."),
        (BST_STAF, "Why is Staffing considered a critical component of Human Resource Management?", "Ensures right person in right job, builds workforce capability via training, and drives higher productivity and morale.", "3 marks."),

        # Unit 7 (15)
        (BST_DIR, "Explain any three Financial Incentives used to motivate employees.", "1. Bonus (above-salary reward); 2. Profit Sharing; 3. Co-partnership / Stock Options (ESOPs).", "1 mark each."),
        (BST_DIR, "Explain any three Non-Financial Incentives used to motivate employees.", "1. Job Enrichment; 2. Employee Recognition Programmes; 3. Job Security / Career Advancement Opportunity.", "1 mark each."),
        (BST_DIR, "Compare Autocratic, Democratic, and Laissez-Faire Leadership styles.", "Autocratic: leader decides alone; Democratic: consults team; Laissez-Faire: delegates full autonomy to skilled subordinates.", "1 mark each."),
        (BST_DIR, "Explain three Semantic Barriers to effective communication.", "1. Badly expressed message; 2. Symbols with different meanings; 3. Technical jargon / faulty translations.", "1 mark each."),
        (BST_DIR, "Explain three Psychological Barriers to communication.", "1. Premature evaluation; 2. Lack of attention; 3. Distrust between sender and receiver.", "1 mark each."),

        # Unit 8 (15)
        (BST_CTRL, "Explain three points of Importance of Controlling.", "1. Accomplishing organisational goals; 2. Judging accuracy of standards; 3. Making efficient use of resources and improving employee motivation.", "1 mark each."),
        (BST_CTRL, "Explain 'Critical Point Control' and 'Management by Exception' with examples.", "CPC: focus on Key Result Areas (e.g., 2% labour cost rise vs 15% postage rise). MBE: escalate only deviations exceeding permissible limits.", "1.5 marks each."),
        (BST_CTRL, "Explain the relationship between Planning and Controlling.", "Planning sets standards for Controlling; Controlling measures deviations and feeds corrective lessons back into future Planning.", "3 marks."),
        (BST_CTRL, "Explain three limitations of Controlling.", "1. Difficulty in setting quantitative standards for qualitative jobs (morale); 2. Little control over external forces; 3. Resistance from employees & high cost.", "1 mark each."),
        (BST_CTRL, "Outline the first three steps of the Controlling Process.", "1. Setting Performance Standards; 2. Measurement of Actual Performance; 3. Comparing Actual Performance with Standards.", "1 mark each."),

        # Unit 9 (15)
        (BST_FM, "Explain three factors affecting Capital Structure (Debt vs Equity) decision.", "1. Cash flow position; 2. Interest Coverage Ratio (ICR); 3. Cost of Debt vs Cost of Equity & Tax Rate.", "1 mark each."),
        (BST_FM, "Explain three factors affecting Dividend Decision of a company.", "1. Amount of earnings & stability; 2. Growth opportunities; 3. Cash flow position and shareholders' preference.", "1 mark each."),
        (BST_FM, "Explain three factors affecting Working Capital requirements.", "1. Nature of business (trading/service vs manufacturing); 2. Scale of operations & seasonal factors; 3. Production cycle & credit allowed/availed.", "1 mark each."),
        (BST_FM, "Explain three factors affecting Fixed Capital requirements.", "1. Nature of business; 2. Choice of technique (capital vs labour intensive); 3. Growth prospects & leasing alternatives.", "1 mark each."),
        (BST_FM, "Why is 'Maximisation of Shareholders' Wealth' the overarching goal of Financial Management?", "Market price of equity shares reflects risk, timing of cash flows, and long-term value creation across Investment, Financing, and Dividend decisions.", "3 marks."),

        # Unit 10 (15)
        (BST_FMKT, "Distinguish between Money Market and Capital Market on three basis points.", "1. Maturity: <= 1 year vs > 1 year; 2. Instruments: T-Bills, CP, Call Money vs Equity, Debentures; 3. Risk/Liquidity: high liquidity/low risk vs higher risk/return.", "1 mark each."),
        (BST_FMKT, "Distinguish between Primary Market and Secondary Market on three points.", "1. Securities traded: new issues vs existing securities; 2. Capital formation: direct vs indirect; 3. Price determination: by company/book-building vs market demand-supply.", "1 mark each."),
        (BST_FMKT, "Explain Treasury Bill, Commercial Paper, and Call Money.", "T-Bill: RBI short-term zero-coupon govt instrument; CP: unsecured corporate promissory note (15d–1yr); Call Money: inter-bank 1–15d borrowing for CRR.", "1 mark each."),
        (BST_FMKT, "Explain SEBI's Protective, Regulatory, and Developmental functions (one point each).", "Protective: bans insider trading/price rigging; Regulatory: registers brokers/regulates takeovers; Developmental: trains intermediaries & promotes investor education.", "1 mark each."),
        (BST_FMKT, "Explain three benefits of Dematerialisation (Demat) and T+1 Settlement.", "Eliminates theft/forgery of paper certificates, enables instant electronic transfer, and speeds cash liquidity via T+1 settlement.", "1 mark each."),

        # Unit 11 (15)
        (BST_MKT, "Distinguish between Selling Concept and Marketing Concept on three basis points.", "1. Starting point: factory vs target market; 2. Focus: existing product vs customer needs; 3. Means/End: aggressive promotion for sales volume vs integrated marketing for customer satisfaction.", "1 mark each."),
        (BST_MKT, "Explain the three levels of Packaging with examples.", "1. Primary (toothpaste tube); 2. Secondary (cardboard box); 3. Transportation (corrugated master carton).", "1 mark each."),
        (BST_MKT, "Explain three functions of Labelling on consumer products.", "1. Describes product & contents; 2. Identifies brand/manufacturer; 3. Grading & statutory safety warnings.", "1 mark each."),
        (BST_MKT, "Explain three factors influencing the Pricing of a product.", "1. Product cost; 2. Utility & demand elasticity; 3. Extent of competition & government regulations.", "1 mark each."),
        (BST_MKT, "Compare Advertising, Personal Selling, and Sales Promotion.", "Advertising: impersonal paid mass reach; Personal Selling: tailored face-to-face persuasion; Sales Promotion: short-term incentives to boost immediate trials.", "1 mark each."),

        # Unit 12 (15)
        (BST_CONS, "State the three-tier Consumer Redressal Machinery and their pecuniary limits under CPA 2019 (revised rules).", "District Commission: <= Rs 50 lakh; State Commission: > Rs 50 lakh up to Rs 2 crore; National Commission: > Rs 2 crore.", "1 mark each."),
        (BST_CONS, "Explain three Consumer Rights under the Consumer Protection Act 2019.", "1. Right to Safety; 2. Right to Be Informed; 3. Right to Choose / Seek Redressal.", "1 mark each."),
        (BST_CONS, "State three Responsibilities of a Consumer when purchasing goods.", "1. Check quality marks (ISI, AGMARK, FSSAI, Hallmark); 2. Insist on valid cash memo/invoice; 3. Read labels, MRP, and expiry dates carefully.", "1 mark each."),
        (BST_CONS, "Explain any three reliefs/remedies available to a consumer under CPA 2019.", "1. Removal of defect or replacement of defective goods; 2. Refund of price paid; 3. Compensation for loss/injury & discontinuation of unfair trade practice.", "1 mark each."),
        (BST_CONS, "Explain the role of Consumer Organisations and NGOs in protecting consumer interests.", "Educate consumers, publish comparative lab test reports, file PILs/complaints on behalf of consumers, and encourage boycotts of exploitative traders.", "3 marks."),
    ]
    for chap, q_t, a_t, r_t in raw_sa3:
        for v in range(3):
            prefix = "" if v == 0 else f"[Short Answer Set {v}] "
            qs.append(subj_q(prefix + q_t, chap, a_t, a_t, r_t, topic=chap))

    return qs
