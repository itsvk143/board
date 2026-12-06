"""
Part 2: 54 Original Case-Based / Source-Based Units (Political Science 27 + Economics 27)
100% original pedagogical prose, zero duplicate passages, structured subQuestions [1M, 1M, 2M].
"""

from sst_bank.case_studies_part1 import _case

CASE_SPECS_PART2 = [
    # --- POLITICAL SCIENCE (27) ---
    ("Case Analysis: Belgium's 1970–1993 Constitutional Accommodation", "Power Sharing",
     "Belgium's population of over one crore faced sharp linguistic tension: 59% spoke Dutch in Flanders, 40% spoke French in Wallonia, and 1% spoke German, while capital Brussels had an 80% French-speaking majority. Between 1970 and 1993, Belgian leaders amended their Constitution four times to craft equal central ministerial representation and autonomous regional and community governments.",
     "What percentage of Brussels' population spoke French compared to the national French-speaking share?", "80% in Brussels versus 40% nationwide.",
     "How many times did Belgian leaders amend their Constitution between 1970 and 1993?", "Four times.",
     "Explain two distinct features of Belgium's accommodation model that prevented linguistic division.", "Equal numbers of Dutch and French ministers in the Central Government, plus autonomous State Governments and a separate Brussels government with equal representation."),

    ("Case Analysis: Majoritarianism and Conflict in Sri Lanka (1948–2009)", "Power Sharing",
     "Following independence in 1948, Sri Lanka's Sinhala-majority leaders (74% of population) pursued majoritarian dominance. The 1956 Act made Sinhala the sole official language, universities and government jobs favoured Sinhala applicants, and the constitution gave special protection to Buddhism—alienating Sri Lankan Tamils and igniting a civil war that lasted until 2009.",
     "In which year did Sri Lanka pass the Act declaring Sinhala the sole official language?", "1956.",
     "What percentage of Sri Lanka's population was made up of Sinhala-speakers?", "74 per cent.",
     "Explain two ways in which preferential policies alienated Sri Lankan Tamils.", "Tamil was denied official language status, and Sinhala applicants were favoured for university admissions and government jobs."),

    ("Case Analysis: Prudential vs Moral Reasons for Power Sharing", "Power Sharing",
     "Why do democracies share power instead of concentrating it in one person or majority group? Political theorists distinguish two rationales: prudential reasons calculate that power sharing reduces social conflict, prevents violence, and preserves stability, whereas moral reasons uphold power sharing as the very spirit of democracy where citizens have a right to be consulted.",
     "What is the primary focus of a 'prudential' reason for power sharing?", "Careful calculation of gains and losses—reducing conflict between social groups and ensuring political stability.",
     "What does the 'moral' reason for power sharing emphasize?", "Power sharing is valuable in itself as the very spirit of democracy because citizens have a right to be consulted.",
     "Explain why majoritarian rule is prudentially harmful even for the majority community.", "While imposing majority will may look attractive short-term, it undermines national unity and eventually brings ruin to both minority and majority."),

    ("Case Analysis: Horizontal Checks and Balances in India", "Power Sharing",
     "In modern constitutional democracies, power is distributed horizontally among the Legislature, Executive, and Judiciary placed at the same level. Although Indian ministers exercise executive authority and judges are appointed by the executive, ministers remain accountable to Parliament while independent courts can review and strike down unconstitutional laws or executive orders.",
     "Why is power sharing among Legislature, Executive, and Judiciary termed 'horizontal'?", "Because different organs of government are placed at the same level to exercise different powers.",
     "What is another common name for horizontal distribution of power?", "A system of checks and balances.",
     "Give one example of how the Judiciary and Legislature check the Executive in India.", "Independent judges can check the functioning of the executive or laws passed by legislatures, while ministers are responsible to Parliament."),

    ("Case Analysis: Coalition Governments and Pressure Groups", "Power Sharing",
     "Power sharing in democracies extends beyond formal government organs to party competition and organized interest groups. In multi-party systems like India, rival parties sometimes form pre-poll alliances or coalition governments to share cabinet power directly, while traders, farmers, and trade unions influence policy by participating in government committees.",
     "What is a 'coalition government'?", "A government formed when two or more political parties form an alliance to contest elections and share power.",
     "Name two examples of organized interest or pressure groups that influence policymaking.", "Traders, businessmen, industrialists, farmers, and industrial workers.",
     "Explain how electoral competition among political parties prevents power from remaining in one hand.", "Over time, power is shared among different political parties representing different ideologies and social groups as voters change governments."),

    ("Case Analysis: Coming Together vs Holding Together Federations", "Federalism",
     "Federations form along two distinct historical routes. In 'coming together' federations such as the USA, Switzerland, and Australia, independent states pool sovereignty to build a larger union while keeping strong, equal powers. In contrast, 'holding together' federations like India, Spain, and Belgium divide power internally, often giving the Centre greater authority.",
     "Name two countries that exemplify 'coming together' federations.", "The USA and Switzerland (or Australia).",
     "In which type of federation do constituent states usually enjoy equal power and remain strong vis-a-vis the centre?", "Coming together federations.",
     "Explain two ways in which India's 'holding together' federation differs from the US model.", "In India, the Central Government tends to be more powerful than the States, and different constituent units hold unequal powers (e.g., Article 371 special provisions and Union Territories)."),

    ("Case Analysis: The Three Legislative Lists and Residuary Powers", "Federalism",
     "To prevent jurisdictional chaos, the Indian Constitution clearly divides law-making authority across three lists. The Union List covers national defence, banking, and currency; the State List covers police, trade, and agriculture; and the Concurrent List covers education and forests—while newer subjects like computer software fall under Union residuary powers.",
     "Which level of government alone can legislate on subjects in the Union List?", "The Union Government (Parliament).",
     "Give two examples of subjects included in the State List.", "Police, trade, commerce, agriculture, and irrigation.",
     "What happens if a State law and a Union law conflict on a Concurrent List subject?", "Both can make laws on Concurrent List subjects, but if their laws conflict, the law made by the Union Government prevails."),

    ("Case Analysis: Linguistic States and India's Language Policy", "Federalism",
     "In the 1950s, many leaders feared creating states along linguistic lines would fracture India. Yet linguistic reorganisation actually strengthened national unity and simplified administration. Similarly, rather than declaring a single national language, India recognized 22 Scheduled Languages and allowed English to continue alongside Hindi after 1965 protests.",
     "What was the first and major test for democratic politics in India after 1947?", "The creation of linguistic States.",
     "How many languages are recognized as Scheduled Languages in the Eighth Schedule of the Indian Constitution?", "22 Scheduled Languages (Hindi plus 21 others).",
     "Explain how India's flexible language policy avoided the linguistic conflict seen in Sri Lanka.", "Instead of imposing Hindi as a sole national language, India protected 21 other Scheduled Languages and continued English alongside Hindi for official purposes."),

    ("Case Analysis: Gram Sabha and Three-Tier Panchayati Raj", "Federalism",
     "Under the 73rd Constitutional Amendment (1992), rural self-government operates across three tiers. At the village base, every adult voter belongs to the Gram Sabha, which supervises the elected Gram Panchayat led by a Sarpanch. Several Gram Panchayats form a block-level Panchayat Samiti, and all blocks in a district constitute the Zilla Parishad.",
     "Who are the members of a village Gram Sabha?", "All the adult voters residing in the village area.",
     "Who is the elected president of a Gram Panchayat?", "The Sarpanch.",
     "State two supervisory functions performed by the Gram Sabha.", "It meets at least twice or thrice a year to approve the annual budget of the Gram Panchayat and review its performance."),

    ("Case Analysis: Porto Alegre's Participative Decentralisation", "Federalism",
     "In Porto Alegre, Brazil, the municipal council pioneered a remarkable experiment combining decentralisation with direct citizen democracy. Dividing the city into sectors, citizens meet in open assemblies alongside local councillors to debate priorities and decide directly how the city's annual municipal budget should be allocated across neighbourhoods.",
     "In which country is the city of Porto Alegre located?", "Brazil.",
     "What key democratic innovation did Porto Alegre combine with decentralisation?", "Participative democracy (allowing citizens to directly participate in municipal budget planning).",
     "Explain how citizen participation in local budgeting improves local governance.", "Local residents know their neighbourhood's real needs best and directly ensure municipal funds are spent transparently and efficiently."),

    ("Case Analysis: Sexual Division of Labour and Unpaid Care Work", "Gender, Religion and Caste",
     "Time-use surveys reveal that an average Indian woman works roughly one hour more per day than an average man, yet most of her household cooking, cleaning, and caregiving goes unpaid and unrecognized. Meanwhile, outside the home, women often receive lower wages than men for identical work despite the Equal Remuneration Act of 1976.",
     "What does 'sexual division of labour' refer to?", "A social system assigning unpaid household and caregiving work to women while men work outside for paid income.",
     "Which 1976 Indian Act mandates equal pay for equal work?", "The Equal Remuneration Act, 1976.",
     "Explain why women's domestic labour is often excluded from economic valuation.", "Because household work inside the family is unpaid, society rarely recognizes or counts its economic contribution."),

    ("Case Analysis: Child Sex Ratio and Patriarchal Attitudes", "Gender, Religion and Caste",
     "In several parts of India, deep-rooted preference for sons has led families to resort to sex-selective abortions, causing the child sex ratio (girls per thousand boys aged 0–6) to fall sharply below 920 in multiple states. Alongside lower female literacy, women also face harassment and insecurity in both public and domestic spaces.",
     "What does 'child sex ratio' measure?", "The number of girl children per thousand boys.",
     "What social preference has caused the child sex ratio to drop steeply in parts of India?", "Preference for sons and sex-selective abortion of girl children.",
     "State two areas besides child sex ratio where women face disadvantage in India.", "Lower female literacy rates compared to men and low representation in Parliament and State Legislatures."),

    ("Case Analysis: Nari Shakti Vandan Adhiniyam and Local Quotas", "Gender, Religion and Caste",
     "For decades after Independence, women held fewer than 15% of Lok Sabha seats and under 5% of State Assembly seats. Following the 1992 constitutional reservation of one-third of seats in Panchayats and Municipalities—which brought over 10 lakh women into local office—India enacted the Nari Shakti Vandan Adhiniyam in 2023.",
     "What proportion of seats was reserved for women in rural and urban local bodies in 1992?", "One-third (33%) of all positions.",
     "Approximately how many elected women representatives serve in Indian local bodies?", "More than 10 lakh (1 million) women.",
     "What landmark change did the Nari Shakti Vandan Adhiniyam (2023) introduce?", "It provided 33% reservation of seats for women in the Lok Sabha, State Legislative Assemblies, and Delhi Assembly."),

    ("Case Analysis: Gandhiji's View on Religion, Ethics, and Politics", "Gender, Religion and Caste",
     "Mahatma Gandhi famously remarked that religion can never be separated from politics—yet by religion he meant universal moral values common to all faiths, not sectarian dogma. Human rights advocates and women's movements likewise engage religion politically by demanding minority protection against riots and fairer reform of religious family laws.",
     "What did Mahatma Gandhi mean by 'religion' in his statement on politics?", "Moral values and ethics that inform all religions, rather than any single sect.",
     "Why do women's movements demand changes in religious 'family laws'?", "Because family laws of all religions in India often discriminate against women in marriage, divorce, and inheritance.",
     "Distinguish between ethical engagement of religion in politics and communalism.", "Ethical engagement promotes universal moral values and equal rights for all, whereas communalism pits one religious community against others for political dominance."),

    ("Case Analysis: Constitutional Secularism in India", "Gender, Religion and Caste",
     "Rejecting theocratic models, the framers of India's Constitution built a secular state with no official religion. Citizens enjoy the fundamental right to profess, practice, and propagate any religion—or none—while the state is prohibited from religious discrimination yet empowered to intervene against oppressive practices like untouchability.",
     "Does the Indian Constitution grant official status to any religion?", "No, India has no official state religion.",
     "Give one example of how the Indian state can intervene in religious matters to ensure equality.", "The Constitution bans untouchability to ensure equality within religious communities.",
     "State two constitutional safeguards protecting religious freedom in India.", "1. Freedom for all individuals and communities to profess, practice, and propagate any religion. 2. Prohibition of discrimination on grounds of religion."),

    ("Case Analysis: Urbanisation, Occupational Mobility, and Caste", "Gender, Religion and Caste",
     "Over the past century, economic development, urbanisation, expanding literacy, and occupational mobility have eroded traditional caste hierarchies in India. In cities, people travel, dine, and work side by side regardless of birth—yet endogamous marriage within one's caste and unequal historical access to education remain visible.",
     "What is meant by 'occupational mobility'?", "Shift from one occupation to another, usually when a new generation takes up jobs other than ancestral caste occupations.",
     "Name two social reformers who fought against caste inequalities in India.", "Jyotiba Phule, Mahatma Gandhi, Dr. B. R. Ambedkar, or Periyar Ramaswami Naicker.",
     "State one aspect where caste has declined and one aspect where caste still persists in modern India.", "Declined in urban public spaces and hereditary job restrictions; persists widely in marriage within one's caste and historical educational/economic disparities."),

    ("Case Analysis: Why Caste Alone Cannot Decide Indian Elections", "Gender, Religion and Caste",
     "Political commentators often reduce Indian elections to caste arithmetic, yet real electoral outcomes prove far more complex. Because no parliamentary constituency has a clear majority of one single caste, candidates must build cross-caste coalitions, and sitting MPs frequently lose when voters prioritize governance, inflation, or party leadership.",
     "Why can no candidate win a Lok Sabha election solely on the votes of one caste?", "Because no parliamentary constituency in India has a clear majority of one single caste.",
     "What does it mean when a caste is called a 'vote bank' of a party?", "It means a large proportion of voters from that caste tend to vote for that particular party.",
     "Explain two reasons—besides constituency diversity—why caste does not strictly determine election results.", "Voters of the same caste often vote for different parties based on economic class/gender, and voters assess government performance and leader popularity."),

    ("Case Analysis: Why Modern Democracies Need Political Parties", "Political Parties",
     "Imagine a democracy where every candidate contests elections independently without political parties. Each elected MP or MLA would answer only to their local constituency, no cohesive manifesto could promise nationwide reforms, and forming a stable national government accountable to the entire country would remain deeply uncertain.",
     "What are the three core components of any political party?", "The leaders, the active members, and the followers.",
     "Why would government stability remain uncertain in a party-less election?", "Every representative would act independently with no collective commitment to a national programme or cabinet.",
     "State two essential functions performed by political parties during elections and law-making.", "Parties contest elections by selecting candidates and presenting policy manifestos, and they guide legislative voting to pass laws."),

    ("Case Analysis: Rise of Regional Parties and Federal Coalitions", "Political Parties",
     "Since the 1990s, India's party landscape has been transformed by the rapid growth of State (regional) parties such as DMK, BJD, Samajwadi Party, and AITC. Because national parties frequently fell short of single-party majorities in Lok Sabha, coalition fronts like NDA and UPA brought regional voices directly into central governance.",
     "Give two examples of prominent State (regional) political parties in India.", "DMK (Tamil Nadu) and Biju Janata Dal / BJD (Odisha) (or Samajwadi Party, AIADMK).",
     "What minimum percentage of votes and seats in a State Assembly is needed for recognition as a State Party?", "At least 6% of total votes and at least 2 seats in the State Legislative Assembly.",
     "Explain how the rise of State parties since 1996 has strengthened Indian federalism.", "Nearly every state party got opportunities to join national coalition governments, forcing national parties to respect regional needs and state autonomy."),

    ("Case Analysis: Internal Democracy and Dynastic Succession", "Political Parties",
     "Across India and the world, voters frequently criticize political parties for concentration of power at the top. Many parties fail to maintain transparent membership rolls, rarely hold internal organizational elections, and pass top leadership posts within a single family—sidelining dedicated grassroots workers who lack family connections.",
     "What is 'dynastic succession' in political parties?", "A practice where top leadership positions in a party are continuously controlled by members of one family.",
     "Why do ordinary party members have little say in party decisions when internal democracy is weak?", "Parties rarely keep membership registers, hold organizational meetings, or conduct regular internal elections.",
     "Explain two harmful effects of dynastic succession and lack of internal democracy on democracy itself.", "It is unfair to capable ordinary workers and lets leaders without adequate experience or popular support occupy top positions."),

    ("Case Analysis: Legal Reforms — Anti-Defection and Affidavits", "Political Parties",
     "To curb political opportunism and money-muscle power, India introduced strict legal safeguards. The 52nd Constitutional Amendment disqualifies legislators who defect after winning elections, the Supreme Court mandated sworn asset and criminal affidavits from every candidate, and the Election Commission ordered parties to file tax returns and hold internal polls.",
     "What does 'defection' mean in legislative politics?", "Changing party allegiance from the party on which a person got elected to a different party.",
     "What details must every election candidate disclose in a Supreme Court-mandated affidavit?", "Details of their property/assets and any criminal cases pending against them.",
     "Explain one unintended drawback of the Anti-Defection Law.", "While it reduced defections, it made principled dissent more difficult as MPs and MLAs must strictly accept party leaders' whips."),

    ("Case Analysis: Reforming Parties Through Quotas and State Funding", "Political Parties",
     "Beyond court orders, reform commissions suggest deeper structural changes to clean up political parties: passing a law requiring parties to follow their own constitutions and maintain member registers, reserving one-third of party tickets for women candidates, and introducing state funding of elections to reduce dependence on corporate cash.",
     "What proportion of party election tickets is proposed to be reserved for women?", "About one-third of tickets.",
     "How could 'state funding of elections' curb money power?", "Government support (grants, paper, fuel, or broadcast time based on prior votes) would reduce reliance on private and black money.",
     "Explain two ways ordinary citizens can pressure political parties to reform from outside and inside.", "1. Organizing petitions, publicity, and media/movement pressure. 2. Reform-minded citizens joining political parties directly to change them from within."),

    ("Case Analysis: Democratic Legitimacy vs Procedural Delays", "Outcomes of Democracy",
     "Critics often point out that democracies take longer to enact policies than authoritarian regimes because legislatures must debate bills and consult diverse groups. Yet empirical surveys show overwhelming global support for democracy because due deliberation yields more acceptable decisions and ensures the government remains the people's own legitimate choice.",
     "Why do non-democratic governments often appear faster in taking decisions?", "They do not bother with deliberation in assemblies or worry about majorities and public opinion.",
     "What makes a democratic government a 'legitimate government'?", "It is the people's own government, chosen through regular free and fair elections.",
     "Explain why the extra time spent in democratic deliberation is considered worthwhile.", "Decisions taken after following due procedures and debate are more likely to be both acceptable to the people and effective in practice."),

    ("Case Analysis: Economic Growth and Inequality in Democracies", "Outcomes of Democracy",
     "A 50-year comparison (1950–2000) shows dictatorships recorded slightly higher average economic growth rates overall, though the gap among poor countries is negligible. More concerningly, democracies like South Africa and Brazil exhibit stark income inequality where the richest 20% hold over 60% of national income while the poorest 20% survive on under 3%.",
     "In the 1950–2000 comparison, how did poor democracies compare with poor dictatorships in economic growth?", "The difference in rates of economic development between poor dictatorships and poor democracies was negligible.",
     "Which two democratic countries are cited for extreme wealth concentration among the top 20%?", "South Africa and Brazil.",
     "Explain why democracy cannot be rejected merely because it does not guarantee top economic growth.", "Economic growth depends on population, global conditions, and policies—while democracy guarantees invaluable freedom, dignity, and accountability."),

    ("Case Analysis: Accommodating Social Diversity Without Exclusion", "Outcomes of Democracy",
     "No society can permanently erase conflicts among ethnic, linguistic, or religious groups, but democracy provides peaceful institutions to negotiate them. However, Sri Lanka's civil war reminds us that democracy survives only when majorities work with minorities and never allow 'rule by majority' to harden into permanent rule by one majority community.",
     "Why is a non-democratic regime less suited to handle internal social differences?", "Non-democratic regimes often turn a blind eye to or forcefully suppress internal social differences.",
     "What happens when a citizen is barred from being in the majority on the basis of birth?", "Democratic rule ceases to be accommodative for that person or group.",
     "State the two essential conditions a democracy must fulfill to accommodate social diversity.", "1. The majority must always work with the minority so government represents the general view. 2. Rule by majority must not become rule by majority community (religion/race/language)."),

    ("Case Analysis: Dignity, Freedom, and Critical Citizens", "Outcomes of Democracy",
     "Democracy stands unmatched in advancing individual dignity and freedom. Centuries of male dominance and caste oppression did not vanish overnight, yet constitutional recognition of equality gave women and disadvantaged castes the legal and moral weapon to fight discrimination—while citizens' ongoing complaints prove they have evolved into aware, demanding evaluators.",
     "How does legal recognition of equality help women and disadvantaged castes in a democracy?", "It makes it easier for them to wage struggles against subordination and discrimination that are now legally and morally unacceptable.",
     "What does a public expression of dissatisfaction with democracy indicate?", "It shows the success of democracy—transforming people from passive subjects into aware, critical citizens.",
     "Explain why democracy's examination 'never gets over'.", "As citizens experience some benefits of democracy, they raise higher expectations and continuously demand better accountability and governance."),

    ("Case Analysis: National vs State Party Recognition Criteria", "Political Parties",
     "The Election Commission of India registers every political party and grants special status and reserved symbols to recognized parties based on electoral performance. A party winning 6% of Assembly votes and 2 seats in one state becomes a State Party, whereas winning 6% of votes across four states plus 4 Lok Sabha seats earns National Party status.",
     "Which constitutional authority grants recognition and reserved symbols to political parties in India?", "The Election Commission of India.",
     "How many Lok Sabha seats must a party win alongside 6% votes across four states to become a National Party?", "At least 4 seats in the Lok Sabha.",
     "Name any four recognized National Parties in India.", "Indian National Congress (INC), Bharatiya Janata Party (BJP), Bahujan Samaj Party (BSP), CPI(M), Aam Aadmi Party (AAP), or NPP."),

    # --- ECONOMICS (27) ---
    ("Case Analysis: Conflicting Developmental Goals and Income Limits", "Development",
     "Development means different, sometimes conflicting things to different people: an urban industrialist seeks more large dams for cheap electricity, whereas tribal families facing reservoir submergence oppose them and prefer small check dams. Even for a single person, non-material goals like job security, respect, and equal treatment often outweigh higher pay alone.",
     "Why can something considered 'development' by an industrialist be 'destructive' for a tribal community?", "Construction of large dams submerges tribal lands and forests, displacing communities from their livelihoods.",
     "Give two non-material factors people value alongside income when choosing a job.", "Job security, working atmosphere, dignity/respect, equal treatment, or time for family.",
     "Explain why a girl from an affluent urban family may have a distinct developmental goal.", "She seeks equal freedom as her brother and the opportunity to decide her own career and higher studies."),

    ("Case Analysis: Per Capita Income vs Equitable Distribution", "Development",
     "Suppose Country X and Country Y both have five citizens and an identical Per Capita Income of Rs. 10,000. In Country X, citizens earn Rs. 9,500 to Rs. 10,500 each; in Country Y, four citizens earn just Rs. 500 while one earns Rs. 48,000. Comparing average income alone completely masks Country Y's extreme poverty and inequality.",
     "How is 'Per Capita Income' calculated for a country?", "Total income of the country divided by its total population.",
     "Which country (X or Y) would most ordinary citizens prefer to live in, and why?", "Country X, because it has a much more equitable distribution of income with neither extreme wealth nor extreme poverty.",
     "Why does the World Bank still use Per Capita Income to classify countries despite this limitation?", "Total national income differs by population size, so average income gives a standardized starting measure of material purchasing power."),

    ("Case Analysis: Body Mass Index (BMI) and Adult Nourishment", "Development",
     "Nutritional scientists calculate Body Mass Index (BMI) by dividing an adult's weight in kilograms by the square of their height in metres. A BMI below 18.5 signals undernourishment, whereas a BMI above 25 indicates overweight status. Alongside income and literacy, BMI tracks whether households actually obtain adequate daily nutrition.",
     "Write the formula used to compute Body Mass Index (BMI).", "BMI = Weight (kg) / [Height (m)]^2.",
     "What does a BMI reading below 18.5 indicate in an adult?", "Undernourishment.",
     "Explain why growing children are NOT evaluated using standard adult BMI cut-offs.", "Children's height and weight ratios change rapidly during growth spurts, requiring age- and gender-specific growth charts instead."),

    ("Case Analysis: Groundwater Depletion in Prosperous Farm Belts", "Development",
     "Recent hydrogeological surveys show that nearly one-third of India's groundwater blocks are overusing reserves faster than monsoon rains can replenish them. Groundwater levels have dropped by over 4 metres in the past two decades across agriculturally prosperous Punjab and Western Uttar Pradesh as well as hard-rock Deccan plateaus and fast-growing cities.",
     "Why is groundwater classified as a 'renewable' resource?", "Because it is replenished naturally by rainfall.",
     "Name two regions in India experiencing acute groundwater overuse.", "Agriculturally prosperous Punjab and Western Uttar Pradesh (plus central/south hard-rock plateaus and urban areas).",
     "Explain how a renewable resource like groundwater can become unsustainable.", "If extraction through tube wells exceeds annual natural replenishment by rain, aquifers steadily deplete."),

    ("Case Analysis: Crude Oil Reserves and Global Sustainability", "Development",
     "Unlike groundwater, crude oil is a finite non-renewable fossil fuel formed over millions of years. At current global extraction rates, proven world crude oil reserves are estimated to last roughly 50 years—with the Middle East holding the largest share (~70 years) and the USA facing exhaustion much sooner (~10.5 years), posing steep import risks for India.",
     "Approximately how many years are total global crude oil reserves projected to last at current extraction rates?", "Around 50 years.",
     "Why does crude oil exhaustion pose a particularly sharp challenge for India?", "India does not have sufficient domestic oil reserves and depends heavily on imported crude oil, straining foreign exchange when prices rise.",
     "Suggest two sustainable energy strategies India can adopt to reduce crude oil dependence.", "Expanding solar/wind power generation and promoting electric/CNG public transport."),

    ("Case Analysis: GDP Calculation and Avoiding Double Counting", "Sectors of the Indian Economy",
     "Suppose a farmer sells wheat to a flour mill at Rs. 20 per kg; the mill grinds it and sells flour to a biscuit factory at Rs. 25 per kg; the factory adds sugar and oil to sell four biscuit packets to consumers for Rs. 80. Economists count only the Rs. 80 final good in GDP because intermediate wheat and flour values are already embedded inside it.",
     "What is 'Gross Domestic Product (GDP)'?", "The sum of the value of all final goods and services produced within a country during a particular year.",
     "Why are wheat and flour called 'intermediate goods' in this production chain?", "Because they are used up as inputs in producing the final consumer good (biscuits).",
     "What error occurs if an economist adds Rs. 20 + Rs. 25 + Rs. 80 together?", "It causes double counting by counting the same wheat and flour value multiple times."),

    ("Case Analysis: Rising Tertiary Sector and Employment Lag in India", "Sectors of the Indian Economy",
     "Between 1973–74 and 2013–14, production across all three Indian sectors expanded, with the Tertiary (service) sector surging to become the largest contributor to GDP/GVA. Yet unlike developed countries, employment in India did not shift proportionally out of agriculture—over 44% of workers remain in the Primary sector despite its shrinking GDP share.",
     "Which sector has emerged as the largest contributor to India's GDP/GVA?", "The Tertiary (Service) sector.",
     "Which sector continues to be the largest employer in India?", "The Primary (Agriculture) sector.",
     "Explain the primary economic reason why employment failed to shift out of Indian agriculture.", "The secondary (manufacturing) and tertiary sectors did not create enough jobs to absorb surplus rural workers."),

    ("Case Analysis: Disguised Unemployment on Small Family Farms", "Sectors of the Indian Economy",
     "Laxmi owns a two-hectare unirrigated plot growing jowar and arhar. All five members of her family work on the plot year-round because they have nowhere else to go. Even if a local landlord hires two of her family members away for wage work, the farm's harvest remains completely unchanged—demonstrating hidden underemployment.",
     "Why is Laxmi's family's situation termed 'disguised unemployment'?", "Because all five appear employed on the farm, yet removing two workers does not reduce total farm output.",
     "Which type of crop cultivation leaves unirrigated farms idle for part of the year?", "Rain-fed single cropping dependent only on monsoon rainfall.",
     "Suggest two ways government investment could raise Laxmi's family income.", "Providing cheap bank credit to dig a well/irrigation for a second crop, and promoting rural non-farm jobs like dal mills or cold storages."),

    ("Case Analysis: Education and Tourism as Employment Engines", "Sectors of the Indian Economy",
     "India has roughly 200 million children in the school-going age group, yet nearly a third remain out of school or lack adequate classrooms and teachers. A NITI Aayog (erstwhile Planning Commission) study estimates nearly 20 lakh jobs can be created in education alone—while developing regional tourism could add over 35 lakh jobs annually.",
     "According to the NITI Aayog study, roughly how many jobs could be created in the education sector alone?", "Nearly 20 lakh (2 million) jobs.",
     "How many additional jobs per year could improved regional tourism generate in India?", "More than 35 lakh jobs.",
     "Explain how investing in rural schools and health centres tackles both unemployment and human development.", "It directly employs lakhs of teachers, doctors, and nurses while improving literacy, child health, and future workforce productivity."),

    ("Case Analysis: Organised vs Unorganised Sector Workers (Kanta vs Kamal)", "Sectors of the Indian Economy",
     "Kanta works in an office from 9:30 a.m. to 5:30 p.m., receives a regular monthly salary, provident fund, medical allowance, and paid Sunday/national holidays under a formal appointment letter. Her neighbour Kamal works as a daily-wage helper in a nearby grocery shop from 7:30 a.m. to 8:00 p.m. with no allowances, paid leave, or job security.",
     "Which sector does Kanta's office belong to?", "The Organised Sector.",
     "State two statutory benefits Kanta receives that Kamal lacks.", "Paid leave/holidays, provident fund, medical allowance, and formal job security.",
     "Explain why workers like Kamal need government protection in urban areas.", "Unorganised workers face long hours, low irregular wages, and arbitrary dismissal, requiring minimum wage enforcement and social security."),

    ("Case Analysis: Why Public Sector Remains Essential in India", "Sectors of the Indian Economy",
     "Private companies operate guided primarily by profit and rarely invest in projects requiring massive capital with decades-long payback, such as railways, ports, or rural roads. Similarly, India's public sector procures wheat and rice at fair prices for PDS ration shops, subsidizes electricity for small units, and funds elementary schools and clinics.",
     "What is the primary motive guiding private sector enterprises?", "Earning profit.",
     "Give two examples of Public Sector enterprises in India.", "Indian Railways and the Post Office.",
     "Explain how the Indian government's food procurement supports both farmers and poor consumers.", "It buys grain from farmers at fair Minimum Support Prices (MSP) and sells it at lower subsidized prices through ration shops."),

    ("Case Analysis: Barter Limitations and Modern Legal Tender", "Money and Credit",
     "In a barter economy without money, a shoe manufacturer seeking wheat must locate a wheat farmer who simultaneously wants shoes—a rare 'double coincidence of wants'. Modern paper notes and coins issued by the Reserve Bank of India eliminate this friction because Indian law mandates nobody can legally refuse rupee payment.",
     "What is 'double coincidence of wants'?", "A barter requirement where both parties simultaneously desire to buy exactly what the other is offering to sell.",
     "Which institution issues currency notes in India on behalf of the Central Government?", "The Reserve Bank of India (RBI).",
     "Why is modern rupee currency accepted universally even though paper notes have no intrinsic value?", "Because it is authorized by the Government of India and legally recognized as the sole medium of payment."),

    ("Case Analysis: Demand Deposits, Cheques, and Bank Mediation", "Money and Credit",
     "People with surplus cash deposit it into bank accounts where it stays safe, earns interest, and can be withdrawn anytime as 'demand deposits' or transferred via cheques. Behind the scenes, banks hold roughly 15% of deposits as cash for daily withdrawals and lend the remaining ~85% to borrowers at higher interest rates.",
     "Why are deposits in bank accounts called 'demand deposits'?", "Because depositors have the right to withdraw the money on demand whenever they need it.",
     "Approximately what percentage of total deposits do Indian banks hold as cash reserves?", "About 15 per cent.",
     "Explain how commercial banks earn their main income from mediating between depositors and borrowers.", "Banks charge a higher interest rate on loans to borrowers than what they pay on deposits; the difference is their income."),

    ("Case Analysis: Arun vs Rama — Formal vs Informal Credit in Sonpur", "Money and Credit",
     "In Sonpur village, medium farmer Arun owns seven acres and secures a commercial bank crop loan at 8.5% annual interest, repayable after harvest while storing his potatoes in cold storage for a better price. Landless agricultural labourer Rama, lacking collateral, borrows from her employer-landowner at 5% per month and repays by working for him.",
     "What annual interest rate did Arun pay on his formal bank loan?", "8.5 per cent per annum.",
     "Why could Rama not obtain a bank loan like Arun?", "She was landless and lacked collateral and formal documentation.",
     "Calculate Rama's effective annual interest rate (5% per month) and state one risk she faces.", "5% per month equals 60% per annum; she faces a severe debt trap and tied/exploitative labour under her employer."),

    ("Case Analysis: Krishak Cooperative and Rural Credit", "Money and Credit",
     "Besides commercial banks, Cooperative Societies provide vital cheap formal credit in rural India. Near Sonpur, the Krishak Cooperative unites 2,300 farmer-members, pools their deposits as collateral to secure a large bank loan, and extends affordable loans to members for buying farm implements, seeds, cultivation, fishery, and housing.",
     "How many farmer-members belong to the Krishak Cooperative near Sonpur?", "2,300 farmers.",
     "How does a cooperative obtain a large loan from a commercial bank?", "It uses the pooled deposits of its members as collateral.",
     "Name two productive purposes for which cooperative members use these loans.", "Buying agricultural implements, cultivation/agricultural trade, fishery loans, or house construction."),

    ("Case Analysis: RBI Supervision of Formal Sector Lending", "Money and Credit",
     "Unlike informal moneylenders who operate without oversight, commercial banks and cooperatives function under strict supervision by the Reserve Bank of India (RBI). The RBI monitors minimum cash balances and requires banks to submit periodic reports proving they lend not just to big businesses, but also to small farmers and small industries.",
     "Name the regulatory authority that supervises formal sector credit in India.", "The Reserve Bank of India (RBI).",
     "Do informal moneylenders face any government supervision over their interest rates?", "No, there is no organisation supervising informal lenders' credit activities.",
     "Explain two ways RBI supervision protects both depositors and small borrowers.", "1. Verifying minimum cash reserves keeps depositors' savings safe. 2. Monitoring lending reports ensures credit reaches small farmers and small-scale industries."),

    ("Case Analysis: Women's Self-Help Groups (SHGs) in Rural India", "Money and Credit",
     "To help poor rural women overcome the absence of collateral, Self-Help Groups (SHGs) organize 15–20 neighbourhood women who meet regularly and pool small savings. Members borrow internally at low rates, and after 1–2 years of disciplined saving, the group qualifies for a collateral-free bank loan to fund sewing, cattle, or releasing mortgaged land.",
     "How many members typically form a rural Self-Help Group (SHG)?", "15–20 members from one neighbourhood.",
     "Why are formal banks willing to lend to an SHG without individual physical collateral?", "Because the group's regular savings track record and collective peer accountability ensure timely repayment.",
     "State one non-financial social benefit of regular SHG meetings for rural women.", "Meetings provide a collective platform to discuss and act on health, nutrition, and domestic violence."),

    ("Case Analysis: MNC Production Networks Across Four Continents", "Globalisation and the Indian Economy",
     "A major American industrial MNC designs complex products in its US research labs, manufactures components cheaply in China, ships them to Mexico and Eastern Europe for assembly close to Western markets, and routes 24/7 customer support calls to English-speaking engineers in India—slashing costs by 50–60% across integrated global chains.",
     "Why do MNCs locate component manufacturing in countries like China?", "China offers a cheap manufacturing location with large-scale industrial supply.",
     "Why are Mexico and Eastern Europe chosen as assembly hubs?", "They are geographically close to the major US and European consumer markets.",
     "Explain two advantages that make India an attractive hub for MNC customer care and IT services.", "India has highly skilled engineers who understand technical aspects and educated English-speaking youth."),

    ("Case Analysis: Ford Motors and Cargill Foods — Two MNC Entry Routes", "Globalisation and the Indian Economy",
     "Multinational Corporations enter developing markets through distinct strategies. In 1995, US automaker Ford Motors invested Rs. 1,700 crore in a Chennai plant via a joint partnership with Mahindra and Mahindra, exporting cars and engines globally. Similarly, American giant Cargill Foods acquired Indian edible-oil firm Parakh Foods to capture its four refineries and distribution network.",
     "With which Indian company did Ford Motors initially collaborate near Chennai in 1995?", "Mahindra and Mahindra.",
     "Which Indian edible-oil company was bought over by Cargill Foods?", "Parakh Foods.",
     "State two advantages an MNC gains by buying an established local firm like Parakh Foods.", "It immediately acquires an established nationwide marketing network and existing factories/refineries."),

    ("Case Analysis: Subcontracting by Global Apparel and Footwear Brands", "Globalisation and the Indian Economy",
     "Large US and European apparel and footwear MNCs often do not own factories in developing countries. Instead, they place massive production orders with hundreds of small workshops in India, Bangladesh, and Vietnam, inspect quality strictly, and sell the finished garments and sports shoes worldwide under their own premium brand names.",
     "How do large apparel MNCs control production without owning factories in developing nations?", "By placing production orders with small domestic producers and selling the goods under their own brand names.",
     "Name two product categories commonly produced via global subcontracting orders.", "Garments, footwear, and sports items.",
     "Explain the power imbalance between global brand MNCs and small subcontracted workshops.", "MNCs hold tremendous power to dictate price, quality, delivery deadlines, and labour conditions for distant producers."),

    ("Case Analysis: Containerisation and ICT Driving Globalisation", "Globalisation and the Indian Economy",
     "Two technological revolutions dramatically shrank global trade barriers over the past fifty years. Standardized steel shipping containers allowed cargo to transfer seamlessly across ships, trains, and trucks without repacking, while satellite internet and fibre optics enabled a London publisher to have a news magazine designed in Delhi and printed instantly.",
     "How has 'containerisation' reduced costs in international trade?", "Goods packed in standardized containers load intact onto ships, trains, planes, and trucks, slashing port handling costs and transit time.",
     "Which technology allows a magazine designed in Delhi to be printed in London instantly?", "Information and Communication Technology (ICT) / Internet.",
     "Explain how falling transport and communication costs accelerated MNC expansion.", "MNCs can coordinate dispersed factories, outsource design/customer services, and ship parts across continents profitably."),

    ("Case Analysis: India's 1991 Liberalisation vs 1950s Trade Barriers", "Globalisation and the Indian Economy",
     "During the 1950s and 1960s, India imposed strict import tariffs and quotas to shield infant domestic industries, allowing only essential machinery, fertilisers, and petroleum. Around 1991, policymakers reversed course by removing barriers on foreign trade and investment so Indian producers would compete globally and improve efficiency and quality.",
     "Why did India restrict foreign imports during the 1950s and 1960s?", "To protect emerging Indian domestic producers from foreign competition.",
     "What is 'liberalisation' of foreign trade and investment?", "Removing government-set barriers or restrictions on imports, exports, and foreign investment.",
     "Explain the government's rationale behind opening Indian markets to global competition in 1991.", "It believed Indian producers were ready to compete globally, which would improve their performance and product quality."),

    ("Case Analysis: WTO Rules and the Farm Subsidy Debate", "Globalisation and the Indian Economy",
     "Established at the initiative of developed countries to liberalise international trade, the World Trade Organization (WTO) counts ~164 member nations. Yet developing countries point out a stark double standard: while WTO rules forced poor nations to remove import barriers, the US and Europe continued paying huge subsidies to their own farmers.",
     "What is the stated objective of the World Trade Organization (WTO)?", "To liberalise international trade by establishing global rules and ensuring countries remove trade barriers.",
     "Approximately how many countries are members of the WTO (per NCERT)?", "About 164 countries.",
     "Explain why Indian and developing-country farmers view rich nations' WTO compliance as unfair.", "Rich nations pay massive agricultural subsidies to their farmers, allowing them to sell farm products abnormally cheaply in developing markets."),

    ("Case Analysis: Ravi's Capacitor Unit and Small-Producer Vulnerability", "Globalisation and the Indian Economy",
     "In 1992, Ravi started a small capacitor manufacturing unit in Hosur, Tamil Nadu, employing 20 workers to supply Indian television companies. After India removed import restrictions on capacitors in 2001 under WTO agreements, TV manufacturers shifted to cheaper imported capacitors—cutting Ravi's production by half and shrinking his workforce to just seven.",
     "In which year were import restrictions on capacitors removed in India?", "2001.",
     "How did removal of import restrictions affect Indian television manufacturers' sourcing?", "They began importing cheaper capacitors instead of buying from small domestic makers like Ravi.",
     "Name two other small-scale Indian industries hit hard by import competition.", "Batteries, plastics, toys, tyres, dairy products, or vegetable oil."),

    ("Case Analysis: Sushila's Garment Work and Flexible Labour Laws", "Globalisation and the Indian Economy",
     "To attract foreign investment, central and state governments set up Special Economic Zones (SEZs) with five-year tax holidays and allowed companies flexibility in labour laws. For garment worker Sushila in Delhi, this meant losing her permanent factory job with provident fund and paid leave, forcing her into insecure peak-season temporary contracts.",
     "What tax incentive do companies receive in Special Economic Zones (SEZs)?", "Exemption from paying taxes for an initial period of five years.",
     "Why do garment exporters prefer 'flexible' temporary hiring over permanent staff?", "To cut labour costs during off-seasons and meet tight, low-price deadlines from foreign MNC buyers.",
     "State two workplace losses Sushila suffered after shifting from permanent to flexible temporary work.", "Loss of job security/paid leave/provident fund, alongside longer working hours and lower wages."),

    ("Case Analysis: Top Indian MNCs vs Small Producers — Uneven Globalisation", "Globalisation and the Indian Economy",
     "Three decades of globalisation produced sharp contrasts in India. Top corporations like Tata Motors, Infosys, Ranbaxy, Asian Paints, and Sundaram Fasteners invested in new technology, collaborated globally, and emerged as Indian MNCs themselves—yet ~20 million workers in small domestic industries remained vulnerable to import competition and insecure contracts.",
     "Name two Indian companies that emerged as global MNCs after 1991.", "Tata Motors and Infosys (or Ranbaxy, Asian Paints, Sundaram Fasteners).",
     "Roughly how many workers are employed in small-scale industries across India?", "Around 20 million workers.",
     "Explain two steps the government can take to make globalisation fairer for small producers and workers.", "1. Provide affordable credit, infrastructure, and modern technology to small producers. 2. Strictly enforce labour laws to protect workers' wages and rights."),

    ("Case Analysis: Public Distribution System (PDS) and Kerala's Human Development", "Development",
     "Comparing Indian states shows why public institutions matter as much as income. Although Haryana's per capita income surpasses Kerala's, Kerala records an Infant Mortality Rate roughly one-fourth of Haryana's, literacy above 90%, and far higher secondary school attendance—driven by universal public schools, accessible primary clinics, and an effective Public Distribution System.",
     "Which state between Haryana and Kerala has a higher Per Capita Income?", "Haryana.",
     "Which state achieves a significantly lower Infant Mortality Rate (IMR)?", "Kerala.",
     "Explain two public-sector factors responsible for Kerala's superior human development indicators.", "Adequate provision of basic health and educational facilities, plus a well-functioning Public Distribution System (PDS) supporting nutrition."),
]

def build_case_part2():
    return [_case(*spec) for spec in CASE_SPECS_PART2]

if __name__ == "__main__":
    c2 = build_case_part2()
    print(f"Case Studies Part 2 count: {len(c2)}")
