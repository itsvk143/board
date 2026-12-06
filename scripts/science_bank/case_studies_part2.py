from science_bank.sci_helpers import case_q

def get_case_studies_part2():
    items = []

    # Physics Ch 9: Light - Reflection and Refraction (14)
    items.append(case_q(
        "Dentist Concave Mirror", "Light - Reflection and Refraction",
        "A dentist holds a small concave mirror of focal length $3\text{ cm}$ at a distance of $2\text{ cm}$ from a patient's molar tooth to inspect a cavity.",
        "What is the nature of the image of the tooth seen by the dentist?", r"Virtual, erect, and magnified",
        r"Object is between pole $P$ and focus $F$ ($2 < 3\text{ cm}$).",
        "Calculate the image distance $v$ using the mirror formula.", r"$v = +6\text{ cm}$ (behind the mirror)",
        r"$\frac{1}{v} = -\frac{1}{3} + \frac{1}{2} = +\frac{1}{6} \implies v = +6\text{ cm}$.",
        "Calculate the linear magnification produced, and explain why a convex mirror is NOT used by dentists.", r"$m = +3$; a convex mirror always forms a diminished image",
        r"$m = -\frac{6}{-2} = +3$; dentists need a magnified view.",
        "Mirror Formula", "Easy"
    ))
    items.append(case_q(
        "Vehicle Rear-View Convex Mirror", "Light - Reflection and Refraction",
        "A car's side rear-view mirror is a convex mirror of focal length $2\text{ m}$. A motorcycle is approaching $6\text{ m}$ behind the mirror.",
        "What is the radius of curvature of this convex mirror?", r"$+4\text{ m}$",
        r"$R = 2f = +4\text{ m}$.",
        "Find the position of the motorcycle's image in the mirror.", r"$v = +1.5\text{ m}$ behind the mirror",
        r"$\frac{1}{v} = \frac{1}{2} + \frac{1}{6} = \frac{4}{6} = \frac{2}{3} \implies v = +1.5\text{ m}$.",
        "Find the magnification and state two reasons why convex mirrors are used as rear-view mirrors.", r"$m = +0.25$; always gives an erect image and a wide field of view",
        r"$m = -\frac{1.5}{-6} = +0.25$.",
        "Spherical Mirrors", "Easy"
    ))
    items.append(case_q(
        "Slide Projector Convex Lens", "Light - Reflection and Refraction",
        "A teacher projects a $2\text{ cm}$ tall slide onto a screen using a convex lens of focal length $20\text{ cm}$. The slide is placed $30\text{ cm}$ in front of the lens.",
        "Between which two reference points of the lens is the slide placed?", r"Between $F_1$ ($20\text{ cm}$) and $2F_1$ ($40\text{ cm}$)",
        r"$20 < 30 < 40\text{ cm}$.",
        "At what distance behind the lens should the screen be placed to get a sharp image?", r"$+60\text{ cm}$",
        r"$\frac{1}{v} = \frac{1}{20} - \frac{1}{30} = \frac{1}{60} \implies v = +60\text{ cm}$.",
        "Calculate the magnification and the height of the projected image on the screen.", r"$m = -2$; $h' = -4\text{ cm}$ (inverted)",
        r"$m = \frac{60}{-30} = -2 \implies h' = -2 \times 2 = -4\text{ cm}$.",
        "Lens Formula", "Easy"
    ))
    items.append(case_q(
        "Diamond Sparkle & Refractive Index", "Light - Reflection and Refraction",
        "An optics lab compares light speeds in three transparent media: Water ($n = 1.33$), Crown glass ($n = 1.50$), and Diamond ($n = 2.42$). Speed of light in air is $3 \times 10^8\text{ m/s}$.",
        "In which of the three media does light travel the fastest?", r"Water ($n = 1.33$)",
        r"Lowest refractive index gives highest speed.",
        "Calculate the speed of light in Crown glass.", r"$2 \times 10^8\text{ m/s}$",
        r"$v = \frac{3 \times 10^8}{1.50} = 2 \times 10^8\text{ m/s}$.",
        "Calculate the refractive index of diamond with respect to crown glass, and state which way a ray bends when going from glass into diamond.", r"$n_{dg} = 1.61$; bends towards the normal",
        r"$n_{dg} = \frac{2.42}{1.50} \approx 1.61$; diamond is optically denser so ray bends towards normal.",
        "Refractive Index", "Medium"
    ))
    items.append(case_q(
        "Concave Lens Peephole", "Light - Reflection and Refraction",
        "A security door peephole uses a concave lens of focal length $20\text{ cm}$. A visitor stands $60\text{ cm}$ outside the door.",
        "Write the focal length $f$ and object distance $u$ with proper New Cartesian signs.", r"$f = -20\text{ cm}$, $u = -60\text{ cm}$",
        r"Concave lens has negative focal length; object is to the left ($u < 0$).",
        "Find the position of the virtual image formed.", r"$v = -15\text{ cm}$ (on the same side as the visitor)",
        r"$\frac{1}{v} = -\frac{1}{20} - \frac{1}{60} = -\frac{4}{60} = -\frac{1}{15} \implies v = -15\text{ cm}$.",
        "Calculate the magnification and state whether a concave lens can ever form a real image of a real object.", r"$m = +0.25$; No, a concave lens always forms a virtual, erect, diminished image",
        r"$m = \frac{-15}{-60} = +0.25$.",
        "Lens Formula", "Easy"
    ))
    items.append(case_q(
        "Optician Lens Combination", "Light - Reflection and Refraction",
        "An optician tests a patient by placing two thin lenses in contact: Lens A has focal length $+50\text{ cm}$ and Lens B has focal length $-25\text{ cm}$.",
        "Calculate the individual powers of Lens A and Lens B.", r"$P_A = +2.0\text{ D}$, $P_B = -4.0\text{ D}$",
        r"$P_A = \frac{100}{50} = +2.0\text{ D}$; $P_B = \frac{100}{-25} = -4.0\text{ D}$.",
        "Find the net power of the two-lens combination.", r"$-2.0\text{ D}$",
        r"$P = P_A + P_B = 2.0 - 4.0 = -2.0\text{ D}$.",
        "Find the combined focal length and state whether the combination acts as converging or diverging.", r"$f = -50\text{ cm}$ ($-0.5\text{ m}$); Diverging",
        r"$f = \frac{1}{-2.0} = -0.5\text{ m} = -50\text{ cm}$; negative power means diverging.",
        "Power of a Lens", "Easy"
    ))
    items.append(case_q(
        "Solar Furnace Mirror", "Light - Reflection and Refraction",
        "Students build a solar cooker using a concave mirror of focal length $40\text{ cm}$ aimed directly at the Sun to heat a small black vessel.",
        "Where should the black vessel be placed to receive maximum concentrated heat?", r"At the principal focus ($40\text{ cm}$ in front of the mirror)",
        r"Parallel solar rays converge at $F$.",
        "What is the radius of curvature of this mirror?", r"$-80\text{ cm}$ (magnitude $80\text{ cm}$)",
        r"$R = 2f = -80\text{ cm}$.",
        "If a small object is placed $80\text{ cm}$ in front of this mirror instead, where will its image form and what will be its magnification?", r"$v = -80\text{ cm}$, $m = -1$ (same size, real, inverted)",
        r"Object is at $C = 2f$, so image forms at $C$ with $m = -1$.",
        "Spherical Mirrors", "Easy"
    ))
    items.append(case_q(
        "Glass Slab Lateral Shift", "Light - Reflection and Refraction",
        "A laser ray strikes a rectangular glass slab ($n = 1.5$) in air at an angle of incidence $i = 45^\circ$, refracts inside, and emerges from the opposite parallel face into air.",
        "At the first air-glass interface, does the ray bend towards or away from the normal?", r"Towards the normal",
        r"Entering optically denser glass reduces speed.",
        "What is the angle of emergence $e$ when the ray exits back into air?", r"$e = 45^\circ$ (equal to angle of incidence)",
        r"Parallel faces reverse the refraction equally ($e = i$).",
        "What is lateral displacement, and how does it change if a thicker glass slab of the same material is used?", r"Perpendicular shift between incident and emergent ray paths; lateral displacement increases with slab thickness",
        r"Longer path inside thicker slab increases sideways shift.",
        "Refraction of Light", "Easy"
    ))
    items.append(case_q(
        "Magnifying Glass Experiment", "Light - Reflection and Refraction",
        "A stamp collector uses a convex lens of power $+10\text{ D}$ as a magnifying glass to examine fine details on a postage stamp held $6\text{ cm}$ from the lens.",
        "Find the focal length of the magnifying glass in centimetres.", r"$+10\text{ cm}$",
        r"$f = \frac{100}{10} = +10\text{ cm}$.",
        "Where is the virtual image of the stamp formed?", r"$v = -15\text{ cm}$ (on the same side as the stamp)",
        r"$\frac{1}{v} = \frac{1}{10} - \frac{1}{6} = \frac{3 - 5}{30} = -\frac{1}{15} \implies v = -15\text{ cm}$.",
        "Calculate the linear magnification and explain why the stamp must be held closer than $10\text{ cm}$.", r"$m = +2.5$; holding within $f$ ($<10\text{ cm}$) ensures a virtual, erect, magnified image",
        r"$m = \frac{-15}{-6} = +2.5$. Beyond $F_1$, the image becomes inverted.",
        "Lens Formula", "Medium"
    ))
    items.append(case_q(
        "Candle Screen Mirror Lab", "Light - Reflection and Refraction",
        "In an optics experiment, a student obtains a sharp, inverted image of a candle flame on a screen placed $45\text{ cm}$ from a mirror when the candle is at $15\text{ cm}$ from the mirror.",
        "Identify the type of mirror used.", r"Concave mirror",
        r"Only a concave mirror forms a real image on a screen.",
        "Calculate the linear magnification of the image.", r"$m = -3$",
        r"$m = -\frac{-45}{-15} = -3$.",
        "Calculate the focal length of the mirror and state the distance between the candle and the screen.", r"$f = -11.25\text{ cm}$; Distance $= 30\text{ cm}$",
        r"$\frac{1}{f} = -\frac{1}{45} - \frac{1}{15} = -\frac{4}{45} \implies f = -11.25\text{ cm}$. Distance $= 45 - 15 = 30\text{ cm}$.",
        "Mirror Formula", "Medium"
    ))
    items.append(case_q(
        "Convex Lens Equal Image", "Light - Reflection and Refraction",
        "An object $3\text{ cm}$ tall is placed $40\text{ cm}$ in front of a convex lens, and a real image of the exact same height ($3\text{ cm}$) is formed on a screen on the other side.",
        "At what distance from the lens is the screen placed?", r"$+40\text{ cm}$",
        r"Same-sized real image implies $m = -1$, so $v = -u = +40\text{ cm}$.",
        "What is the focal length of this convex lens?", r"$+20\text{ cm}$",
        r"Object is at $2F_1 = 40\text{ cm} \implies f = +20\text{ cm}$.",
        "Calculate the power of the lens and state what happens to the image if the object is moved $5\text{ cm}$ closer to the lens ($u = -35\text{ cm}$).", r"$P = +5.0\text{ D}$; image moves beyond $2F_2$ and becomes magnified",
        r"$P = \frac{100}{20} = +5.0\text{ D}$.",
        "Power of a Lens", "Easy"
    ))
    items.append(case_q(
        "Plane Mirror & Spherical Mirror", "Light - Reflection and Refraction",
        "A dressing room has a large plane mirror ($m = +1$) and a small circular makeup mirror that enlarges the face ($m = +2.5$) when held close.",
        "What type of spherical mirror is the makeup mirror?", r"Concave mirror",
        r"Only a concave mirror forms a magnified, erect image.",
        "What does $m = +1$ signify for a plane mirror?", r"Virtual, erect image of the exact same size as the object",
        r"Positive sign = erect; $|m| = 1$ = same size.",
        "If a person stands $2\text{ m}$ in front of the plane mirror and walks $0.5\text{ m}$ towards it, what is the new distance between the person and their image?", r"$3.0\text{ m}$",
        r"New object distance $= 1.5\text{ m}$, image is $1.5\text{ m}$ behind mirror, total distance $= 1.5 + 1.5 = 3.0\text{ m}$.",
        "Laws of Reflection", "Easy"
    ))
    items.append(case_q(
        "Snell's Law Investigation", "Light - Reflection and Refraction",
        "A student shines a ray of light from air into an unknown liquid X at an angle of incidence $45^\circ$ ($\sin 45^\circ \approx 0.707$) and measures the angle of refraction as $30^\circ$ ($\sin 30^\circ = 0.50$).",
        "State Snell's law of refraction.", r"$\frac{\sin i}{\sin r} = n_{21}$ (constant for a given pair of media)",
        r"Ratio of sine of angle of incidence to sine of angle of refraction is constant.",
        "Calculate the refractive index of liquid X.", r"$1.414$ (or $\sqrt{2}$)",
        r"$n = \frac{\sin 45^\circ}{\sin 30^\circ} = \frac{1/\sqrt{2}}{1/2} = \sqrt{2} \approx 1.414$.",
        "Find the speed of light in liquid X (take $c = 3 \times 10^8\text{ m/s}$).", r"$2.12 \times 10^8\text{ m/s}$",
        r"$v = \frac{3 \times 10^8}{1.414} \approx 2.12 \times 10^8\text{ m/s}$.",
        "Refractive Index", "Medium"
    ))
    items.append(case_q(
        "Converging Lens Magnification", "Light - Reflection and Refraction",
        "A convex lens of focal length $15\text{ cm}$ forms a real image $3$ times larger than a small LED bulb.",
        "What is the sign and value of the magnification $m$?", r"$m = -3$",
        r"Real images formed by a single lens are inverted, so $m < 0$.",
        "Express image distance $v$ in terms of object distance $u$.", r"$v = -3u$",
        r"$m = \frac{v}{u} = -3 \implies v = -3u$.",
        "Calculate the object distance $u$ and image distance $v$ using the lens formula.", r"$u = -20\text{ cm}$, $v = +60\text{ cm}$",
        r"$\frac{1}{-3u} - \frac{1}{u} = \frac{1}{15} \implies -\frac{4}{3u} = \frac{1}{15} \implies u = -20\text{ cm}$, $v = +60\text{ cm}$.",
        "Lens Formula", "Hard"
    ))

    # Physics Ch 10: Human Eye and Colourful World (10) [NO SUNRISE/SUNSET COLOUR]
    items.append(case_q(
        "Back-Bench Student Myopia", "Human Eye and Colourful World",
        "Arun sits on the back bench of his classroom and cannot read the whiteboard $4\text{ m}$ away clearly. An eye specialist finds his far point is $1.0\text{ m}$.",
        "Name the defect of vision Arun is suffering from.", r"Myopia (near-sightedness)",
        r"Can see near objects clearly, distant objects blurred.",
        "Where is the image of the whiteboard formed in Arun's uncorrected eye?", r"In front of the retina",
        r"Excessive lens curvature or elongated eyeball.",
        "Calculate the focal length and power of the corrective lens Arun needs, and name the lens type.", r"$f = -1.0\text{ m}$, $P = -1.0\text{ D}$; Concave lens",
        r"$P = \frac{1}{-1.0} = -1.0\text{ D}$.",
        "Myopia", "Easy"
    ))
    items.append(case_q(
        "Reading Glasses Hypermetropia", "Human Eye and Colourful World",
        "Mrs. Sharma holds her newspaper $50\text{ cm}$ away to read comfortably because letters blur at $25\text{ cm}$, though she sees distant road signs clearly.",
        "Name the defect of vision Mrs. Sharma has.", r"Hypermetropia (far-sightedness)",
        r"Near point has receded beyond $25\text{ cm}$.",
        "Where do rays from a book at $25\text{ cm}$ focus in her uncorrected eye?", r"Behind the retina",
        r"Eye lens focal length is too long or eyeball is too short.",
        "Calculate the focal length and power of the reading glasses needed to restore her near point to $25\text{ cm}$.", r"$f = +50\text{ cm}$ ($+0.5\text{ m}$), $P = +2.0\text{ D}$ (Convex lens)",
        r"$\frac{1}{f} = \frac{1}{-50} - \frac{1}{-25} = \frac{1}{50} \implies f = +0.5\text{ m} \implies P = +2.0\text{ D}$.",
        "Hypermetropia", "Medium"
    ))
    items.append(case_q(
        "Prism Dispersion Spectrum", "Human Eye and Colourful World",
        "A beam of white sunlight enters a dark room through a pinhole and passes through a triangular glass prism onto a white screen, forming a 7-colour band.",
        "Name the optical phenomenon occurring inside the prism.", r"Dispersion of white light",
        r"Splitting of white light into VIBGYOR.",
        "Which colour appears at the bottom (most deviated) and which at the top (least deviated) of the spectrum?", r"Most deviated: Violet; Least deviated: Red",
        r"Violet bends most due to shortest wavelength.",
        "How did Isaac Newton prove that the prism itself did not create these colours, and that sunlight is a mixture of seven colours?", r"By placing a second identical inverted prism in the path of the spectrum, which recombined the 7 colours back into white light",
        r"Newton's two-prism recombination experiment.",
        "Dispersion", "Easy"
    ))
    items.append(case_q(
        "Grandfather's Bifocal Spectacles", "Human Eye and Colourful World",
        "A 65-year-old grandfather notices he can neither read his phone clearly without holding it far nor see distant bus numbers sharply. His doctor prescribes bifocal lenses.",
        "Name this age-related defect of vision.", r"Presbyopia",
        r"Loss of accommodation power with age.",
        "State two physiological causes of presbyopia.", r"Gradual weakening of ciliary muscles and diminishing flexibility of the eye lens",
        r"Reduces ability to adjust focal length.",
        "Describe the lens types in the upper and lower halves of his bifocal spectacles and their respective purposes.", r"Upper half: concave lens (for distant vision); Lower half: convex lens (for near reading)",
        r"Corrects both myopia and hypermetropia simultaneously.",
        "Presbyopia", "Easy"
    ))
    items.append(case_q(
        "Night Sky: Stars vs Planets", "Human Eye and Colourful World",
        "On a clear night, Rhea notices that bright stars seem to flicker continuously, whereas the planet Jupiter shines steadily without twinkling.",
        "Name the optical phenomenon responsible for the twinkling of stars.", r"Atmospheric refraction",
        r"Bending of starlight through turbulent air layers of varying refractive index.",
        "Why do stars appear slightly higher than their actual position when near the horizon?", r"Air refractive index increases downwards, bending starlight towards the normal",
        r"Apparent position is shifted upwards.",
        "Explain why Jupiter does not twinkle like stars.", r"Jupiter is much closer and acts as an extended source made of many point-sized areas whose random light variations average out to zero",
        r"Extended source vs point source.",
        "Atmospheric Phenomena", "Easy"
    ))
    items.append(case_q(
        "Blue Sky & Red Signals", "Human Eye and Colourful World",
        "Traffic police use red lights at intersections and fog signals, while on clear afternoons the sky overhead looks bright blue.",
        "Which phenomenon causes the blue colour of the clear sky?", r"Scattering of light (by fine atmospheric air molecules)",
        r"Shorter-wavelength blue light scatters much more than red.",
        "Why do astronauts in orbit see a completely black sky instead of blue?", r"There is no atmosphere in space to scatter sunlight",
        r"No scattering particles $\rightarrow$ dark sky.",
        "Why is red chosen for danger and stop signals, and why do dense clouds appear white?", r"Red has longest wavelength and is scattered least by fog/smoke (visible from afar); large water droplets in clouds scatter all colours equally (white)",
        r"Particle-size dependence of scattering.",
        "Scattering of Light", "Easy"
    ))
    items.append(case_q(
        "Eye Accommodation & Iris", "Human Eye and Colourful World",
        "When Maya steps out of a dark movie theatre into bright noon sunlight, she squints momentarily before her eyes adjust comfortably.",
        "Which part of the eye controls the size of the pupil?", r"Iris",
        r"Muscular diaphragm regulating light entry.",
        "Did Maya's pupil constrict (become smaller) or dilate in bright sunlight?", r"Constrict (become smaller)",
        r"Reduces excess light entering the retina.",
        "Explain how ciliary muscles adjust the eye lens when Maya shifts her gaze from a distant billboard to her wristwatch.", r"Ciliary muscles contract, increasing lens curvature (thickening the lens) and decreasing its focal length to focus near objects on the retina",
        r"Power of accommodation.",
        "Accommodation", "Easy"
    ))
    items.append(case_q(
        "Rainbow After Rain", "Human Eye and Colourful World",
        "Right after an afternoon rain shower, a bright rainbow arches across the eastern sky while the Sun shines from the west.",
        "What acts as tiny natural prisms to produce a rainbow?", r"Suspended water droplets in the atmosphere",
        r"Raindrops disperse sunlight.",
        "Name the three optical processes that occur inside each raindrop to form a rainbow.", r"Refraction, dispersion, and internal reflection",
        r"Followed by final refraction as rays exit toward the observer.",
        "Why is a rainbow always seen in the direction opposite to the Sun?", r"Because sunlight enters the front of raindrops, reflects internally off the back wall, and emerges back toward the observer facing away from the Sun",
        r"Geometry of internal reflection in droplets.",
        "Dispersion", "Medium"
    ))
    items.append(case_q(
        "Tyndall Effect in Forest", "Human Eye and Colourful World",
        "Early morning sunlight filters through the misty canopy of a dense forest, making distinct slanting shafts of light visible in the air.",
        "Name this phenomenon of light beams becoming visible due to scattering.", r"Tyndall effect",
        r"Scattering of light by colloidal-sized particles.",
        "Which particles in the forest air scatter the sunlight?", r"Tiny suspended water droplets (mist) and dust particles",
        r"Act as colloidal scatterers.",
        "How does the colour of scattered light depend on the size of the scattering particles?", r"Very fine particles scatter mainly short-wavelength blue light; larger particles scatter longer wavelengths; very large particles scatter all wavelengths equally (white)",
        r"Rayleigh vs large-particle scattering.",
        "Scattering of Light", "Easy"
    ))
    items.append(case_q(
        "Advance Sunrise & Retina", "Human Eye and Colourful World",
        "Astronomers note that the Sun becomes visible about $2$ minutes before it actually crosses the eastern horizon, and remains visible $2$ minutes after setting below the western horizon.",
        "How many total minutes is the apparent length of the day increased due to this effect?", r"$4$ minutes",
        r"$2\text{ min} + 2\text{ min} = 4\text{ minutes}$.",
        "Name the atmospheric phenomenon responsible for advance sunrise and delayed sunset.", r"Atmospheric refraction",
        r"Sunlight bends downwards through denser lower air.",
        "Once this sunlight enters the eye, where is the real inverted image formed, and which nerve sends signals to the brain?", r"Image forms on the retina; the optic nerve transmits electrical signals to the brain",
        r"Rods and cones on retina convert light to neural impulses.",
        "Atmospheric Phenomena", "Easy"
    ))

    # Physics Ch 11: Electricity (14)
    items.append(case_q(
        "Household Parallel Wiring", "Electricity",
        "An electrician wires a kitchen with a $220\text{ V}$ parallel circuit supplying a $100\text{ W}$ bulb, a $400\text{ W}$ mixer, and a $1500\text{ W}$ microwave oven.",
        "What is the potential difference across each appliance when all are switched on?", r"$220\text{ V}$",
        r"Parallel branches receive equal supply voltage.",
        "Calculate the total power and total current drawn when all three run together.", r"$P = 2000\text{ W}$; $I = 9.09\text{ A}$",
        r"$I = \frac{2000}{220} \approx 9.09\text{ A}$.",
        "Which appliance has the lowest electrical resistance, and why shouldn't they be wired in series?", r"The $1500\text{ W}$ microwave ($R = \frac{220^2}{1500} = 32.27\,\Omega$); in series they can't be switched independently and won't receive $220\text{ V}$",
        r"$R = V^2/P$ is smallest for highest power.",
        "Parallel Combination", "Medium"
    ))
    items.append(case_q(
        "Monthly Electricity Bill", "Electricity",
        "A family uses $4$ LED bulbs of $15\text{ W}$ each for $5\text{ hours/day}$, $2$ fans of $80\text{ W}$ each for $10\text{ hours/day}$, and $1$ air-cooler of $200\text{ W}$ for $6\text{ hours/day}$.",
        "Calculate the daily energy consumed by the $4$ LED bulbs in $\text{kWh}$.", r"$0.3\text{ kWh}$",
        r"$4 \times 0.015\text{ kW} \times 5\text{ h} = 0.3\text{ kWh}$.",
        "Calculate the total daily energy consumed by all appliances combined.", r"$3.1\text{ kWh}$",
        r"Fans: $2 \times 0.08 \times 10 = 1.6\text{ kWh}$; Cooler: $0.2 \times 6 = 1.2\text{ kWh}$. Total $= 0.3 + 1.6 + 1.2 = 3.1\text{ kWh}$.",
        "Find the total energy consumed in $30$ days and the monthly bill at ₹$5.00\text{ per kWh}$.", r"$93\text{ kWh}$; Bill $= ₹465$",
        r"$3.1 \times 30 = 93\text{ kWh} \implies 93 \times 5 = ₹465$.",
        "Electrical Energy", "Easy"
    ))
    items.append(case_q(
        "Ohm's Law V-I Graph", "Electricity",
        "In a physics lab, a student records voltage $V$ and current $I$ for a nichrome wire: $(2\text{ V}, 0.5\text{ A})$, $(4\text{ V}, 1.0\text{ A})$, $(6\text{ V}, 1.5\text{ A})$, and $(8\text{ V}, 2.0\text{ A})$.",
        "What is the shape of the $V\text{--}I$ graph for this wire?", r"A straight line passing through the origin",
        r"Direct proportionality $V \propto I$.",
        "Calculate the resistance of the nichrome wire from the data.", r"$4\,\Omega$",
        r"$R = \frac{V}{I} = \frac{2}{0.5} = 4\,\Omega$.",
        "If this wire is replaced by another nichrome wire of the same length but double the cross-sectional area, what will be the new resistance and current at $8\text{ V}$?", r"$R_{\text{new}} = 2\,\Omega$; $I = 4.0\text{ A}$",
        r"$R \propto \frac{1}{A} \implies R$ halves to $2\,\Omega$; $I = \frac{8}{2} = 4.0\text{ A}$.",
        "Ohm's Law", "Easy"
    ))
    items.append(case_q(
        "Mixed Resistor Network", "Electricity",
        "A student connects two resistors $R_1 = 6\,\Omega$ and $R_2 = 3\,\Omega$ in parallel, and connects this parallel pair in series with $R_3 = 4\,\Omega$ across a $12\text{ V}$ battery.",
        "Calculate the equivalent resistance of the parallel pair $R_1$ and $R_2$.", r"$2\,\Omega$",
        r"$R_p = \frac{6 \times 3}{6 + 3} = 2\,\Omega$.",
        "Calculate the total resistance and total current in the circuit.", r"$R_{\text{total}} = 6\,\Omega$; $I = 2\text{ A}$",
        r"$R_{\text{total}} = 2 + 4 = 6\,\Omega$; $I = \frac{12}{6} = 2\text{ A}$.",
        "Find the potential difference across $R_3$ and the current flowing through $R_1$ ($6\,\Omega$).", r"$V_3 = 8\text{ V}$; $I_1 = \frac{2}{3}\text{ A}$ ($\approx 0.67\text{ A}$)",
        r"$V_3 = 2 \times 4 = 8\text{ V}$; remaining $4\text{ V}$ across parallel pair gives $I_1 = \frac{4}{6} = \frac{2}{3}\text{ A}$.",
        "Series and Parallel", "Medium"
    ))
    items.append(case_q(
        "Joule Heating Electric Toaster", "Electricity",
        "An electric toaster has a nichrome heating coil of resistance $44\,\Omega$ and operates on a $220\text{ V}$ mains supply for $5$ minutes.",
        "Calculate the current drawn by the toaster.", r"$5\text{ A}$",
        r"$I = \frac{220}{44} = 5\text{ A}$.",
        "Calculate the power rating of the toaster.", r"$1100\text{ W}$ ($1.1\text{ kW}$)",
        r"$P = VI = 220 \times 5 = 1100\text{ W}$.",
        "Calculate the total heat energy produced in $5$ minutes, and explain why nichrome is used instead of pure copper for the coil.", r"$H = 330000\text{ J}$ ($330\text{ kJ}$); nichrome has high resistivity and resists oxidation at high temperature",
        r"$H = P \times t = 1100 \times 300 = 330000\text{ J}$.",
        "Heating Effect of Electric Current", "Easy"
    ))
    items.append(case_q(
        "Stretching & Resistivity of Wire", "Electricity",
        "A technician takes a uniform copper wire of length $2\text{ m}$, cross-sectional area $1.0 \times 10^{-6}\text{ m}^2$, and resistance $0.034\,\Omega$. She then stretches a similar $5\,\Omega$ wire to double its length at constant volume.",
        "Calculate the resistivity of copper from the first wire.", r"$1.7 \times 10^{-8}\,\Omega\cdot\text{m}$",
        r"$\rho = \frac{RA}{l} = \frac{0.034 \times 10^{-6}}{2} = 1.7 \times 10^{-8}\,\Omega\cdot\text{m}$.",
        "Does stretching the $5\,\Omega$ wire change its resistivity?", r"No (resistivity depends only on material and temperature)",
        r"Intrinsic property remains unchanged.",
        "Calculate the new resistance of the stretched $5\,\Omega$ wire when its length is doubled at constant volume.", r"$20\,\Omega$",
        r"Doubling length halves area, so $R' = \rho\frac{2l}{A/2} = 4R = 20\,\Omega$.",
        "Resistivity", "Medium"
    ))
    items.append(case_q(
        "Electric Bulb Filament & Gas", "Electricity",
        "A traditional incandescent bulb is rated $100\text{ W}, 220\text{ V}$ and uses a thin coiled tungsten filament enclosed in a glass bulb filled with argon and nitrogen.",
        "Why is tungsten chosen for the bulb filament?", r"Very high melting point ($3380^\circ\text{C}$) so it glows white-hot without melting",
        r"Also has high tensile strength.",
        "Why is the bulb filled with chemically inactive nitrogen and argon instead of air?", r"To prevent oxidation (burning out) of the hot tungsten filament",
        r"Oxygen would rapidly oxidise hot tungsten.",
        "Calculate the resistance of this bulb's filament, and the power it consumes if operated at $110\text{ V}$.", r"$R = 484\,\Omega$; $P = 25\text{ W}$",
        r"$R = \frac{220^2}{100} = 484\,\Omega$. At $110\text{ V}$, $P = \frac{110^2}{484} = 25\text{ W}$.",
        "Electric Power", "Medium"
    ))
    items.append(case_q(
        "Charge & Work in a Circuit", "Electricity",
        "A $12\text{ V}$ car battery drives a steady current of $3\text{ A}$ through a headlight lamp for $2$ minutes.",
        "Calculate the total electric charge flowing through the lamp in $2$ minutes.", r"$360\text{ C}$",
        r"$Q = It = 3 \times 120 = 360\text{ C}$.",
        "Calculate the total work done by the battery in moving this charge.", r"$4320\text{ J}$",
        r"$W = VQ = 12 \times 360 = 4320\text{ J}$.",
        "How many electrons pass through the filament in $2$ minutes? ($e = 1.6 \times 10^{-19}\text{ C}$)", r"$2.25 \times 10^{21}$ electrons",
        r"$n = \frac{360}{1.6 \times 10^{-19}} = 2.25 \times 10^{21}$.",
        "Electric Current", "Easy"
    ))
    items.append(case_q(
        "Series String of Decorative Lights", "Electricity",
        "A festival lighting string has $20$ identical small bulbs connected in series across a $220\text{ V}$ supply, drawing a total current of $0.5\text{ A}$.",
        "What is the total resistance of the $20$-bulb string?", r"$440\,\Omega$",
        r"$R_{\text{total}} = \frac{220}{0.5} = 440\,\Omega$.",
        "What is the resistance of each individual bulb?", r"$22\,\Omega$",
        r"$R_{\text{bulb}} = \frac{440}{20} = 22\,\Omega$.",
        "What happens if one bulb fuses (breaks) in this series string, and what is the potential difference across each working bulb?", r"All $20$ bulbs go off (circuit breaks); PD across each bulb $= 11\text{ V}$",
        r"$V_{\text{bulb}} = \frac{220}{20} = 11\text{ V}$.",
        "Series Combination", "Easy"
    ))
    items.append(case_q(
        "Ammeter & Voltmeter Connections", "Electricity",
        "A student sets up a circuit with a $6\text{ V}$ cell, a $12\,\Omega$ resistor, an ammeter, and a voltmeter to measure current and potential difference.",
        "How should the ammeter and voltmeter be connected relative to the $12\,\Omega$ resistor?", r"Ammeter in series; Voltmeter in parallel across the resistor",
        r"Standard instrument placement.",
        "Why should an ideal ammeter have very low resistance and an ideal voltmeter very high resistance?", r"Low-$R$ ammeter avoids reducing circuit current; high-$R$ voltmeter draws negligible current",
        r"Minimises measurement disturbance.",
        "Calculate the readings shown by the ammeter and voltmeter in this circuit.", r"Ammeter $= 0.5\text{ A}$; Voltmeter $= 6\text{ V}$",
        r"$I = \frac{6}{12} = 0.5\text{ A}$; $V = 6\text{ V}$.",
        "Ohm's Law", "Easy"
    ))
    items.append(case_q(
        "Choosing a Protective Fuse", "Electricity",
        "An electric geyser is rated $2.2\text{ kW}, 220\text{ V}$, and a room heater is rated $1.1\text{ kW}, 220\text{ V}$. A homeowner has $5\text{ A}$, $10\text{ A}$, and $15\text{ A}$ fuses available.",
        "Calculate the normal operating current of the geyser.", r"$10\text{ A}$",
        r"$I = \frac{2200}{220} = 10\text{ A}$.",
        "Calculate the normal operating current of the room heater.", r"$5\text{ A}$",
        r"$I = \frac{1100}{220} = 5\text{ A}$.",
        "Which fuse rating should be used for the geyser alone, and what happens if both appliances are plugged into one $15\text{ A}$ socket simultaneously?", r"$15\text{ A}$ fuse for geyser (since $10\text{ A}$ needs margin); running both draws $15\text{ A}$, overloading/risking blowing the $15\text{ A}$ fuse",
        r"Total current $10 + 5 = 15\text{ A}$ reaches/exceeds socket limit.",
        "Safety Devices", "Medium"
    ))
    items.append(case_q(
        "Comparing Series & Parallel Heat", "Electricity",
        "Two identical resistors of $10\,\Omega$ each are first connected in series and then in parallel to the same $10\text{ V}$ battery for $10$ seconds each.",
        "Find the equivalent resistance in series and in parallel.", r"Series: $20\,\Omega$; Parallel: $5\,\Omega$",
        r"$R_s = 10 + 10 = 20\,\Omega$; $R_p = \frac{10}{2} = 5\,\Omega$.",
        "Calculate the heat produced in $10\text{ s}$ in the series arrangement.", r"$50\text{ J}$",
        r"$H_s = \frac{V^2}{R_s}t = \frac{100}{20} \times 10 = 50\text{ J}$.",
        "Calculate the heat produced in $10\text{ s}$ in the parallel arrangement and find the ratio $H_p : H_s$.", r"$H_p = 200\text{ J}$; Ratio $4 : 1$",
        r"$H_p = \frac{100}{5} \times 10 = 200\text{ J}$; $200 : 50 = 4 : 1$.",
        "Heating Effect of Electric Current", "Medium"
    ))
    items.append(case_q(
        "Three-Resistor Diagnostic", "Electricity",
        "Three resistors of $4\,\Omega$, $6\,\Omega$, and $12\,\Omega$ are available in a lab kit with a $12\text{ V}$ DC supply.",
        "What is the maximum resistance obtainable using all three resistors?", r"$22\,\Omega$ (all in series)",
        r"$4 + 6 + 12 = 22\,\Omega$.",
        "What is the minimum resistance obtainable using all three resistors?", r"$2\,\Omega$ (all in parallel)",
        r"$\frac{1}{R_p} = \frac{1}{4} + \frac{1}{6} + \frac{1}{12} = \frac{6}{12} = \frac{1}{2} \implies R_p = 2\,\Omega$.",
        "How can all three be connected to obtain an effective resistance of $8\,\Omega$, and what current will flow from the $12\text{ V}$ battery?", r"Connect $6\,\Omega$ and $12\,\Omega$ in parallel ($4\,\Omega$), then in series with $4\,\Omega$ ($8\,\Omega$); $I = 1.5\text{ A}$",
        r"$I = \frac{12}{8} = 1.5\text{ A}$.",
        "Series and Parallel", "Medium"
    ))
    items.append(case_q(
        "Electric Kettle Efficiency", "Electricity",
        "An electric kettle of resistance $48.4\,\Omega$ is plugged into a $220\text{ V}$ outlet to boil water.",
        "Calculate the current flowing through the kettle.", r"$4.55\text{ A}$ (or $\frac{220}{48.4} = 4.545\text{ A}$)",
        r"$I = \frac{220}{48.4} \approx 4.55\text{ A}$.",
        "Calculate the power of the kettle.", r"$1000\text{ W}$ ($1\text{ kW}$)",
        r"$P = \frac{V^2}{R} = \frac{48400}{48.4} = 1000\text{ W}$.",
        "How much energy in joules and $\text{kWh}$ does the kettle consume if operated for $15$ minutes?", r"$9 \times 10^5\text{ J}$ ($0.25\text{ kWh}$)",
        r"$E = 1\text{ kW} \times 0.25\text{ h} = 0.25\text{ kWh} = 900000\text{ J}$.",
        "Electrical Energy", "Easy"
    ))

    # Physics Ch 12: Magnetic Effects of Electric Current (10)
    # [STRICTLY NO MOTOR/GENERATOR/EMI/RIGHT-HAND RULE]
    items.append(case_q(
        "Solenoid Electromagnet Crane", "Magnetic Effects of Electric Current",
        "A scrapyard uses a large electromagnet made by winding many turns of insulated copper wire around a soft iron core, powered by a DC battery.",
        "What is the shape of magnetic field lines inside a long current-carrying solenoid?", r"Parallel straight lines (uniform magnetic field)",
        r"Field strength is uniform inside the solenoid.",
        "Why is soft iron used as the core instead of steel?", r"Soft iron magnetises strongly and loses magnetism immediately when current is switched off",
        r"Allows easy release of scrap iron.",
        "State two ways the scrapyard operator can increase the lifting strength of this electromagnet.", r"Increase the electric current or increase the number of coil turns",
        r"$B \propto nI$.",
        "Electromagnets", "Easy"
    ))
    items.append(case_q(
        "Oersted Compass Deflection", "Magnetic Effects of Electric Current",
        "A student places a magnetic compass below a straight horizontal copper wire running North–South and connects the wire to a battery so current flows from North to South.",
        "Why does the compass needle deflect when the switch is closed?", r"Electric current produces a magnetic field around the wire",
        r"Oersted's discovery.",
        "Name the rule used to find the direction of the magnetic field around a straight current-carrying wire.", r"Maxwell's right-hand thumb rule",
        r"Thumb along current, curled fingers along magnetic field.",
        "What happens to the compass deflection if (a) current is reversed, and (b) the compass is moved farther away from the wire?", r"(a) Deflection reverses direction; (b) Deflection decreases (weaker field)",
        r"Field direction reverses with current and weakens with distance.",
        "Right-Hand Thumb Rule", "Easy"
    ))
    items.append(case_q(
        "Kicking-Wire Magnetic Force", "Magnetic Effects of Electric Current",
        "In a lab demonstration, a short aluminium rod $AB$ is suspended horizontally between the poles of a strong horseshoe magnet (North pole below, South pole above). Current flows from $B$ to $A$.",
        "Why does the aluminium rod jump sideways when current is switched on?", r"A current-carrying conductor placed in a magnetic field experiences a mechanical force",
        r"Interaction between wire's field and magnet's field.",
        "Name the rule that predicts the direction of displacement of the rod.", r"Fleming's left-hand rule",
        r"Forefinger = Field, Middle finger = Current, Thumb = Force.",
        "When is the force on the rod maximum, and what happens if BOTH the current direction and the magnet poles are reversed simultaneously?", r"Maximum at $90^\circ$ to field; reversing both keeps the force direction unchanged",
        r"Two sign reversals cancel out.",
        "Fleming's Left-Hand Rule", "Medium"
    ))
    items.append(case_q(
        "Domestic Wiring & Earthing", "Magnetic Effects of Electric Current",
        "An electrician inspects a house's $220\text{ V}, 50\text{ Hz}$ domestic wiring system and checks the red, black, and green wires inside a 3-pin power socket for a metallic geyser.",
        "Identify the live, neutral, and earth wires by their standard Indian insulation colours.", r"Live: Red; Neutral: Black; Earth: Green",
        r"Standard colour coding.",
        "What is the potential difference between the live and neutral wires?", r"$220\text{ V}$",
        r"Indian mains voltage.",
        "Explain how the green earth wire protects a user if the live wire accidentally touches the metallic body of the geyser.", r"Earth wire provides a low-resistance path to ground, keeping the casing at $0\text{ V}$ and blowing the fuse instead of shocking the user",
        r"Essential safety earthing.",
        "Domestic Electric Circuits", "Easy"
    ))
    items.append(case_q(
        "Short Circuit & MCB Trip", "Magnetic Effects of Electric Current",
        "During summer, a family plugs a room cooler, an iron, and an electric kettle into a single extension board on a $5\text{ A}$ lighting circuit, causing the MCB to trip immediately.",
        "Name the phenomenon caused by connecting too many high-power appliances to one socket.", r"Overloading",
        r"Total current exceeds circuit rating.",
        "How does short-circuiting differ from overloading?", r"Short-circuiting occurs when live and neutral wires touch directly due to damaged insulation",
        r"Resistance drops near zero, spiking current abruptly.",
        "Explain why the fuse/MCB is always connected in the live wire and state two precautions against overloading.", r"Connecting in live wire disconnects high-voltage supply when tripped; Precautions: use separate $15\text{ A}$ power sockets for heavy appliances and avoid multi-plug adapters",
        r"Safe domestic circuit practice.",
        "Safety Devices", "Easy"
    ))
    items.append(case_q(
        "Bar Magnet Field Mapping", "Magnetic Effects of Electric Current",
        "A student places a bar magnet on white paper, sprinkles fine iron filings around it, and gently taps the paper.",
        "Where do the iron filings cluster most densely, and what does this indicate?", r"Near the North and South poles; indicates strongest magnetic field",
        r"Crowded field lines = stronger field.",
        "What is the direction of magnetic field lines outside the bar magnet and inside it?", r"Outside: North to South; Inside: South to North",
        r"Form closed continuous loops.",
        "Explain why two magnetic field lines can never intersect each other.", r"Intersection would imply a compass needle at that point points in two directions simultaneously, which is impossible",
        r"Unique tangent direction.",
        "Magnetic Field Lines", "Easy"
    ))
    items.append(case_q(
        "Circular Coil Magnetic Field", "Magnetic Effects of Electric Current",
        "A circular copper coil of $50$ turns carries a steady DC current. Viewed from the front face, the current flows anticlockwise.",
        "Which magnetic pole (North or South) does the front face of the coil behave as?", r"North pole",
        r"Anticlockwise current = North pole (clock-face rule).",
        "How do the magnetic field lines appear right at the centre of the circular coil?", r"As a straight line perpendicular to the plane of the coil",
        r"Arcs straighten out at the centre.",
        "Compare the magnetic field strength of this $50$-turn coil with a single-turn loop of the same radius carrying the same current, and state what happens if current is doubled.", r"$50$ times stronger; doubling current doubles the magnetic field strength",
        r"Fields of all $50$ turns add in the same direction.",
        "Magnetic Field", "Medium"
    ))
    items.append(case_q(
        "Alpha Particle in Magnetic Field", "Magnetic Effects of Electric Current",
        "In a physics accelerator demonstration, a beam of positively charged alpha particles moves horizontally from East to West through a uniform magnetic field directed vertically downwards.",
        "What is the direction of conventional electric current corresponding to the moving positive alpha particles?", r"East to West (same as their motion)",
        r"Conventional current follows positive charge motion.",
        "Name the rule used to find the direction of magnetic force on the alpha particles.", r"Fleming's left-hand rule",
        r"Left hand: Forefinger = Field, Middle finger = Current, Thumb = Force.",
        "Find the direction of deflection of the alpha particles, and state how the deflection would change for negatively charged electrons moving in the same direction.", r"Deflected towards South; electrons would deflect in the opposite direction (North)",
        r"Forefinger down, middle finger West $\rightarrow$ thumb South.",
        "Fleming's Left-Hand Rule", "Hard"
    ))
    items.append(case_q(
        "AC vs DC Power Supply", "Magnetic Effects of Electric Current",
        "A mobile phone charger converts $220\text{ V}, 50\text{ Hz}$ wall-outlet AC into low-voltage DC to charge the phone's battery.",
        "What is the main difference between AC and DC?", r"AC reverses direction periodically, whereas DC flows in one constant direction",
        r"Alternating vs Direct current.",
        "How many times does Indian $50\text{ Hz}$ AC reverse its direction in $1$ second?", r"$100$ times per second",
        r"Each cycle reverses direction twice ($50 \times 2 = 100$).",
        "State one major advantage of AC over DC for long-distance power transmission from power plants to cities.", r"AC voltage can be easily stepped up for low-loss transmission and stepped down at homes with minimal energy loss",
        r"High-voltage transmission reduces $I^2Rt$ losses.",
        "Domestic Electric Circuits", "Easy"
    ))
    items.append(case_q(
        "Solenoid Polarity Check", "Magnetic Effects of Electric Current",
        "A student winds an insulated wire around a cardboard tube, connects it to a battery, and brings a compass needle near End A; the North pole of the compass is repelled.",
        "Which magnetic pole is End A of the solenoid?", r"North pole",
        r"Like poles repel each other.",
        "Which magnetic pole is the opposite End B of the solenoid?", r"South pole",
        r"Solenoid behaves like a bar magnet with N and S poles.",
        "What happens to the polarity of End A and End B if the battery terminals are reversed, and what happens if a soft iron rod is inserted inside the tube?", r"End A becomes South and End B becomes North; inserting soft iron makes the magnetic field much stronger",
        r"Reversing current reverses poles; soft iron amplifies field.",
        "Solenoid", "Easy"
    ))

    return items

if __name__ == "__main__":
    cs2 = get_case_studies_part2()
    print("Science Case Studies Part 2 count:", len(cs2))
