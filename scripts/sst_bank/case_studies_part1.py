"""
Part 1: 52 Original Case-Based / Source-Based Units (History 26 + Geography 26)
100% original pedagogical prose, zero duplicate passages, structured subQuestions [1M, 1M, 2M].
"""

def _case(title, chapter, passage, q1, a1, q2, a2, q3, a3):
    full_text = (
        f"**{title}**\n\n{passage}\n\n"
        f"**Sub-questions:**\n"
        f"(i) {q1} [1M]\n"
        f"(ii) {q2} [1M]\n"
        f"(iii) {q3} [2M]"
    )
    return {
        "title": title,
        "chapter": chapter,
        "text": full_text,
        "ans": f"(i) {a1} (ii) {a2} (iii) {a3}",
        "sol": f"(i) {a1}\n(ii) {a2}\n(iii) {a3}",
        "rubric": "1 mark for (i), 1 mark for (ii), 2 marks for (iii).",
        "subQuestions": [
            {"label": "(i)", "questionText": q1, "marks": 1, "correctAnswer": a1, "solution": a1},
            {"label": "(ii)", "questionText": q2, "marks": 1, "correctAnswer": a2, "solution": a2},
            {"label": "(iii)", "questionText": q3, "marks": 2, "correctAnswer": a3, "solution": a3},
        ],
    }

CASE_SPECS_PART1 = [
    # --- HISTORY (26) ---
    ("Source Analysis: Frederic Sorrieu's 1848 Vision of Nation-States", "Rise of Nationalism in Europe",
     "In 1848, French printmaker Frederic Sorrieu created four lithographs envisioning a Europe of democratic and social republics. In the leading image, citizens of diverse European nations march past the Statue of Liberty carrying distinct national flags and wearing traditional regional attire, while broken emblems of royal absolutism lie scattered across the foreground.",
     "What do the scattered fragments in the foreground of Sorrieu's print symbolize?", "The shattered remains of absolutist monarchical institutions.",
     "Which two nations were already leading the procession as established nation-states in 1848?", "The United States of America and Switzerland.",
     "Explain how Sorrieu's artwork reflected the shift from dynastic empires to modern nation-states.", "It depicted peoples united by shared identity, citizenship, and constitutional liberty rather than subjecthood under absolute kings."),

    ("Source Analysis: French Revolutionary Symbols and Civic Unity", "Rise of Nationalism in Europe",
     "Following the 1789 revolution, French leaders replaced royal insignias with a tricolour flag and renamed the Estates-General as the National Assembly. Uniform metric weights, centralized laws, and Parisian French were promoted nationwide while internal customs barriers were dismantled to foster a single civic community.",
     "What replaced the royal standard as the emblem of revolutionary France?", "The French tricolour flag.",
     "Why were regional dialects discouraged in favour of Parisian French?", "To build a shared national language and unified civic communication.",
     "Explain two administrative reforms that turned French subjects into equal citizens.", "Abolishing internal customs duties and adopting uniform laws alongside a standard metric system of weights and measures."),

    ("Source Analysis: The Napoleonic Civil Code Across Europe", "Rise of Nationalism in Europe",
     "Napoleon's 1804 Civil Code eliminated birth-based feudal privileges, guaranteed property rights, and standardized legal codes across French-controlled regions of Italy, Germany, and the Dutch Republic. Yet initial enthusiasm among local townspeople soon faded as French armies levied steep taxes, censored newspapers, and enforced military conscription.",
     "Which 1804 legal reform abolished aristocratic birth privileges?", "The Napoleonic Code (Civil Code of 1804).",
     "Why did peasants initially welcome French administrative rule?", "It abolished feudalism and freed peasants from serfdom and manorial dues.",
     "Explain two reasons why local populations eventually turned hostile toward French rule.", "Heavy taxation, strict press censorship, and forced conscription into Napoleon's armies outweighed administrative benefits."),

    ("Source Analysis: Conservative Order at the Congress of Vienna (1815)", "Rise of Nationalism in Europe",
     "After defeating Napoleon in 1815, delegates from Britain, Russia, Prussia, and Austria met in Vienna under Austrian Chancellor Metternich. They restored the Bourbon monarchy in France, erected buffer kingdoms along French borders, and imposed strict censorship laws to suppress liberal and nationalist dissent.",
     "Who hosted the 1815 Congress of Vienna?", "Austrian Chancellor Duke Metternich.",
     "Which dynasty was restored to the French throne under the Vienna settlement?", "The Bourbon dynasty.",
     "Explain how the Congress of Vienna sought to prevent future French territorial expansion.", "It set up strong buffer states on France's borders, such as uniting Belgium with the Netherlands in the north and adding Genoa to Piedmont in the south."),

    ("Source Analysis: Romanticism, Folklore, and Polish Resistance", "Rise of Nationalism in Europe",
     "Nineteenth-century Romantic thinkers rejected cold rationalism and turned toward folk songs, local dialects, and shared history to awaken national spirit. In partitioned Poland, composer Karol Kurpinski transformed folk dances like the mazurka into patriotic symbols while Polish clergy defended their mother tongue in churches against Russian decrees.",
     "Which Polish composer turned folk dances like the polonaise and mazurka into nationalist symbols?", "Karol Kurpinski.",
     "Which German philosopher argued that true national culture resided among the common people (das Volk)?", "Johann Gottfried Herder.",
     "Explain how the Polish language became a weapon of national resistance under Russian rule.", "When Russia banned Polish from schools and imposed Russian, Polish priests and bishops continued using Polish in church gatherings and religious instruction despite imprisonment."),

    ("Source Analysis: The 1848 Frankfurt Parliament and Royal Refusal", "Rise of Nationalism in Europe",
     "In May 1848, 831 middle-class delegates gathered at the Church of St Paul in Frankfurt to draft a constitution for a united Germany under a constitutional monarch. However, the assembly lost working-class backing by ignoring artisans' demands, denied voting rights to women, and collapsed when Prussian King Friedrich Wilhelm IV rejected the crown.",
     "In which Frankfurt church did the 1848 German National Assembly convene?", "The Church of St Paul.",
     "Who rejected the constitutional crown offered by the Frankfurt Parliament?", "King Friedrich Wilhelm IV of Prussia.",
     "State two internal weaknesses that led to the dissolution of the 1848 Frankfurt Parliament.", "Middle-class delegates alienated workers by resisting their demands, and women were denied suffrage and relegated to observers."),

    ("Source Analysis: Cavour, Garibaldi, and Italian Unification", "Rise of Nationalism in Europe",
     "Mid-nineteenth-century Italy was split into seven states, with only Sardinia-Piedmont under an Italian royal house. Chief Minister Cavour used diplomacy with France to defeat Austria in 1859, while Giuseppe Garibaldi's volunteer 'Red Shirts' mobilized southern peasants in 1860 to expel Spanish rulers, culminating in Victor Emmanuel II's proclamation in 1861.",
     "Which Italian state led the movement for Italian unification?", "Sardinia-Piedmont.",
     "What name was given to Giuseppe Garibaldi's volunteer army in 1860?", "The Red Shirts.",
     "Contrast the methods used by Count Cavour and Giuseppe Garibaldi in unifying Italy.", "Cavour relied on pragmatic diplomacy and a military alliance with France in the north, whereas Garibaldi led armed popular volunteers to liberate Sicily and Naples in the south."),

    ("Source Analysis: Parliamentary Nation-Building in Britain", "Rise of Nationalism in Europe",
     "Unlike continental Europe's revolutions, Britain's nation-state evolved through parliamentary legislation. After seizing power from the monarchy in 1688, England joined Scotland via the 1707 Act of Union and forcibly incorporated Ireland in 1801, promoting the Union Jack, English language, and British anthem while suppressing Gaelic and Irish autonomy.",
     "In which year did the English Parliament seize power from the monarchy?", "1688.",
     "Which 1707 legislation united England and Scotland into Great Britain?", "The Act of Union (1707).",
     "Explain how Scottish Highlanders and Irish Catholics experienced subordination under British union.", "Highlanders were barred from speaking Gaelic or wearing national dress, and Ireland was forcibly incorporated in 1801 after Wolfe Tone's 1798 revolt failed."),

    ("Source Analysis: Balkan Nationalism and the Road to 1914", "Rise of Nationalism in Europe",
     "As Ottoman authority weakened across southeastern Europe after 1871, Slavic nationalities in the Balkans demanded independence based on historical claims. Fierce territorial jealousy among Balkan states coincided with naval and imperial rivalry among Russia, Germany, Britain, and Austria-Hungary, igniting a chain of wars culminating in 1914.",
     "Which empire previously controlled most of the Balkan region?", "The Ottoman Empire.",
     "What broad ethnic name was used for the inhabitants of the Balkans?", "Slavs.",
     "Explain why big-power rivalry in the Balkans directly contributed to the First World War.", "Russia, Germany, Britain, and Austria-Hungary competed to extend control over Balkan trade and territory, turning regional clashes into a global war in 1914."),

    ("Source Analysis: Gandhiji's Early Satyagraha Campaigns (1917–1918)", "Nationalism in India",
     "Returning from South Africa in 1915, Mahatma Gandhi introduced satyagraha—moral resistance rooted in truth and non-violence. Between 1917 and 1918, he supported indigo cultivators in Champaran, plague-affected peasants in Kheda demanding revenue relief, and cotton mill workers in Ahmedabad seeking fair wages.",
     "In which year did Mahatma Gandhi return to India from South Africa?", "1915.",
     "Which crop system triggered the 1917 Champaran Satyagraha in Bihar?", "The oppressive indigo plantation system.",
     "Explain how Gandhiji's Kheda and Ahmedabad campaigns differed in their target groups.", "Kheda (1917) supported rural peasants unable to pay land revenue due to crop failure and plague, whereas Ahmedabad (1918) supported urban cotton mill workers demanding higher wages."),

    ("Source Analysis: The Rowlatt Act and Jallianwala Bagh (1919)", "Nationalism in India",
     "Despite unanimous Indian opposition in the Imperial Legislative Council, the colonial government enacted the Rowlatt Act in 1919, authorizing detention of political prisoners without trial for two years. Peaceful hartals erupted nationwide, leading to martial law in Amritsar and General Dyer's unprovoked firing on a Baisakhi crowd on 13 April 1919.",
     "For how long could the Rowlatt Act detain political prisoners without trial?", "Two years.",
     "On which festival day did the Jallianwala Bagh massacre occur?", "Baisakhi (13 April 1919).",
     "Explain General Dyer's stated motive behind firing on the unarmed Amritsar crowd and its political consequence.", "Dyer aimed to 'produce a moral effect' of terror across Punjab, which instead shocked Indians and convinced Gandhiji to build a broader Hindu-Muslim mass movement."),

    ("Source Analysis: Khilafat Alliance and the Non-Cooperation Strategy", "Nationalism in India",
     "Seeing an opportunity to unite Hindus and Muslims, Mahatma Gandhi backed the Khilafat Committee formed by Muhammad Ali and Shaukat Ali in Bombay in 1919. In his 1909 work Hind Swaraj, he had argued British rule survived only through Indian cooperation, inspiring a staged boycott adopted at Nagpur in December 1920.",
     "Who formed the Khilafat Committee in Bombay in March 1919?", "Muhammad Ali and Shaukat Ali (the Ali brothers).",
     "At which December 1920 Congress session was the Non-Cooperation programme formally adopted?", "The Nagpur Session.",
     "Explain the two sequential stages proposed by Gandhiji for the Non-Cooperation Movement.", "First, surrendering government titles and boycotting schools, courts, councils, and foreign goods; second, launching full civil disobedience if the government used repression."),

    ("Source Analysis: Alluri Sitaram Raju and the Gudem Hills Rebellion", "Nationalism in India",
     "In the Gudem Hills of Andhra Pradesh, colonial forest closures barred tribal communities from grazing cattle and collecting fuelwood while forcing them into unpaid road-building begar. Inspiring rebels to wear khadi and quit drinking, Alluri Sitaram Raju nevertheless rejected strict non-violence, leading armed guerrilla raids until his execution in 1924.",
     "Why were Gudem Hills tribals angered by colonial forest administration?", "Forest closures denied grazing, fuelwood, and fruit collection, and forced unpaid begar for road building.",
     "How did Alluri Sitaram Raju's method differ from Mahatma Gandhi's core principle?", "Raju believed India could be liberated only by the use of force rather than non-violence.",
     "Explain two ways in which Raju remained inspired by Mahatma Gandhi despite adopting armed struggle.", "He praised Gandhiji's greatness and persuaded tribal people to wear khadi and give up drinking."),

    ("Source Analysis: The Simon Commission and Lahore Purna Swaraj (1927–29)", "Nationalism in India",
     "Constituted in 1927 under Sir John Simon to review India's constitutional framework, the seven-member commission contained no Indian representatives. Greeted with black flags and 'Go back Simon' protests in 1928, the backlash pushed Congress under Jawaharlal Nehru at Lahore in December 1929 to demand Purna Swaraj.",
     "Why did all Indian parties boycott the Simon Commission in 1928?", "Because it was an all-British commission with not a single Indian member.",
     "Who presided over the December 1929 Lahore Congress Session?", "Jawaharlal Nehru.",
     "State two historic decisions announced at the 1929 Lahore Congress.", "Formalizing the demand for 'Purna Swaraj' (complete independence) and declaring 26 January 1930 as Independence Day."),

    ("Source Analysis: The Dandi Salt March and Civil Disobedience (1930)", "Nationalism in India",
     "After Viceroy Irwin ignored Gandhiji's eleven demands sent on 31 January 1930, Gandhiji marched 240 miles from Sabarmati Ashram to coastal Dandi with 78 volunteers. On 6 April 1930, he boiled seawater to manufacture salt, triggering nationwide defiance of colonial salt laws, forest regulations, and revenue taxes.",
     "How many volunteers accompanied Mahatma Gandhi from Sabarmati to Dandi?", "78 trusted volunteers.",
     "On which date did Gandhiji ceremonially break the salt law at Dandi?", "6 April 1930.",
     "Explain why breaking the salt law marked a stronger challenge than the earlier 1920 boycott.", "Citizens were asked not merely to refuse cooperation with the British, but to actively break unjust colonial laws."),

    ("Source Analysis: Dr. B. R. Ambedkar and the Poona Pact (1932)", "Nationalism in India",
     "Organizing Dalits into the Depressed Classes Association in 1930, Dr. B. R. Ambedkar pressed for separate electorates at the Second Round Table Conference. Fearing separate electorates would permanently fracture Indian society, Mahatma Gandhi began a fast unto death, leading to the compromise Poona Pact in September 1932.",
     "Which association did Dr. B. R. Ambedkar establish in 1930?", "The Depressed Classes Association.",
     "Why did Mahatma Gandhi oppose separate electorates for Dalits?", "He believed separate electorates would slow down the process of Dalits' integration into society.",
     "State the core compromise agreed upon in the Poona Pact of September 1932.", "Depressed Classes received reserved seats in provincial and central legislative councils, but these were to be voted in by the general electorate."),

    ("Source Analysis: Visual Symbols and Folklore in Indian Nationalism", "Nationalism in India",
     "During the early twentieth century, nationalists turned to shared cultural symbols to unite diverse regions. Abanindranath Tagore painted Bharat Mata as a calm, spiritual mother, Natesa Sastri published Tamil folk tales in Madras, and Gandhiji designed the 1921 Swaraj tricolour featuring a spinning wheel at its centre.",
     "Who painted the famous ascetic image of Bharat Mata in 1905?", "Abanindranath Tagore.",
     "What four-volume collection did Natesa Sastri publish in Madras?", "The Folklore of Southern India.",
     "Explain what the spinning wheel in the 1921 Swaraj flag symbolized for Indian nationalists.", "It represented the Gandhian ideal of self-help and economic self-reliance against colonial cloth imports."),

    ("Source Analysis: Global Food Exchanges and the Irish Potato Famine", "The Making of a Global World",
     "Before the sixteenth century, foods like potatoes, maize, tomatoes, and chillies were unknown across Europe and Asia until European voyages reached the Americas. Adopted rapidly by Europe's poor, the potato transformed nutrition—yet when crop blight ruined Irish potato harvests in the mid-1840s, famine killed nearly one million people.",
     "From which continent did potatoes, maize, and tomatoes originate?", "The Americas.",
     "How did the introduction of the potato initially benefit Europe's poor?", "It enabled poor households to eat better and live longer.",
     "Explain what the mid-1840s Irish Potato Famine revealed about dependence on a single crop.", "When disease destroyed the potato crop, hundreds of thousands starved and millions were forced to emigrate."),

    ("Source Analysis: Rinderpest and Colonial Labour Control in Africa", "The Making of a Global World",
     "In the late 1880s, African cattle populations were devastated by Rinderpest, a fast-spreading cattle plague introduced via infected animals imported for Italian troops in Eritrea. Killing nearly 90% of Africa's cattle within years, the plague shattered pastoral self-sufficiency and enabled European colonisers to force Africans into mines and plantations.",
     "What percentage of African cattle was wiped out by Rinderpest in the 1890s?", "About 90 per cent.",
     "How did Rinderpest first enter East Africa in the late 1880s?", "Through infected cattle imported from British Asia to feed Italian soldiers invading Eritrea.",
     "Explain how European colonial powers used the cattle loss to control African labour.", "By monopolizing scarce remaining cattle and imposing taxes, Europeans forced impoverished Africans into wage labour in mines and plantations."),

    ("Source Analysis: The Great Depression and Indian Rural Distress (1929–34)", "The Making of a Global World",
     "Between 1928 and 1934, the Great Depression cut India's trade nearly in half and caused domestic wheat prices to plunge by 50 per cent. While peasant incomes collapsed, the British colonial administration refused to lower land revenue, forcing rural families to mortgage land and sell precious gold ornaments to survive.",
     "By how much did wheat prices in India fall between 1928 and 1934?", "About 50 per cent.",
     "How did British authorities respond to peasants' demand for revenue relief during the Depression?", "They refused to reduce land revenue demands.",
     "Explain how India's distress exports of gold paradoxically helped Britain recover after 1931.", "Indian peasants sold gold jewellery to pay taxes and debts, turning India into a major gold exporter that aided Britain's financial recovery."),

    ("Source Analysis: Proto-Industrialisation and Rural Merchant Networks", "The Age of Industrialisation",
     "Long before steam-powered factories appeared in Britain, merchants bypassed restrictive urban craft guilds by advancing cash to rural peasant households. Working from family cottages, peasants spun yarn and wove cloth for international markets, supplementing shrinking farm plots while merchants controlled finishing and export in towns.",
     "Why could new merchants NOT expand industrial production inside seventeenth-century European towns?", "Powerful urban craft and trade guilds held monopoly rights granted by rulers.",
     "Why did rural peasants eagerly accept advances from town merchants?", "Open fields were disappearing and small plots could no longer sustain growing peasant families.",
     "Explain why historians call this phase 'proto-industrialisation'.", "Large-scale industrial production for international markets existed across countryside networks before factories were built."),

    ("Source Analysis: East India Company Gomasthas and Indian Weavers", "The Age of Industrialisation",
     "After gaining political authority in Bengal and the Carnatic in the 1760s, the East India Company eliminated rival Indian brokers and appointed salaried supervisors called Gomasthas. Bound by Company cash advances, weavers lost freedom to bargain or sell to other merchants and faced harsh punishments whenever cloth deliveries were delayed.",
     "Who were the 'Gomasthas' appointed by the English East India Company?", "Paid servants appointed to supervise weavers, collect supplies, and examine cloth quality.",
     "Why did weavers lose bargaining power after accepting Company advances?", "Advances tied them exclusively to the Company, barring them from selling to other buyers at higher market prices.",
     "Explain two ways in which Gomasthas clashed with village weavers.", "Acting arrogantly as outsiders with sepoys and peons, Gomasthas punished weavers for delays and paid arbitrarily low prices."),

    ("Source Analysis: Indian Entrepreneurs and Early Cotton Mills", "The Age of Industrialisation",
     "Before establishing factories in Bombay and Calcutta, early Indian entrepreneurs like Dwarkanath Tagore, Dinshaw Petit, and Jamsetjee Nusserwanjee Tata accumulated capital as junior partners in Britain's opium and cotton trade with China. By 1854, Bombay's first cotton mill began spinning coarse yarn for weavers and Asian exports.",
     "In which city was India's first cotton spinning and weaving mill set up in 1854?", "Bombay.",
     "Which overseas trade helped Indian merchants accumulate capital for early factories?", "Trade with China (exporting opium and raw cotton).",
     "Explain why early Indian cotton mills avoided competing directly with Manchester cloth.", "They produced coarse cotton yarn used by Indian handloom weavers or exported to China rather than fine woven piece-goods."),

    ("Source Analysis: Gutenberg's Press and the Protestant Reformation", "Print Culture and the Modern World",
     "In the 1430s, Johann Gutenberg combined olive-press mechanics with metal-casting moulds in Strasbourg to build Europe's first movable-type press. By 1517, Martin Luther's Ninety-Five Theses criticizing Catholic Church practices were printed and circulated across Germany within weeks, igniting the Protestant Reformation.",
     "Which existing agricultural machine inspired the screw mechanism of Gutenberg's press?", "The olive press.",
     "Which major book did Gutenberg print first around 1448?", "The Bible (~180 copies).",
     "Explain why Martin Luther described printing as 'the ultimate gift of God'.", "Rapid reproduction of his Ninety-Five Theses and German Bible translations spread Reformation ideas far faster than hand-copied manuscripts ever could."),

    ("Source Analysis: Women Writers and Social Critique in Colonial India", "Print Culture and the Modern World",
     "Despite orthodox warnings that literacy would bring widowhood or moral corruption, nineteenth-century Indian women increasingly turned to print. Rashsundari Debi secretly taught herself to read and published 'Amar Jiban' (1876), while Tarabai Shinde and Pandita Ramabai in Maharashtra wrote boldly against upper-caste patriarchy and widow oppression.",
     "Name the first full-length Bengali autobiography written by a woman in 1876.", "Amar Jiban by Rashsundari Debi.",
     "Why did orthodox conservative families discourage girls from learning to read?", "Conservative Hindus feared a literate girl would be widowed, while conservative Muslims feared Urdu romances would corrupt women.",
     "Explain how women's journals in early twentieth-century India expanded social reform.", "Edited by women, vernacular journals discussed female education, widowhood, widow remarriage, and national politics."),

    ("Source Analysis: The Vernacular Press Act (1878) and Nationalist Defiance", "Print Culture and the Modern World",
     "Alarmed by rising nationalist criticism in Indian-language newspapers after 1857, the British government enacted the Vernacular Press Act in 1878, modelled on Irish Press Laws. Officials could warn editors, censor reports, and confiscate printing presses—yet papers like Amrita Bazar Patrika switched overnight to English to evade suppression.",
     "In which year was the Vernacular Press Act passed?", "1878.",
     "Which European law served as the model for the Vernacular Press Act?", "The Irish Press Laws.",
     "Explain how Indian newspapers responded to colonial censorship under this Act.", "Amrita Bazar Patrika converted overnight into an English daily to bypass vernacular restrictions, while Kesari continued mobilizing public opinion."),

    # --- GEOGRAPHY (26) ---
    ("Case Analysis: Resource Planning Across India's Diverse Regions", "Resources and Development",
     "India exhibits sharp regional imbalances in resource endowment: Jharkhand and Chhattisgarh possess rich coal and mineral deposits yet lag in industrial infrastructure, whereas Arunachal Pradesh holds abundant river water without transport links, and Rajasthan enjoys vast solar potential despite acute water scarcity.",
     "Which Indian region has abundant solar and wind energy yet suffers from water scarcity?", "Rajasthan.",
     "Why does resource availability alone fail to guarantee regional development?", "Development requires appropriate technology, skilled human capital, and supportive institutions alongside natural resources.",
     "State the first two steps of Resource Planning needed to balance such regional disparities.", "1. Surveying, mapping, and estimating regional resource inventories. 2. Evolving a planning structure with appropriate technology, skill, and institutions."),

    ("Case Analysis: Land Use Contrasts Between Punjab and the North-East", "Resources and Development",
     "India's 3.28 million sq km landmass shows stark variation in agricultural use. While Net Sown Area exceeds 80 per cent in flat, canal-irrigated Punjab and Haryana, it drops below 10 per cent in mountainous Arunachal Pradesh, Mizoram, and Manipur, where dense forests and steep terrain prevail.",
     "What percentage of India's total geographical area is reported under plain land?", "About 43 per cent.",
     "What is the desired forest cover percentage recommended by the National Forest Policy (1952)?", "33 per cent of geographical area.",
     "Explain two geographical reasons for the sharp contrast in Net Sown Area between Punjab and Arunachal Pradesh.", "Punjab has level alluvial plains and assured irrigation favouring farming, whereas Arunachal Pradesh has steep mountain slopes and thick forests."),

    ("Case Analysis: Alluvial vs Black Soils in Indian Agriculture", "Resources and Development",
     "Northern Indian river plains owe their dense population to fertile alluvial soils deposited by the Indus, Ganga, and Brahmaputra systems. In contrast, the Deccan plateau is blanketed by clayey black 'Regur' soil formed from volcanic basalt, famous for retaining moisture during dry spells and supporting cotton cultivation.",
     "Which three Himalayan river systems deposit India's northern alluvial plains?", "The Indus, Ganga, and Brahmaputra.",
     "By what local name is black cotton soil known in the Deccan plateau?", "Regur soil.",
     "Explain how summer cracks in black soil benefit farmers.", "Deep cracks formed during hot weather help proper aeration of the soil and allow deep root penetration."),

    ("Case Analysis: Laterite Soil and Plantation Crops in Southern India", "Resources and Development",
     "Found across high-rainfall tropical belts of Kerala, Karnataka, Tamil Nadu, and Odisha, laterite soil forms through intense leaching that washes away soluble silica and bases. Though naturally acidic and low in humus, careful manuring and slope conservation enable farmers to cultivate tea, coffee, and cashew nuts profitably.",
     "Which natural climatic process forms laterite soil?", "Intense leaching due to heavy tropical rainfall.",
     "Why is laterite soil generally low in humus content?", "High temperatures destroy most soil microorganisms (decomposers).",
     "Name two plantation or cash crops grown successfully on conserved laterite soils in southern India.", "Tea and coffee (in Karnataka, Kerala, TN), and cashew nut (red laterite in TN, AP, Kerala)."),

    ("Case Analysis: Project Tiger and India's Wildlife Conservation (1973)", "Forest and Wildlife Resources",
     "By 1973, India's tiger population had plunged from an estimated 55,000 a century earlier to just 1,827 due to poaching, shrinking forest corridors, and prey depletion. Launching Project Tiger alongside the 1972 Wildlife Protection Act created dedicated reserves including Corbett, Sundarbans, Bandhavgarh, Sariska, Manas, and Periyar.",
     "In which year was Project Tiger launched in India?", "1973.",
     "Name the state where Periyar Tiger Reserve is located.", "Kerala.",
     "State two human-driven threats that pushed the Indian tiger toward danger before 1973.", "Poaching for skin/bones trade and shrinking habitat caused by human population growth and prey depletion."),

    ("Case Analysis: Joint Forest Management (JFM) and Sacred Groves", "Forest and Wildlife Resources",
     "Starting with Odisha's pioneering 1988 resolution, Joint Forest Management (JFM) demonstrated that forest departments and village institutions can restore degraded forests together. Alongside statutory JFM, indigenous traditions such as Mundas' mahua groves and Bishnoi protection of blackbucks preserve biodiversity through cultural reverence.",
     "Which Indian state passed the first formal Joint Forest Management resolution in 1988?", "Odisha.",
     "Which two trees are worshipped by the Mundas and Santhals of Chota Nagpur?", "Mahua and kadamba trees.",
     "Explain what benefits local village communities receive under Joint Forest Management.", "In return for protecting degraded forests, villagers receive non-timber forest produce and a share in timber harvested on successful protection."),

    ("Case Analysis: Bhairodev Dakav 'Sonchuri' and Chipko Resistance", "Forest and Wildlife Resources",
     "Across India, rural citizens have often led conservation ahead of state agencies. In Rajasthan's Alwar district, five villages declared 1,200 hectares of forest as Bhairodev Dakav 'Sonchuri' with self-enforced bans on hunting, while the Himalayan Chipko Movement halted commercial tree-felling through peaceful community hugging of trees.",
     "In which Rajasthan district did five villages establish Bhairodev Dakav 'Sonchuri'?", "Alwar district.",
     "What was the primary method used by the Chipko Movement in the Himalayas?", "Resisting commercial deforestation through peaceful community protection of trees.",
     "Explain how the Beej Bachao Andolan in Tehri complements forest conservation.", "It proves diversified crop production without synthetic chemicals is economically viable, protecting agro-biodiversity."),

    ("Case Analysis: Sardar Sarovar Dam and Narmada Bachao Andolan", "Water Resources",
     "Built across the Narmada river in Gujarat, the Sardar Sarovar Dam is one of India's largest multi-purpose water projects, designed to supply irrigation and drinking water to drought-prone Gujarat and Rajasthan. However, reservoir submergence triggered the Narmada Bachao Andolan over tribal displacement, forest loss, and ecological disruption.",
     "On which river is the Sardar Sarovar Dam constructed?", "The Narmada River.",
     "Name two drought-prone states benefiting from Sardar Sarovar water supply.", "Gujarat and Rajasthan (alongside MP and Maharashtra).",
     "Explain two primary concerns raised by the Narmada Bachao Andolan.", "Large-scale displacement of local tribal and peasant communities without adequate rehabilitation, and submergence of forests and fertile land."),

    ("Case Analysis: Bamboo Drip Irrigation in Meghalaya", "Water Resources",
     "On steep, rocky hill slopes of Meghalaya where plastic pipes and electric pumps are impractical, farmers have practiced bamboo drip irrigation for over 200 years. Using split bamboo channels, 18–20 litres of spring water per minute is guided across hundreds of metres by gravity, delivering 20–80 drops per minute directly to betel leaf roots.",
     "In which north-eastern state is the 200-year-old bamboo drip irrigation system practiced?", "Meghalaya.",
     "What force drives water through bamboo channels across hilly terrain?", "Gravity (no electric pumps required).",
     "Explain why bamboo drip irrigation is ecologically ideal for steep hill farming.", "It prevents soil erosion on slopes and delivers water drop-by-drop directly to plant roots with minimal wastage."),

    ("Case Analysis: Atal Bhujal Yojana and Urban Aquifer Stress", "Water Resources",
     "Rapid expansion of private tube wells in urban housing colonies and intensive dry-season farming has caused alarming groundwater depletion. In response, the Atal Bhujal Yojana targets 8,220 water-stressed Gram Panchayats across seven states to shift community behaviour from reckless pumping toward conservation and recharge.",
     "How many water-stressed Gram Panchayats are covered under Atal Bhujal Yojana?", "8,220 Gram Panchayats across seven states.",
     "Why do urban housing societies contribute to falling groundwater tables?", "Many societies rely on private groundwater pumping devices to meet rising domestic water needs.",
     "State the core objective of the Jal Jeevan Mission (JJM) in rural India.", "To provide every rural household with assured supply of potable piped water at 55 litres per capita per day."),

    ("Case Analysis: Shifting Cultivation ('Jhumming') Across Regions", "Agriculture",
     "Primitive subsistence farmers clear a small patch of forest, burn the felled vegetation to enrich soil with ash, and grow cereals until fertility drops, then move to a fresh plot. Known as 'Jhumming' in north-eastern India, this age-old practice carries local names such as Bewar in Madhya Pradesh, Podu in Andhra Pradesh, and Milpa in Mexico.",
     "What is slash-and-burn agriculture called in north-eastern states like Assam and Mizoram?", "Jhumming.",
     "By what local name is shifting cultivation known in Madhya Pradesh?", "Bewar or Dahiya.",
     "Why is land productivity typically low in primitive subsistence farming?", "Farmers do not use fertilizers or modern inputs, depending solely on monsoon and natural soil fertility."),

    ("Case Analysis: Green Revolution vsFragmented Landholdings", "Agriculture",
     "While 1960s–70s Green Revolution technology—HYV seeds, chemical fertilizers, and canal irrigation—transformed Punjab and Haryana into India's grain bowl, the 'right of inheritance' continuously splits family farms into tiny, uneconomical plots across eastern and southern India, forcing maximum output pressure on shrinking holdings.",
     "Which regions of India benefited most from the 1960s–70s Green Revolution?", "Punjab, Haryana, and Western Uttar Pradesh.",
     "How does the 'right of inheritance' reduce farm profitability?", "Successive division of land among heirs renders landholdings too small to be economically viable.",
     "Name two institutional support schemes introduced to protect small Indian farmers.", "Kisan Credit Card (KCC) / Personal Accident Insurance Scheme (PAIS) and Minimum Support Price (MSP) / Crop Insurance."),

    ("Case Analysis: Beverage Crops — Tea in Assam and Coffee in Karnataka", "Agriculture",
     "India's plantation sector features two globally prized beverage crops: Tea thrives in the warm, moist, frost-free hills of Assam and Darjeeling with frequent showers and abundant skilled pluckers, while Arabica coffee—originally brought from Yemen—flourishes on shaded Nilgiri and Baba Budan hill slopes in Karnataka, Kerala, and Tamil Nadu.",
     "Which variety of coffee initially brought from Yemen is grown in India?", "Arabica coffee.",
     "Where were the first coffee plants introduced in India?", "Baba Budan Hills (Karnataka).",
     "Explain why tea estates require abundant, cheap, and skilled labour.", "Tea bushes require careful, frequent hand-plucking of tender leaves throughout the growing season and immediate processing within the estate."),

    ("Case Analysis: Golden Fibre (Jute) and Fibre Competition", "Agriculture",
     "Known as the 'Golden Fibre', jute grows best on annually renewed flood-plain soils of West Bengal, Bihar, Assam, and Odisha under high temperatures. Used for gunny bags, carpets, and ropes, jute lost market share to cheaper synthetic nylon—yet rising environmental awareness against plastics is reviving global demand for biodegradable jute.",
     "Why is jute called the 'Golden Fibre'?", "Due to its golden sheen and high commercial value.",
     "Which synthetic material eroded jute's traditional packaging market?", "Nylon (and synthetic plastics).",
     "State two soil and climatic requirements for jute cultivation.", "Well-drained fertile flood-plain soils renewed annually and high temperature during the growing season."),

    ("Case Analysis: Iron Ore Belts and Kudremukh Export Slurry", "Minerals and Energy Resources",
     "India possesses abundant high-grade hematite and magnetite iron ores. While Bailadila mines in Chhattisgarh export super-high-grade ore to Japan and South Korea via Vishakhapatnam port, Karnataka's Kudremukh mines—a 100 per cent export unit—pump iron ore as liquid slurry through a pipeline to a port near Mangaluru.",
     "Which iron-ore belt includes the famous Bailadila hills of Chhattisgarh?", "The Durg-Bastar-Chandrapur belt.",
     "Through which seaport is Bailadila iron ore exported to Japan and South Korea?", "Vishakhapatnam port.",
     "How is iron ore transported from Kudremukh mines to the coast, and why?", "It is transported as slurry through a pipeline to a port near Mangaluru, avoiding heavy bulk rail/road haulage across Western Ghats terrain."),

    ("Case Analysis: Mica and Bauxite in India's Industrial Base", "Minerals and Energy Resources",
     "Two non-ferrous and non-metallic minerals anchor modern electronics and aviation: Mica from Jharkhand's Koderma-Gaya-Hazaribagh belt splits into wafer-thin insulating sheets vital for electrical capacitors, while dark reddish bauxite mined at Panchpatmali in Odisha's Koraput district yields lightweight, corrosion-resistant aluminium.",
     "Which Jharkhand belt is India's leading producer of mica?", "The Koderma-Gaya-Hazaribagh belt.",
     "Which state is India's largest producer of bauxite?", "Odisha (Panchpatmali deposits in Koraput).",
     "State two physical properties that make mica indispensable in electrical industries.", "Excellent di-electric strength, low power loss factor, insulating properties, and resistance to high voltage."),

    ("Case Analysis: Rat-Hole Mining and Miner Safety Hazards", "Minerals and Energy Resources",
     "In Meghalaya's Jowai and Cherrapunjee, families traditionally extracted coal by digging narrow horizontal tunnels known as 'rat-hole mining', later banned by the National Green Tribunal. Across India, underground miners face severe occupational hazards including pulmonary diseases from dust, collapsing roofs, inundation, and coal fires.",
     "Which tribunal declared rat-hole mining in Meghalaya illegal?", "The National Green Tribunal (NGT).",
     "What health disorder commonly affects miners who inhale coal and mineral dust?", "Pulmonary (lung) diseases.",
     "State two environmental hazards caused by unregulated mining on surrounding land and water.", "Water sources get contaminated by mine drainage, and dumping of waste/slurry degrades fertile soil and streams."),

    ("Case Analysis: Coal Varieties and India's Geological Basins", "Minerals and Energy Resources",
     "India's coal reserves belong to two distinct geological ages: Gondwana coal (over 200 million years old) concentrated in the Damodar, Godavari, Mahanadi, and Son valleys, and younger Tertiary coal (about 55 million years old) in Meghalaya, Assam, and Nagaland. Depending on burial depth and heat, coal ranges from low-grade lignite at Neyveli to hard anthracite.",
     "Which geological age accounts for India's major metallurgical coal in the Damodar valley?", "Gondwana coal (over 200 million years old).",
     "Where are India's principal lignite brown coal reserves located?", "Neyveli in Tamil Nadu.",
     "Distinguish between Bituminous and Anthracite coal.", "Bituminous is the most popular commercial/metallurgical coal buried deep under high temperature; Anthracite is the highest-quality hard coal with maximum carbon content."),

    ("Case Analysis: Cotton Textiles — From Mumbai to Decentralised Looms", "Manufacturing Industries",
     "India's first modern cotton mill opened in Mumbai in 1854, clustering across Maharashtra and Gujarat due to black-soil cotton, humid coastal air, and port access. While spinning remains concentrated in Maharashtra, Gujarat, and Tamil Nadu, weaving is widely decentralised across handlooms, powerlooms, and mills to incorporate regional designs.",
     "In which year and city was India's first successful cotton textile mill established?", "1854 in Mumbai.",
     "Why is weaving more decentralised across India than spinning?", "To provide scope for incorporating traditional regional skills and designs in cotton, silk, zari, and embroidery.",
     "State two challenges currently facing India's cotton textile weaving sector.", "Erratic power supply, outdated machinery needing upgradation, and stiff competition from synthetic fibres."),

    ("Case Analysis: Chotanagpur Steel Belt and SAIL", "Manufacturing Industries",
     "Manufacturing one tonne of steel requires roughly 4 parts iron ore, 2 parts coking coal, and 1 part limestone, making transport costs decisive. Consequently, integrated steel plants—Bhilai, Durgapur, Bokaro, Rourkela, Jamshedpur, and Burnpur—cluster around the Chotanagpur plateau, with public-sector steel marketed nationwide through SAIL.",
     "What is the approximate ratio of iron ore, coking coal, and limestone in steelmaking?", "4 : 2 : 1.",
     "Which public-sector agency markets steel for all government steel plants in India?", "Steel Authority of India Ltd. (SAIL).",
     "Explain two locational advantages of the Chotanagpur plateau for iron and steel plants.", "Low cost of iron ore and high-grade coking coal in close proximity, plus cheap labour and vast domestic market potential."),

    ("Case Analysis: Sugar Mills Shifting Toward Maharashtra", "Manufacturing Industries",
     "Historically concentrated in Uttar Pradesh and Bihar, India's sugar industry has steadily shifted toward Maharashtra and southern states. Because harvested sugarcane loses sucrose rapidly during transport, mills must sit near cane fields; southern cane offers higher sucrose content, a cooler crushing season, and stronger cooperative management.",
     "Why is the sugar industry ideally suited to the cooperative sector?", "Because it is seasonal in nature, aligning well with farmer-owned cooperative mills.",
     "Why must sugarcane be crushed quickly after harvesting?", "Its sucrose content dries up and drops rapidly during long transport delays.",
     "State two reasons why sugar mills are expanding faster in Maharashtra than in Uttar Pradesh.", "Higher sucrose content in southern/western cane, cooler climate ensuring a longer crushing season, and more successful cooperatives."),

    ("Case Analysis: NTPC's Environmental Management System (ISO 14001)", "Manufacturing Industries",
     "As India's premier thermal power corporation, NTPC holds ISO 14001 certification for Environmental Management Systems. To curb air, water, and land degradation around coal plants, NTPC upgrades equipment for optimum fuel efficiency, recycles ash pond water, supplies fly ash for brick/cement making, and plants dense green belts.",
     "Which international environmental certification does NTPC hold for its EMS?", "ISO 14001.",
     "How does NTPC reduce solid waste accumulation from coal combustion?", "By maximizing ash utilisation (e.g., supplying fly ash to cement and brick industries).",
     "State two ecological practices NTPC uses around its power stations.", "Creating green belts for nurturing ecological balance and recycling ash-pond water and liquid waste."),

    ("Case Analysis: Golden Quadrilateral and Border Roads (BRO)", "Lifelines of National Economy",
     "To slash travel time between India's mega cities, NHAI launched the six-lane Golden Quadrilateral linking Delhi, Kolkata, Chennai, and Mumbai alongside the Srinagar–Kanniyakumari and Silchar–Porbandar corridors. Meanwhile, the Border Roads Organisation (established 1960) builds strategic all-weather roads across rugged northern and north-eastern Himalayan borders.",
     "Which government authority implements the Golden Quadrilateral Super Highways?", "National Highways Authority of India (NHAI).",
     "Which two cities form the terminal ends of the East-West Corridor?", "Silchar (Assam) and Porbandar (Gujarat).",
     "Explain two vital functions performed by the Border Roads Organisation (BRO).", "Constructing strategic roads in difficult northern/north-eastern border terrain and accelerating economic development of remote border regions."),

    ("Case Analysis: Indian Railways — Northern Plains vs Himalayas", "Lifelines of National Economy",
     "Binding India's economy for over 150 years, Indian Railways forms a dense network across the flat, fertile, densely populated Northern Plains. Conversely, laying tracks across Himalayan mountains, western Rajasthan sands, and Sahyadri passes faces high relief, sparse population, and steep engineering costs—though Konkan Railway transformed west-coast transit.",
     "In which year did India's first train run from Mumbai to Thane?", "1853 (34 km).",
     "Why are railway networks densest in the Northern Plains?", "Level land, high population density, and rich agricultural resources favour railway construction.",
     "State two geographic obstacles that limit railway expansion in the Himalayan region.", "High relief/steep gradients, sparse population, and lack of dense economic opportunities."),

    ("Case Analysis: Major Seaports — West Coast vs East Coast", "Lifelines of National Economy",
     "Along India's 7,516.6 km coastline, 12 major ports handle 95 per cent of foreign trade volume. On the west coast, Kandla relieves Mumbai, New Mangalore exports Kudremukh iron ore, and Kochchi sits on a natural lagoon; on the east coast, deep landlocked Vishakhapatnam and Paradip export iron ore alongside Chennai and Haldia-Kolkata.",
     "Which west-coast port was built after Independence to ease pressure on Mumbai port?", "Kandla (Deendayal Port) in Gujarat.",
     "Which east-coast port was built as a subsidiary to relieve pressure on Kolkata port?", "Haldia Port.",
     "Explain why Kolkata port requires constant dredging of the Hugli river.", "Because Kolkata is an inland riverine tidal port receiving heavy silt deposition from the Ganga-Brahmaputra system."),

    ("Case Analysis: International Trade, Balance of Trade, and Tourism", "Lifelines of National Economy",
     "Because natural resources are unevenly distributed across nations, international trade acts as an economic barometer for every country. When export value exceeds import value, a country enjoys a favourable balance of trade. Beyond physical goods like gems and chemicals, India's tourism sector employs over 15 million people and earns vital foreign exchange.",
     "What is a 'favourable balance of trade'?", "When the value of a country's exports exceeds the value of its imports.",
     "Approximately how many people are directly engaged in India's tourism industry?", "Over 15 million people.",
     "State two ways in which tourism benefits India beyond earning foreign exchange.", "It promotes national integration and supports local handicrafts and regional cultural pursuits."),
]

def build_case_part1():
    return [_case(*spec) for spec in CASE_SPECS_PART1]

if __name__ == "__main__":
    c1 = build_case_part1()
    print(f"Case Studies Part 1 count: {len(c1)}")
