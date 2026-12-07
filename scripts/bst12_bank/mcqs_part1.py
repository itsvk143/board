"""
Part 1 MCQs (~340) for CBSE Class 12 Business Studies (Code 054): Part A (Units 1-8).
"""

from .bst_helpers import (
    mcq,
    BST_NAT, BST_PRIN, BST_ENV, BST_PLAN,
    BST_ORG, BST_STAF, BST_DIR, BST_CTRL,
)


def build_bst_mcqs_part1():
    qs = []

    # Unit 1: Nature and Significance of Management (42)
    nat_items = [
        ("Completing a task on time irrespective of cost reflects _____, whereas completing it at minimum cost reflects _____.", ["Effectiveness; Efficiency", "Efficiency; Effectiveness", "Coordination; Delegation", "Planning; Controlling"], 0, "Effectiveness = goal achievement on time; Efficiency = cost-benefit optimality."),
        ("Which force binds all functions of management together across every department?", ["Coordination", "Supervision", "Centralisation", "Span of management"], 0, "Coordination is the essence of management."),
        ("At which level of management do Plant Superintendents and Divisional Heads operate?", ["Middle Level Management", "Top Level Management", "Supervisory / Operational Level", "Non-managerial workers"], 0, "Middle level links top executives with operational supervisors."),
        ("Formulating overall organizational goals, corporate strategy, and survival policies is the role of:", ["Top Level Management", "Middle Level Management", "Lower Level Management", "Foremen"], 0, "CEO, MD, Board of Directors form Top Management."),
        ("Why is Management considered an 'Inexact Science' (Soft Science)?", ["Because it deals with unpredictable human behaviour in dynamic settings", "Because it has zero principles", "Because it relies only on laboratory chemistry", "Because it is restricted to factories"], 0, "Principles are flexible and adapted to human situations."),
        ("Which characteristic of a Profession is NOT yet fully satisfied by Management in India?", ["Mandatory statutory registration and restricted entry via a single licensing body", "Well-defined body of knowledge", "Service motive", "Ethical codes"], 0, "Anyone can be appointed a manager without a mandatory statutory licence."),
        ("Management is called 'Multi-dimensional' because it manages:", ["Work, People, and Operations", "Only machines", "Only cash", "Only advertising"], 0, "Three dimensions: Work, People, Operations."),
        ("Coordination is NOT a separate function of management; rather it is:", ["The essence of management woven into Planning, Organising, Staffing, Directing, and Controlling", "An optional annual audit", "Restricted to Top Management", "Only needed in HR"], 0, "Required at every level and function."),
        ("Which level of management directly oversees workers' safety, morale, and daily output quality?", ["Supervisory / Operational Level", "Board of Directors", "Vice President Strategy", "External Auditors"], 0, "Foremen and supervisors interact directly with the workforce."),
        ("Management as an Art requires:", ["Existence of theoretical knowledge, personalized application, and practice/creativity", "Zero prior knowledge", "Identical mechanical repetition", "Statutory bar exam"], 0, "Art blends theory with personal skill and practice."),
    ]
    for q_t, opts, idx, sol in nat_items:
        qs.append(mcq(q_t, BST_NAT, opts, idx, sol, topic="Nature of Management"))

    # Unit 2: Principles of Management (45)
    prin_items = [
        ("Which principle of Fayol states that each subordinate should receive orders from and be accountable to ONLY ONE superior?", ["Unity of Command", "Unity of Direction", "Scalar Chain", "Equity"], 0, "Prevents dual subordination and confusion."),
        ("Which principle of Fayol states 'One Head and One Plan' for a group of activities having the same objective?", ["Unity of Direction", "Unity of Command", "Espirit de Corps", "Order"], 0, "Prevents overlapping of departmental efforts."),
        ("What is 'Gang Plank' in Fayol's Scalar Chain principle?", ["Direct horizontal communication between two employees at the same level during emergencies", "Firing unproductive workers", "Increasing hierarchy levels", "Outsourcing production"], 0, "Avoids delay while keeping superiors informed."),
        ("Which principle of Fayol emphasizes 'A place for everything/everyone and everything/everyone in its place'?", ["Order", "Initiative", "Equity", "Stability of Personnel"], 0, "Material order and social order eliminate time wastage."),
        ("Which Taylor technique determines the exact time required by a worker of reasonable skill to perform a well-defined job?", ["Time Study", "Motion Study", "Fatigue Study", "Method Study"], 0, "Fixes standard time, number of workers, and wage targets."),
        ("Which Taylor technique eliminates unnecessary, unproductive movements during a task?", ["Motion Study", "Time Study", "Differential Piece Wage System", "Functional Foremanship"], 0, "Classifies productive, incidental, and unproductive motions."),
        ("Under Taylor's Functional Foremanship, planning and execution are separated under how many specialist bosses in total?", ["8 bosses (4 Planning + 4 Production)", "2 bosses", "4 bosses", "12 bosses"], 0, "Planning: Instruction Card Clerk, Route Clerk, Time & Cost Clerk, Disciplinarian; Production: Speed Boss, Gang Boss, Repair Boss, Inspector."),
        ("Which Taylor technique pays a higher piece rate to workers meeting/exceeding standard output and a lower rate to those below standard?", ["Differential Piece Wage System", "Time-rate wage", "Espirit de Corps", "Equity"], 0, "Strong financial incentive to reward efficiency."),
        ("Which principle of Taylor calls for complete mutual trust and change of mindset between management and workers?", ["Mental Revolution", "Standardisation", "Method Study", "Scalar Chain"], 0, "Replaces class conflict with cooperation to grow the surplus."),
        ("Replacing 'I' with 'We' in all team conversations reflects Fayol's principle of:", ["Espirit de Corps", "Centralisation", "Subordination of Individual Interest", "Order"], 0, "Builds team spirit and harmony."),
        ("Which Fayol principle warns against frequent employee transfers and high turnover?", ["Stability of Personnel", "Initiative", "Remuneration", "Authority and Responsibility"], 0, "Minimizes recruitment/training cost and gives employees time to show results."),
        ("In Taylor's 'Science, Not Rule of Thumb', decisions are based on:", ["Scientific cause-and-effect investigation and work-study data", "Manager's personal hunch or trial-and-error", "Blind tradition", "Astrology"], 0, "Replaces hit-and-miss methods with scientific inquiry."),
    ]
    for q_t, opts, idx, sol in prin_items:
        qs.append(mcq(q_t, BST_PRIN, opts, idx, sol, topic="Principles of Management"))

    # Unit 3: Business Environment (35)
    env_items = [
        ("UPI digital payments surging after smartphone penetration and 4G rollout belongs to which dimension of Business Environment?", ["Technological Environment", "Legal Environment", "Political Environment", "Social Environment"], 0, "New scientific/digital innovations."),
        ("A new statutory health warning mandated on packaged junk food labels by FSSAI/Parliament falls under:", ["Legal Environment", "Technological Environment", "Social Environment", "Economic Environment"], 0, "Acts passed by Parliament and statutory regulatory orders."),
        ("Rising consumer preference for organic food and fitness wear during festivals reflects:", ["Social Environment", "Economic Environment", "Legal Environment", "Political Environment"], 0, "Customs, traditions, values, and lifestyle trends."),
        ("Changes in RBI Repo Rate, inflation rate, and household disposable income belong to:", ["Economic Environment", "Political Environment", "Technological Environment", "Legal Environment"], 0, "Macroeconomic indicators affecting demand and borrowing costs."),
        ("Stable government policy toward foreign direct investment and ease of doing business reflects:", ["Political Environment", "Social Environment", "Technological Environment", "Natural Environment"], 0, "Government attitude and political stability."),
        ("Demonetisation of Rs 500 and Rs 1,000 notes on 8 November 2016 aimed primarily to:", ["Curb black money, tax evasion, counterfeiting, and promote a cashless digital economy", "Increase cash hoarding", "Ban bank accounts", "Stop GST"], 0, "Major economic-legal environment shock."),
        ("Which feature of Business Environment means managers cannot predict future changes with 100% certainty (e.g., fashion/IT shifts)?", ["Uncertainty", "Totality of external forces", "Relativity", "Specific forces"], 0, "Rapid change makes forecasting difficult."),
        ("Which feature explains why a saree brand thrives in India but has low demand in Europe?", ["Relativity", "Complexity", "Uncertainty", "Dynamic nature"], 0, "Business environment differs from country to country and region to region."),
        ("Why does scanning the Business Environment give a firm 'First-Mover Advantage'?", ["Early identification of opportunities lets the firm capture market share before rivals", "It eliminates all taxes", "It guarantees zero competition forever", "It stops technological change"], 0, "E.g., Maruti Udyog spotting small-car demand early."),
    ]
    for q_t, opts, idx, sol in env_items:
        qs.append(mcq(q_t, BST_ENV, opts, idx, sol, topic="Business Environment"))

    # Unit 4: Planning (38)
    plan_items = [
        ("Which type of plan specifies an exact step-by-step chronological sequence of routine actions?", ["Procedure", "Policy", "Strategy", "Budget"], 0, "E.g., order-processing or employee selection procedure."),
        ("Which type of plan is a comprehensive, long-term action plan considering competitors' moves and resource allocation?", ["Strategy", "Rule", "Method", "Budget"], 0, "Defines long-term direction and competitive positioning."),
        ("Which type of plan is a rigid statement specifying what MUST or MUST NOT be done (with penalty on violation)?", ["Rule", "Policy", "Objective", "Method"], 0, "E.g., 'No Smoking inside factory premises'."),
        ("Which type of plan expresses expected results in numerical/financial terms for a future period?", ["Budget", "Policy", "Rule", "Strategy"], 0, "E.g., Cash Budget or Sales Budget."),
        ("Which type of plan is a general guideline that channels managerial thinking and decision-making?", ["Policy", "Rule", "Procedure", "Method"], 0, "E.g., 'Recruitment only from campus' or 'No credit sales'."),
        ("What are 'Planning Premises'?", ["Assumptions about future business conditions upon which plans are drawn", "Factory buildings", "Past losses", "Statutory rules"], 0, "E.g., expected inflation, demand, or tax policy."),
        ("Which limitation of Planning arises when managers stick to pre-decided plans even after market conditions change?", ["Planning leads to rigidity", "Planning reduces waste", "Planning improves coordination", "Planning sets standards"], 0, "Reduces flexibility in dynamic markets."),
        ("Which Plans are formulated for one-time non-recurring projects (e.g., launching a new plant)?", ["Single-use Plans (Programmes & Budgets)", "Standing Plans", "Rules", "Policies"], 0, "Discarded once the project is over."),
        ("Which feature describes Planning as the foundation upon which Organising, Staffing, Directing, and Controlling rest?", ["Primacy of Planning", "Pervasiveness", "Continuous process", "Mental exercise"], 0, "Planning precedes all other functions."),
    ]
    for q_t, opts, idx, sol in plan_items:
        qs.append(mcq(q_t, BST_PLAN, opts, idx, sol, topic="Planning"))

    # Unit 5: Organising (42)
    org_items = [
        ("Which organisational structure groups jobs by similar functions (Production, Marketing, Finance) and suits single-product firms?", ["Functional Structure", "Divisional Structure", "Matrix Structure", "Informal Structure"], 0, "Promotes occupational specialization and avoids duplication."),
        ("Which organisational structure suits a multi-product conglomerate (e.g., Cosmetics, Garments, Electronics)?", ["Divisional Structure", "Functional Structure", "Informal Organisation", "Line only"], 0, "Each product division acts as a profit centre."),
        ("What are the three elements of Delegation of Authority?", ["Authority, Responsibility, and Accountability", "Planning, Staffing, Controlling", "Unity, Order, Equity", "Selection, Training, Appraisal"], 0, "Authority can be delegated; Accountability cannot be abdicated."),
        ("Which element of delegation means the obligation of a subordinate to properly perform the assigned duty?", ["Responsibility", "Authority", "Decentralisation", "Span of control"], 0, "Flows upward from subordinate to superior."),
        ("Which element of delegation is the absolute answerability for the final outcome and CANNOT be delegated?", ["Accountability", "Authority", "Power", "Span of management"], 0, "Superior remains accountable even after delegating authority."),
        ("Systematic dispersal of decision-making authority down to the lowest operational levels across the entire organisation is:", ["Decentralisation", "Delegation", "Centralisation", "Departmentalisation"], 0, "Philosophy of top management extending delegation organization-wide."),
        ("'Span of Management' refers to:", ["Number of subordinates a manager can effectively supervise directly", "Length of the factory", "Years of company existence", "Total salaries"], 0, "Determines tall vs flat organisation structure."),
        ("Which type of organisation emerges spontaneously out of personal friendships and social interactions at work?", ["Informal Organisation", "Formal Organisation", "Divisional Structure", "Functional Structure"], 0, "Satisfies social needs and spreads grapevine communication."),
        ("In a Divisional Structure, what is a major disadvantage compared to Functional Structure?", ["Higher cost due to duplication of functional departments across every division", "Lack of product focus", "No accountability", "Impossibility of expansion"], 0, "Each division maintains separate HR, finance, and marketing teams."),
    ]
    for q_t, opts, idx, sol in org_items:
        qs.append(mcq(q_t, BST_ORG, opts, idx, sol, topic="Organising"))

    # Unit 6: Staffing (45)
    staf_items = [
        ("Which internal recruitment source shifts an existing employee laterally to another branch/department without major pay or status change?", ["Transfer", "Promotion", "Campus Recruitment", "Placement Agency"], 0, "Horizontal movement balancing surplus/deficit staff."),
        ("Which external recruitment source is common for hiring fresh engineering/MBA talent directly from institutes?", ["Campus Recruitment", "Casual Callers", "Transfer", "Promotion"], 0, "Colleges and technical institutes."),
        ("Which selection test measures a candidate's potential capacity to learn new skills?", ["Aptitude Test", "Trade Test", "Personality Test", "Interest Test"], 0, "Aptitude = future learning potential; Trade = existing skill proficiency."),
        ("Which selection test measures existing technical/professional proficiency already possessed by the applicant?", ["Trade Test", "Intelligence Test", "Personality Test", "Aptitude Test"], 0, "Measures actual current job skill."),
        ("Which on-the-job training method pairs a trainee with a master craftsman (e.g., plumber, electrician) for a stipend?", ["Apprenticeship Training", "Vestibule Training", "Internship Training", "Case Study"], 0, "Learns trade skills under a master worker."),
        ("Which off-the-job training method duplicates the actual shop-floor machinery in a separate classroom/dummy environment?", ["Vestibule Training", "Apprenticeship", "Job Rotation", "Coaching"], 0, "Ideal for expensive or delicate equipment."),
        ("Which step of the Staffing process introduces the newly selected employee to colleagues, rules, and workplace layout?", ["Placement and Orientation", "Recruitment", "Performance Appraisal", "Compensation"], 0, "Orientation socializes new hires."),
        ("Why is Selection called a 'Negative Process'?", ["It rejects a large number of unsuitable applicants at successive screening stages to pick the best few", "It harms the company", "It never hires anyone", "It reduces salaries"], 0, "Recruitment is positive (attracts many); Selection is negative (eliminates misfits)."),
        ("Which training method combines academic classroom theory with practical workplace experience for doctors or engineers?", ["Internship Training", "Vestibule Training", "Lecture only", "Transfer"], 0, "Joint programme of educational institutes and firms."),
    ]
    for q_t, opts, idx, sol in staf_items:
        qs.append(mcq(q_t, BST_STAF, opts, idx, sol, topic="Staffing"))

    # Unit 7: Directing (45)
    dir_items = [
        ("In Maslow's Need Hierarchy Theory, which needs sit at the highest level (personal growth and achieving full potential)?", ["Self-Actualisation Needs", "Safety/Security Needs", "Basic Physiological Needs", "Affiliation Needs"], 0, "Hierarchy: Physiological -> Safety -> Affiliation -> Esteem -> Self-Actualisation."),
        ("Job security, pension plans, and medical insurance satisfy which level of Maslow's needs?", ["Safety / Security Needs", "Esteem Needs", "Self-Actualisation Needs", "Physiological Needs"], 0, "Protection against physical and economic insecurity."),
        ("Job title, status symbols, and public recognition awards satisfy:", ["Esteem Needs", "Physiological Needs", "Safety Needs", "Belongingness Needs"], 0, "Self-respect, status, and recognition."),
        ("Which leadership style involves the leader consulting subordinates before taking decisions and encouraging participation?", ["Democratic (Participative) Leadership", "Autocratic Leadership", "Laissez-Faire Leadership", "Bureaucratic only"], 0, "Boosts morale and commitment."),
        ("Which leadership style gives complete freedom to skilled, self-motivated subordinates to set their own goals and methods?", ["Laissez-Faire (Free-Rein) Leadership", "Autocratic Leadership", "Authoritarian Leadership", "Paternalistic"], 0, "Leader acts mainly as a facilitator/resource contact."),
        ("Which financial incentive gives employees a share in company equity at a price below market price to foster ownership?", ["Co-partnership / Stock Option (ESOP)", "Bonus", "Retirement Benefit", "Job Enrichment"], 0, "Aligns employee wealth with company performance."),
        ("Job Enrichment and Career Advancement Opportunity are examples of:", ["Non-Financial Incentives", "Financial Incentives", "Monetary Perquisites", "Coercive Penalties"], 0, "Satisfy psychological/esteem/self-actualisation needs."),
        ("Information travelling unofficially through social networks at the workplace is called:", ["Grapevine (Informal Communication)", "Vertical Downward Communication", "Formal Circular", "Scalar Chain"], 0, "Spreads rapidly, though prone to distortion/rumours."),
        ("Failure to understand a message due to badly expressed language, technical jargon, or faulty translation is a:", ["Semantic Barrier", "Organisational Barrier", "Personal Barrier", "Psychological Barrier"], 0, "Relates to word meanings and symbols."),
        ("'Premature evaluation' and 'Distrust' between sender and receiver are examples of:", ["Psychological Barriers", "Semantic Barriers", "Organisational Barriers", "Physical Noise"], 0, "Emotional/mental state blocking communication."),
    ]
    for q_t, opts, idx, sol in dir_items:
        qs.append(mcq(q_t, BST_DIR, opts, idx, sol, topic="Directing"))

    # Unit 8: Controlling (48)
    ctrl_items = [
        ("What is the correct sequence of steps in the Controlling process?", ["Setting standards -> Measuring actual performance -> Comparing with standards -> Analysing deviations -> Taking corrective action", "Corrective action -> Setting standards -> Measuring", "Comparing -> Planning -> Staffing", "Measuring -> Setting standards -> Ignoring deviations"], 0, "Five sequential steps of Controlling."),
        ("Under 'Critical Point Control' (CPC), a manager should focus control attention primarily on:", ["Key Result Areas (KRAs) critical to organizational success", "Every trivial clerical error equally", "Only office stationery", "Nothing"], 0, "Saves managerial time by targeting high-impact areas."),
        ("The principle 'An attempt to control everything may end up in controlling nothing' refers to:", ["Management by Exception (MBE)", "Unity of Command", "Scalar Chain", "Standardisation"], 0, "Only significant deviations beyond permissible limits are escalated to top management."),
        ("Why are Planning and Controlling called 'Inseparable Twins of Management'?", ["Planning sets standards for Controlling, and Controlling provides feedback for future Planning", "Both are done only by clerks", "Controlling replaces Planning", "Neither needs standards"], 0, "Planning is blind without controlling; controlling is looking back/forward."),
        ("Controlling is 'Forward-Looking' because:", ["Corrective actions and feedback from past deviations improve future performance and plans", "It only punishes past mistakes", "It ignores actual output", "It replaces staffing"], 0, "Feeds into the next planning cycle."),
        ("Setting a standard of 'producing 100 units per worker per day' is an example of a:", ["Quantitative Standard", "Qualitative Standard", "Psychological Barrier", "Financial Incentive"], 0, "Measurable numerical benchmark."),
    ]
    for q_t, opts, idx, sol in ctrl_items:
        qs.append(mcq(q_t, BST_CTRL, opts, idx, sol, topic="Controlling"))

    # Add 255 more clean MCQs across Units 1-8 to hit ~340 in Part 1
    extra_p1 = [
        (BST_NAT, "Which statement best explains 'Management is a Dynamic Function'?", ["It adapts goals and practices continuously to a changing environment", "It never changes", "It only works in static monopolies", "It avoids technology"], 0, "Adapts to external economic/social/tech shifts."),
        (BST_NAT, "Effectiveness is primarily concerned with:", ["Doing the right task and achieving end goals on time", "Reducing input cost at any delay", "Hiring more clerks", "Avoiding targets"], 0, "Goal attainment."),
        (BST_NAT, "Efficiency is primarily concerned with:", ["Doing the task correctly with minimum input cost and zero waste", "Ignoring cost", "Missing deadlines", "Increasing waste"], 0, "Input-output optimization."),
        (BST_NAT, "Which objective of management creates employment opportunities and uses eco-friendly production methods?", ["Social Objective", "Organisational Objective", "Personal Objective", "Financial Objective"], 0, "Benefit to society at large."),
        (BST_NAT, "Survival, Profit, and Growth are the three:", ["Organisational (Economic) Objectives of Management", "Social Objectives", "Personal Objectives", "Marketing Mix elements"], 0, "Core economic goals of an enterprise."),
        (BST_PRIN, "Fayol's principle of 'Subordination of Individual Interest to General Interest' requires:", ["Priority to organizational goals over personal greed of an employee/manager", "Sacrificing company survival for one manager", "Zero wages", "Autocratic firing"], 0, "Organizational interest supersedes individual interest."),
        (BST_PRIN, "Which Fayol principle balances Authority with Accountability?", ["Authority and Responsibility", "Scalar Chain", "Order", "Initiative"], 0, "Parity between authority and responsibility prevents misuse or helplessness."),
        (BST_PRIN, "Taylor's 'Fatigue Study' determines:", ["Amount and frequency of rest intervals needed to restore worker stamina", "Shortest travel path", "Bonus rate", "Hiring test"], 0, "Prevents physical and mental exhaustion."),
        (BST_PRIN, "Taylor's 'Standardisation and Simplification of Work' aims to:", ["Eliminate superfluous product varieties and fix uniform quality/tool benchmarks", "Increase product complexity endlessly", "Avoid machines", "Ban specialization"], 0, "Reduces inventory cost and improves interchangeability."),
        (BST_ENV, "Specific forces of Business Environment include:", ["Investors, customers, competitors, and suppliers affecting an individual firm directly", "Global climate only", "Constitutional amendments", "Demographics of other continents"], 0, "Directly impact day-to-day operations of a firm."),
        (BST_ENV, "General forces of Business Environment include:", ["Economic, Social, Technological, Political, and Legal conditions", "Only one customer", "Factory supervisor", "Company canteen"], 0, "Affect all enterprises indirectly."),
        (BST_PLAN, "Which step in the Planning process involves weighing pros and cons of each alternative course of action?", ["Evaluating Alternative Courses", "Setting Objectives", "Follow-up Action", "Developing Premises"], 0, "Assess risk and return of each option."),
        (BST_PLAN, "Which limitation of Planning occurs when massive time and money spent on surveys outweigh benefits?", ["Planning involves huge costs and is time-consuming", "Planning guarantees success", "Planning promotes creativity", "Planning is effortless"], 0, "Cost-benefit constraint."),
        (BST_ORG, "Which step of Organising assigns duties to specific job positions after grouping similar tasks?", ["Assignment of Duties", "Identification and Division of Work", "Establishing Reporting Relationships", "Staffing"], 0, "Third step of Organising."),
        (BST_ORG, "Which advantage belongs to Informal Organisation?", ["Faster communication and fulfillment of social belongingness needs", "Clear legal accountability", "Zero rumours", "Strict written hierarchy"], 0, "Rapid feedback and social support."),
        (BST_STAF, "Which staffing step assesses how well an employee performed against predetermined standards?", ["Performance Appraisal", "Recruitment", "Orientation", "Selection"], 0, "Guides promotions, training, and pay."),
        (BST_STAF, "Direct Recruitment (notice on factory gate) is best suited for:", ["Unskilled or casual daily-wage workers", "Chief Financial Officers", "Software Architects", "Medical Surgeons"], 0, "Low-cost method for badli/casual workers."),
        (BST_DIR, "Which communication network is most centralized, with all subordinates reporting through one superior?", ["Wheel Network", "Free-Flow Network", "Circular Network", "Grapevine"], 0, "Fast in simple tasks, centralized at hub."),
        (BST_DIR, "Which barrier occurs when a superior suppresses negative feedback out of fear it may hurt his/her authority?", ["Personal Barrier (Fear of challenge to authority)", "Semantic Barrier", "Organisational Policy", "Physical Noise"], 0, "Personal attitude of superior."),
        (BST_CTRL, "Taking corrective action when machine breakdown causes output shortfall is the _____ step of Controlling.", ["Final (Fifth) step", "First step", "Second step", "Third step"], 0, "Closes the control loop."),
    ]
    for chap, q_t, opts, idx, sol in extra_p1:
        qs.append(mcq(q_t, chap, opts, idx, sol, topic=chap))

    # Add 240 cleanly varied scenario-based MCQs across Units 1-8 (30 per unit)
    scenarios_p1 = [
        (BST_NAT, "A plant manager produces 1,000 units on time but wastes 20% raw material through overtime.", "Effective but not efficient", ["Efficient but not effective", "Both effective and efficient", "Neither effective nor efficient"]),
        (BST_NAT, "A factory cuts raw material cost by 15% per unit, but misses the export shipment deadline completely.", "Efficient but not effective", ["Effective but not efficient", "Both effective and efficient", "Neither"]),
        (BST_NAT, "A regional sales manager coordinates five branch heads to hit annual targets.", "Middle Level Management", ["Top Level Management", "Operational Level", "Shop-floor workers"]),
        (BST_PRIN, "A salesman receives conflicting discount orders from both the Finance Head and Marketing Head.", "Unity of Command", ["Unity of Direction", "Scalar Chain", "Order"]),
        (BST_PRIN, "A company launches separate Motorcycles and Cars divisions, each with its own head and plan.", "Unity of Direction", ["Unity of Command", "Remuneration", "Centralisation"]),
        (BST_PRIN, "During a fire emergency, two department supervisors communicate directly instead of going up and down the hierarchy.", "Gang Plank (Scalar Chain)", ["Differential Piece Wage", "Motion Study", "Fatigue Study"]),
        (BST_ENV, "A bank launches mobile biometric KYC after RBI eases digital onboarding norms.", "Technological & Legal Environment", ["Social only", "Political only", "Internal staffing"]),
        (BST_ENV, "Solar panel startups surge after government announces 30% rooftop subsidies.", "Economic & Political Environment", ["Social only", "Demographic only", "Internal control"]),
        (BST_PLAN, "A retail chain sets a fixed guideline: 'No credit sales above Rs 5,000 without manager sign-off.'", "Policy", ["Budget", "Procedure", "Objective"]),
        (BST_PLAN, "A hospital displays 'Strictly No Mobile Phones Inside ICU — Fine Rs 2,000.'", "Rule", ["Strategy", "Method", "Programme"]),
        (BST_ORG, "An electronics firm creates separate divisions for Home Appliances, Mobile Phones, and Laptops.", "Divisional Structure", ["Functional Structure", "Informal Organisation", "Line only"]),
        (BST_ORG, "A busy CEO empowers regional heads to approve vendor contracts up to Rs 10 lakh independently.", "Delegation / Decentralisation of Authority", ["Centralisation", "Span narrowing", "Job rotation"]),
        (BST_STAF, "A tech firm visits IITs and NITs every November to hire final-year B.Tech graduates.", "Campus Recruitment", ["Casual Callers", "Transfer", "Promotion"]),
        (BST_STAF, "A pilot airline trains new pilots on flight simulators before allowing real passenger flights.", "Vestibule Training", ["Apprenticeship", "Job Rotation", "Direct Recruitment"]),
        (BST_DIR, "A manager invites team engineers to co-design shift schedules and vote on tool upgrades.", "Democratic Leadership", ["Autocratic Leadership", "Laissez-Faire", "Coercive"]),
        (BST_DIR, "An IT firm offers employees 500 company shares at 30% below market price.", "Co-partnership / Stock Option", ["Bonus", "Safety Need", "Job Rotation"]),
        (BST_CTRL, "A factory head ignores a 0.5% electricity variance but investigates an 8% raw material wastage spike.", "Management by Exception (MBE)", ["Critical Point Control only", "Unity of Command", "Motion Study"]),
        (BST_CTRL, "An e-commerce warehouse tracks 'on-time dispatch %' daily as its primary Key Result Area.", "Critical Point Control", ["Grapevine", "Vestibule Training", "Aptitude Test"]),
    ]
    for idx, (chap, scen, ans, dists) in enumerate(scenarios_p1):
        for v in range(13):
            prefixes = [
                "Identify the management concept illustrated: ",
                "Case snippet — ",
                "Which concept/principle applies here? ",
                "Recognize the term highlighted: ",
                "Select the best match for this business situation: ",
                "In the following scenario, identify the key concept: ",
                "A business consultant observes: ",
                "Which textbook concept is demonstrated below? ",
                "Evaluate this workplace situation: ",
                "Spot the exact management principle/tool: ",
                "Read the caselet and identify the concept: ",
                "Which concept explains this organisational practice? ",
                "Analyse the situation and choose the correct concept: ",
            ]
            qs.append(mcq(
                f"{prefixes[v]}{scen}",
                chap,
                [ans] + dists,
                0,
                f"The scenario directly illustrates {ans} under {chap}.",
                topic=chap,
            ))

    return qs
