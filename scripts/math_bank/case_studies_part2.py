from math_bank.math_helpers import case_q

def get_case_studies_part2():
    items = []

    # Chapter 8: Introduction to Trigonometry (8 Case Studies)
    items.append(case_q(
        "Wheelchair Ramp Design", "Introduction to Trigonometry",
        "A hospital constructs a right-angled wheelchair ramp $ABC$ right-angled at $B$, with horizontal base $BC = 6\text{ m}$ and angle of inclination $\angle ACB = 30^\circ$.",
        "Find the vertical height $AB$ of the ramp.", r"$2\sqrt{3}\text{ m}$",
        r"$\tan 30^\circ = \frac{AB}{6} \implies AB = \frac{6}{\sqrt{3}} = 2\sqrt{3}\text{ m}$.",
        "Find the sloping length $AC$ of the ramp.", r"$4\sqrt{3}\text{ m}$",
        r"$\cos 30^\circ = \frac{6}{AC} \implies AC = \frac{12}{\sqrt{3}} = 4\sqrt{3}\text{ m}$.",
        "Verify that $\sin^2 C + \cos^2 C = 1$ using the side lengths of $\triangle ABC$.", r"$\frac{1}{4} + \frac{3}{4} = 1$",
        r"$\sin C = \frac{2\sqrt{3}}{4\sqrt{3}} = \frac{1}{2}$ and $\cos C = \frac{6}{4\sqrt{3}} = \frac{\sqrt{3}}{2}$. $\sin^2 C + \cos^2 C = \frac{1}{4} + \frac{3}{4} = 1$.",
        "Trigonometric Ratios of Specific Angles", "Easy"
    ))
    items.append(case_q(
        "Triangular Sail Rigging", "Introduction to Trigonometry",
        "A triangular sail $\triangle PQR$ is right-angled at $Q$, with sides $PQ = 8\text{ m}$ and $QR = 15\text{ m}$.",
        "Find the length of the hypotenuse $PR$.", r"$17\text{ m}$",
        r"$PR = \sqrt{8^2 + 15^2} = \sqrt{64 + 225} = \sqrt{289} = 17\text{ m}$.",
        "Write the values of $\sin P$ and $\tan R$.", r"$\sin P = \frac{15}{17}$, $\tan R = \frac{8}{15}$",
        r"$\sin P = \frac{QR}{PR} = \frac{15}{17}$; $\tan R = \frac{PQ}{QR} = \frac{8}{15}$.",
        "Evaluate $\sec^2 P - \tan^2 P$ and $\frac{\sin P + \cos P}{\sec P}$.", r"$1$ and $\frac{184}{289}$",
        r"By identity, $\sec^2 P - \tan^2 P = 1$. Also $\cos P = \frac{8}{17}$, $\sec P = \frac{17}{8}$. $\frac{15/17 + 8/17}{17/8} = \frac{23}{17} \times \frac{8}{17} = \frac{184}{289}$.",
        "Trigonometric Ratios", "Easy"
    ))
    items.append(case_q(
        "Solar Tracker Calibration", "Introduction to Trigonometry",
        "A solar panel tilts through two acute angles $A$ and $B$ ($A > B$) such that $\sin(A - B) = \frac{1}{2}$ and $\cos(A + B) = 0$ ($0^\circ < A + B \le 90^\circ$).",
        "Find the value of $A - B$.", r"$30^\circ$",
        r"Since $\sin 30^\circ = \frac{1}{2}$ and $A - B$ is acute, $A - B = 30^\circ$.",
        "Find the value of $A + B$.", r"$90^\circ$",
        r"Since $\cos 90^\circ = 0$, $A + B = 90^\circ$.",
        "Determine $A$ and $B$, and evaluate $\tan A + \cot B$.", r"$A = 60^\circ, B = 30^\circ$; Value $= 2\sqrt{3}$",
        r"Adding gives $2A = 120^\circ \implies A = 60^\circ$ and $B = 30^\circ$. $\tan 60^\circ + \cot 30^\circ = \sqrt{3} + \sqrt{3} = 2\sqrt{3}$.",
        "Trigonometric Ratios of Specific Angles", "Medium"
    ))
    items.append(case_q(
        "Surveying a Right-Angled Plot", "Introduction to Trigonometry",
        "In a right-angled plot $\triangle ABC$ ($\angle B = 90^\circ$), the difference between the hypotenuse $AC$ and side $BC$ is $2\text{ m}$, while $AB = 8\text{ m}$.",
        "Using Pythagoras theorem, find the lengths $BC$ and $AC$.", r"$BC = 15\text{ m}$, $AC = 17\text{ m}$",
        r"Let $BC = x$, so $AC = x + 2$. $(x + 2)^2 = x^2 + 8^2 \implies 4x + 4 = 64 \implies 4x = 60 \implies x = 15\text{ m}$, $AC = 17\text{ m}$.",
        "Find $\csc A$ and $\cot C$.", r"$\csc A = \frac{17}{15}$, $\cot C = \frac{15}{8}$",
        r"$\csc A = \frac{AC}{BC} = \frac{17}{15}$; $\cot C = \frac{BC}{AB} = \frac{15}{8}$.",
        "Verify that $1 + \cot^2 A = \csc^2 A$ for this triangle.", r"Both equal $\frac{289}{225}$",
        r"$1 + \cot^2 A = 1 + \left(\frac{8}{15}\right)^2 = 1 + \frac{64}{225} = \frac{289}{225} = \left(\frac{17}{15}\right)^2 = \csc^2 A$.",
        "Trigonometric Identities", "Medium"
    ))
    items.append(case_q(
        "Trigonometric Signal Mixing", "Introduction to Trigonometry",
        "In an electronics lab, two wave amplitudes satisfy $x = 3\sin\theta + 4\cos\theta$ and $y = 3\cos\theta - 4\sin\theta$ for an acute angle $\theta$.",
        "Expand $x^2$ in terms of $\sin\theta$ and $\cos\theta$.", r"$9\sin^2\theta + 16\cos^2\theta + 24\sin\theta\cos\theta$",
        r"$x^2 = (3\sin\theta + 4\cos\theta)^2 = 9\sin^2\theta + 16\cos^2\theta + 24\sin\theta\cos\theta$.",
        "Expand $y^2$ in terms of $\sin\theta$ and $\cos\theta$.", r"$9\cos^2\theta + 16\sin^2\theta - 24\sin\theta\cos\theta$",
        r"$y^2 = (3\cos\theta - 4\sin\theta)^2 = 9\cos^2\theta + 16\sin^2\theta - 24\sin\theta\cos\theta$.",
        "Prove that $x^2 + y^2$ is constant and find its exact value.", r"$25$",
        r"$x^2 + y^2 = 9(\sin^2\theta + \cos^2\theta) + 16(\cos^2\theta + \sin^2\theta) = 9(1) + 16(1) = 25$.",
        "Trigonometric Identities", "Medium"
    ))
    items.append(case_q(
        "Roof Pitch Calculation", "Introduction to Trigonometry",
        "A carpenter builds a symmetric gable roof where each half forms a right triangle with a horizontal run of $4\text{ m}$ and a pitch angle $\theta$ satisfying $4\tan\theta = 3$.",
        "Find the vertical rise of the roof.", r"$3\text{ m}$",
        r"$\tan\theta = \frac{\text{Rise}}{\text{Run}} = \frac{3}{4} \implies \frac{\text{Rise}}{4} = \frac{3}{4} \implies \text{Rise} = 3\text{ m}$.",
        "Find $\sin\theta$ and $\cos\theta$.", r"$\sin\theta = \frac{3}{5}$, $\cos\theta = \frac{4}{5}$",
        r"Slant length $= \sqrt{4^2 + 3^2} = 5\text{ m}$. Thus $\sin\theta = \frac{3}{5}$ and $\cos\theta = \frac{4}{5}$.",
        "Evaluate $\frac{5\sin\theta - 2\cos\theta}{\sec\theta + \tan\theta}$.", r"$\frac{7}{10}$",
        r"Numerator $= 5\left(\frac{3}{5}\right) - 2\left(\frac{4}{5}\right) = 3 - \frac{8}{5} = \frac{7}{5}$. Denominator $= \frac{5}{4} + \frac{3}{4} = 2$. Value $= \frac{7/5}{2} = \frac{7}{10}$.",
        "Trigonometric Ratios", "Easy"
    ))
    items.append(case_q(
        "Angle Calibration Table", "Introduction to Trigonometry",
        "A robotics student tests an arm joint at standard angles $0^\circ, 30^\circ, 45^\circ, 60^\circ,$ and $90^\circ$.",
        "Evaluate $2\tan^2 45^\circ + \cos^2 30^\circ - \sin^2 60^\circ$.", r"$2$",
        r"$2(1)^2 + \left(\frac{\sqrt{3}}{2}\right)^2 - \left(\frac{\sqrt{3}}{2}\right)^2 = 2$.",
        "For what acute angle $\theta$ does $\sqrt{2}\sin\theta = 1$?", r"$45^\circ$",
        r"$\sin\theta = \frac{1}{\sqrt{2}} \implies \theta = 45^\circ$.",
        "If $\sec\theta + \tan\theta = 3$, find the value of $\sec\theta - \tan\theta$ and hence find $\sin\theta$.", r"$\sec\theta - \tan\theta = \frac{1}{3}$; $\sin\theta = \frac{4}{5}$",
        r"Since $\sec^2\theta - \tan^2\theta = 1$, $\sec\theta - \tan\theta = \frac{1}{3}$. Adding gives $2\sec\theta = \frac{10}{3} \implies \cos\theta = \frac{3}{5}$, so $\sin\theta = \sqrt{1 - \frac{9}{25}} = \frac{4}{5}$.",
        "Trigonometric Identities", "Medium"
    ))
    items.append(case_q(
        "Optical Prism Bench", "Introduction to Trigonometry",
        "On an optical bench, a laser beam meets a sensor at angle $\theta$ where $\cot\theta = \frac{7}{8}$.",
        "Evaluate $\frac{(1 + \sin\theta)(1 - \sin\theta)}{(1 + \cos\theta)(1 - \cos\theta)}$ in terms of $\cot\theta$.", r"$\cot^2\theta$",
        r"$\frac{1 - \sin^2\theta}{1 - \cos^2\theta} = \frac{\cos^2\theta}{\sin^2\theta} = \cot^2\theta$.",
        "Find the numerical value of the expression above when $\cot\theta = \frac{7}{8}$.", r"$\frac{49}{64}$",
        r"$\cot^2\theta = \left(\frac{7}{8}\right)^2 = \frac{49}{64}$.",
        "Also find the exact value of $\sec^2\theta - \csc^2\theta$ for $\cot\theta = \frac{7}{8}$.", r"$\frac{1695}{3136}$",
        r"$\sec^2\theta = 1 + \tan^2\theta = 1 + \frac{64}{49} = \frac{113}{49}$; $\csc^2\theta = 1 + \cot^2\theta = 1 + \frac{49}{64} = \frac{113}{64}$. Difference $= \frac{113}{49} - \frac{113}{64} = \frac{1695}{3136}$.",
        "Trigonometric Identities", "Medium"
    ))

    # Chapter 9: Some Applications of Trigonometry (8 Case Studies)
    items.append(case_q(
        "Coastal Lighthouse Watch", "Some Applications of Trigonometry",
        "From the top of a $60\text{ m}$ high lighthouse, a guard spots two fishing boats approaching on the same side of the lighthouse. Their angles of depression are $30^\circ$ and $60^\circ$.",
        "What are the angles of elevation of the top of the lighthouse from the two boats?", r"$30^\circ$ and $60^\circ$",
        r"By alternate interior angles, the angles of elevation equal the respective angles of depression: $30^\circ$ and $60^\circ$.",
        "Find the distance of the nearer boat from the base of the lighthouse.", r"$20\sqrt{3}\text{ m}$",
        r"Distance $= 60\cot 60^\circ = \frac{60}{\sqrt{3}} = 20\sqrt{3}\text{ m}$.",
        "Find the distance between the two boats. (Take $\sqrt{3} = 1.732$)", r"$40\sqrt{3}\text{ m} \approx 69.28\text{ m}$",
        r"Farther boat distance $= 60\cot 30^\circ = 60\sqrt{3}\text{ m}$. Distance between boats $= 60\sqrt{3} - 20\sqrt{3} = 40\sqrt{3} = 69.28\text{ m}$.",
        "Heights and Distances", "Easy"
    ))
    items.append(case_q(
        "Hot Air Balloon Festival", "Some Applications of Trigonometry",
        "A hot air balloon rises vertically above a launch pad $P$. An observer standing $100\text{ m}$ away from $P$ on level ground measures the angle of elevation of the balloon as $30^\circ$ at $9:00\text{ AM}$ and $60^\circ$ at $9:02\text{ AM}$.",
        "Find the height of the balloon at $9:00\text{ AM}$.", r"$\frac{100}{\sqrt{3}}\text{ m}$ (or $57.74\text{ m}$)",
        r"$h_1 = 100\tan 30^\circ = \frac{100}{\sqrt{3}}\text{ m}$.",
        "Find the height of the balloon at $9:02\text{ AM}$.", r"$100\sqrt{3}\text{ m}$ (or $173.2\text{ m}$)",
        r"$h_2 = 100\tan 60^\circ = 100\sqrt{3}\text{ m}$.",
        "Calculate the vertical distance risen in $2$ minutes and the average speed of ascent in $\text{m/min}$ (use $\sqrt{3} = 1.732$).", r"Distance $= 115.47\text{ m}$, Speed $= 57.73\text{ m/min}$",
        r"Distance $= 100\sqrt{3} - \frac{100}{\sqrt{3}} = \frac{200}{\sqrt{3}} = \frac{200 \times 1.732}{3} \approx 115.47\text{ m}$. Speed $= \frac{115.47}{2} \approx 57.73\text{ m/min}$.",
        "Heights and Distances", "Medium"
    ))
    items.append(case_q(
        "Firefighter Rescue Ladder", "Some Applications of Trigonometry",
        "A fire engine parks on a road and extends a $20\text{ m}$ ladder to reach a window on a burning building. When the ladder makes an angle of $60^\circ$ with the ground, it reaches a window on the $4^{\text{th}}$ floor.",
        "How high is the $4^{\text{th}}$-floor window above the ladder's pivot?", r"$10\sqrt{3}\text{ m}$ (approx. $17.32\text{ m}$)",
        r"$h = 20\sin 60^\circ = 20 \cdot \frac{\sqrt{3}}{2} = 10\sqrt{3}\text{ m}$.",
        "How far is the base of the ladder from the wall?", r"$10\text{ m}$",
        r"$d = 20\cos 60^\circ = 20 \cdot \frac{1}{2} = 10\text{ m}$.",
        "Without moving the base of the ladder, the firefighters tilt it to an angle of $30^\circ$ to reach a lower window. Find the height of the lower window.", r"$\frac{10}{\sqrt{3}}\text{ m}$ (approx. $5.77\text{ m}$)",
        r"Keeping horizontal distance $10\text{ m}$ fixed, height $= 10\tan 30^\circ = \frac{10}{\sqrt{3}} \approx 5.77\text{ m}$.",
        "Heights and Distances", "Medium"
    ))
    items.append(case_q(
        "Mountain Cable Car", "Some Applications of Trigonometry",
        "A cable car travels along a straight cable from a base station $A$ at ground level to a hilltop station $B$ at an elevation angle of $30^\circ$. The length of the cable $AB$ is $600\text{ m}$.",
        "Find the vertical height of the hilltop station $B$ above the base station $A$.", r"$300\text{ m}$",
        r"Height $= 600\sin 30^\circ = 300\text{ m}$.",
        "Find the horizontal distance between $A$ and the point directly below $B$.", r"$300\sqrt{3}\text{ m}$",
        r"Horizontal distance $= 600\cos 30^\circ = 300\sqrt{3}\text{ m}$.",
        "From $B$, the angle of elevation of a communication tower's top $T$ (built on the hilltop) from $A$ is $45^\circ$. Find the height of the tower $BT$. (Use $\sqrt{3} = 1.732$)", r"$219.6\text{ m}$",
        r"Total height of $T$ above ground $= (300\sqrt{3})\tan 45^\circ = 300\sqrt{3} = 519.6\text{ m}$. Tower height $= 519.6 - 300 = 219.6\text{ m}$.",
        "Heights and Distances", "Medium"
    ))
    items.append(case_q(
        "River Bridge Surveying", "Some Applications of Trigonometry",
        "A surveyor stands on a bridge $12\text{ m}$ above the water surface of a straight river. She observes the angles of depression of the two opposite banks directly across from each other as $45^\circ$ and $30^\circ$.",
        "Find the horizontal distance from the point directly below the surveyor to the nearer bank.", r"$12\text{ m}$",
        r"Nearer distance $= 12\cot 45^\circ = 12\text{ m}$.",
        "Find the horizontal distance to the farther bank.", r"$12\sqrt{3}\text{ m}$",
        r"Farther distance $= 12\cot 30^\circ = 12\sqrt{3}\text{ m}$.",
        "Calculate the total width of the river across the bridge. (Use $\sqrt{3} = 1.73$)", r"$32.76\text{ m}$",
        r"Width $= 12 + 12\sqrt{3} = 12(1 + 1.73) = 12 \times 2.73 = 32.76\text{ m}$.",
        "Heights and Distances", "Easy"
    ))
    items.append(case_q(
        "Radio Transmission Mast", "Some Applications of Trigonometry",
        "A $10\text{ m}$ tall radio mast stands vertically on the roof of a building. From a point $P$ on the ground, the angle of elevation of the bottom of the mast is $45^\circ$ and that of the top of the mast is $60^\circ$.",
        "If the height of the building is $h\text{ m}$, what is the horizontal distance of $P$ from the building in terms of $h$?", r"$h\text{ m}$",
        r"$\tan 45^\circ = \frac{h}{d} = 1 \implies d = h\text{ m}$.",
        "Write the trigonometric equation for the top of the mast from $P$.", r"$\frac{h + 10}{h} = \sqrt{3}$",
        r"$\tan 60^\circ = \frac{h + 10}{d} = \frac{h + 10}{h} = \sqrt{3}$.",
        "Find the height of the building. (Use $\sqrt{3} = 1.732$)", r"$13.66\text{ m}$",
        r"$h(\sqrt{3} - 1) = 10 \implies h = \frac{10}{\sqrt{3} - 1} = 5(\sqrt{3} + 1) = 5(2.732) = 13.66\text{ m}$.",
        "Heights and Distances", "Medium"
    ))
    items.append(case_q(
        "Shadow of a Tall Chimney", "Some Applications of Trigonometry",
        "The shadow of a factory chimney standing on level ground is $20\text{ m}$ longer when the Sun's altitude is $45^\circ$ than when it is $60^\circ$.",
        "Let $h$ be the height of the chimney. Express the length of the shorter shadow in terms of $h$.", r"$\frac{h}{\sqrt{3}}\text{ m}$",
        r"At $60^\circ$, shadow $x = h\cot 60^\circ = \frac{h}{\sqrt{3}}$.",
        "Express the length of the longer shadow in terms of $h$.", r"$h\text{ m}$",
        r"At $45^\circ$, shadow $= h\cot 45^\circ = h$.",
        "Find the height of the chimney. (Use $\sqrt{3} = 1.732$)", r"$47.32\text{ m}$",
        r"$h - \frac{h}{\sqrt{3}} = 20 \implies h\left(\frac{\sqrt{3} - 1}{\sqrt{3}}\right) = 20 \implies h = \frac{20\sqrt{3}}{\sqrt{3} - 1} = 10\sqrt{3}(\sqrt{3} + 1) = 10(3 + 1.732) = 47.32\text{ m}$.",
        "Heights and Distances", "Hard"
    ))
    items.append(case_q(
        "Lake Reflection Observation", "Some Applications of Trigonometry",
        "From a point $20\text{ m}$ above the surface of a calm lake, the angle of elevation of a stationary drone is $30^\circ$ and the angle of depression of its reflection in the lake is $60^\circ$.",
        "If the drone is at height $H\text{ m}$ above the lake, what is the vertical distance of its reflection below the lake surface?", r"$H\text{ m}$",
        r"By laws of reflection in a plane mirror (lake surface), the image is at the same depth $H\text{ m}$ below the surface.",
        "Express the horizontal distance $d$ in terms of $H$ using the $30^\circ$ elevation.", r"$d = (H - 20)\sqrt{3}$",
        r"$\tan 30^\circ = \frac{H - 20}{d} \implies d = (H - 20)\sqrt{3}$.",
        "Find the height $H$ of the drone above the lake.", r"$40\text{ m}$",
        r"From the $60^\circ$ depression, $\tan 60^\circ = \frac{H + 20}{d} \implies d = \frac{H + 20}{\sqrt{3}}$. Equating: $(H - 20)\sqrt{3} = \frac{H + 20}{\sqrt{3}} \implies 3H - 60 = H + 20 \implies 2H = 80 \implies H = 40\text{ m}$.",
        "Heights and Distances", "Hard"
    ))

    # Chapter 10: Circles (8 Case Studies)
    items.append(case_q(
        "Ferris Wheel Support Cables", "Circles",
        "A circular Ferris wheel of radius $10\text{ m}$ has centre $O$. Two straight support cables $PA$ and $PB$ are anchored at a ground point $P$ ($OP = 26\text{ m}$) and are tangent to the wheel's outer rim at $A$ and $B$.",
        "What is the measure of $\angle OAP$? State the theorem.", r"$90^\circ$ (Theorem 10.1: tangent $\perp$ radius at point of contact)",
        r"The tangent at any point of a circle is perpendicular to the radius through the point of contact.",
        "Find the length of each support cable $PA$ and $PB$.", r"$24\text{ m}$",
        r"$PA = \sqrt{26^2 - 10^2} = \sqrt{676 - 100} = \sqrt{576} = 24\text{ m}$. By Theorem 10.2, $PB = PA = 24\text{ m}$.",
        "Find the total area of quadrilateral $OAPB$.", r"$240\text{ m}^2$",
        r"Area $= 2 \times \text{ar}(\triangle OAP) = 2 \times \frac{1}{2} \times 10 \times 24 = 240\text{ m}^2$.",
        "Tangent to a Circle", "Easy"
    ))
    items.append(case_q(
        "Concentric Track Barrier", "Circles",
        "A circular racing arena has two concentric rings of radii $13\text{ m}$ and $5\text{ m}$. A straight safety barrier $AB$ is a chord of the outer ring that touches the inner ring at point $M$.",
        "What is the angle $\angle OMA$?", r"$90^\circ$",
        r"Since $AB$ is tangent to the inner circle at $M$, $OM \perp AB$.",
        "Find the length of $AM$.", r"$12\text{ m}$",
        r"$AM = \sqrt{OA^2 - OM^2} = \sqrt{13^2 - 5^2} = 12\text{ m}$.",
        "Find the total length of the barrier $AB$, and the area of $\triangle OAB$.", r"$AB = 24\text{ m}$, Area $= 60\text{ m}^2$",
        r"Since the perpendicular from the centre bisects the chord, $AB = 2(12) = 24\text{ m}$. Area of $\triangle OAB = \frac{1}{2} \times 24 \times 5 = 60\text{ m}^2$.",
        "Tangent to a Circle", "Easy"
    ))
    items.append(case_q(
        "Triangular Garden with Inscribed Fountain", "Circles",
        "A triangular garden $ABC$ circumscribes a circular fountain. The sides of the garden are $AB = 10\text{ m}$, $BC = 12\text{ m}$, and $CA = 8\text{ m}$, touching the fountain at $P, Q, R$ on $AB, BC, CA$ respectively.",
        "State the relationship between $AP$ and $AR$.", r"$AP = AR$ (tangents from external point $A$ are equal)",
        r"Lengths of tangents drawn from an external point to a circle are equal.",
        "Find the sum $AP + BQ + CR$.", r"$15\text{ m}$",
        r"Perimeter $= 2(AP + BQ + CR) = 10 + 12 + 8 = 30\text{ m} \implies AP + BQ + CR = 15\text{ m}$.",
        "Find the individual lengths $AP, BQ,$ and $CR$.", r"$AP = 3\text{ m}, BQ = 7\text{ m}, CR = 5\text{ m}$",
        r"$AP = 15 - BC = 15 - 12 = 3\text{ m}$; $BQ = 15 - CA = 15 - 8 = 7\text{ m}$; $CR = 15 - AB = 15 - 10 = 5\text{ m}$.",
        "Number of Tangents from a Point", "Medium"
    ))
    items.append(case_q(
        "Bicycle Sprocket Chain", "Circles",
        "A circular gear of radius $6\text{ cm}$ has centre $O$. Two tangent chain segments $PA$ and $PB$ meet at a tensioner pulley $P$ at an angle $\angle APB = 60^\circ$.",
        "Find $\angle AOB$.", r"$120^\circ$",
        r"$\angle AOB = 180^\circ - \angle APB = 180^\circ - 60^\circ = 120^\circ$.",
        "Find $\angle APO$ and the distance $OP$.", r"$\angle APO = 30^\circ$, $OP = 12\text{ cm}$",
        r"Since $\triangle OAP \cong \triangle OBP$, $\angle APO = 30^\circ$. $\sin 30^\circ = \frac{6}{OP} \implies OP = 12\text{ cm}$.",
        "Find the length of each tangent $PA$ and the perimeter of $\triangle PAB$.", r"$PA = 6\sqrt{3}\text{ cm}$; Perimeter $= 18\sqrt{3}\text{ cm}$",
        r"$PA = \sqrt{12^2 - 6^2} = 6\sqrt{3}\text{ cm}$. Since $PA = PB$ and $\angle APB = 60^\circ$, $\triangle PAB$ is equilateral, so perimeter $= 3(6\sqrt{3}) = 18\sqrt{3}\text{ cm}$.",
        "Number of Tangents from a Point", "Medium"
    ))
    items.append(case_q(
        "Quadrilateral Frame Around a Pipe", "Circles",
        "A circular pipe is tightly fitted inside a quadrilateral metal frame $ABCD$, touching sides $AB, BC, CD, DA$ at $P, Q, R, S$. It is measured that $AB = 9\text{ cm}$, $BC = 11\text{ cm}$, and $CD = 7\text{ cm}$.",
        "Write the tangent equality relations at vertices $A, B, C, D$.", r"$AP=AS, BP=BQ, CR=CQ, DR=DS$",
        r"Tangents from each external vertex to the circle are equal in length.",
        "What relationship holds between opposite sides of $ABCD$?", r"$AB + CD = AD + BC$",
        r"Adding the four tangent equalities gives $AB + CD = AD + BC$.",
        "Find the length of side $AD$, and if $\angle A = 90^\circ$ with $AP = 4\text{ cm}$, find the radius of the pipe.", r"$AD = 5\text{ cm}$; Radius $= 4\text{ cm}$",
        r"$9 + 7 = AD + 11 \implies AD = 5\text{ cm}$. If $\angle A = 90^\circ$, $OPAS$ is a square of side $r = AP = 4\text{ cm}$.",
        "Number of Tangents from a Point", "Easy"
    ))
    items.append(case_q(
        "Satellite Horizon Distance", "Circles",
        "A circle of radius $8\text{ cm}$ represents a cross-section of a globe with centre $O$. A point $T$ is $17\text{ cm}$ from $O$, and tangents $TP$ and $TQ$ are drawn. Another tangent $AB$ touches the circle at $E$ (where $OT$ meets the circle) and intersects $TP$ at $A$ and $TQ$ at $B$.",
        "Find the length of tangent $TP$.", r"$15\text{ cm}$",
        r"$TP = \sqrt{17^2 - 8^2} = \sqrt{289 - 64} = 15\text{ cm}$.",
        "Find the length $TE$.", r"$9\text{ cm}$",
        r"$TE = OT - OE = 17 - 8 = 9\text{ cm}$.",
        "Find the perimeter of $\triangle TAB$ and the length $AB$.", r"Perimeter $= 30\text{ cm}$; $AB = 9.6\text{ cm}$",
        r"Perimeter of $\triangle TAB = TP + TQ = 15 + 15 = 30\text{ cm}$. Let $AE = AP = x$: in right $\triangle AET$, $(15 - x)^2 = x^2 + 9^2 \implies 225 - 30x = 81 \implies 30x = 144 \implies x = 4.8\text{ cm}$, so $AB = 2(4.8) = 9.6\text{ cm}$.",
        "Number of Tangents from a Point", "Hard"
    ))
    items.append(case_q(
        "Parallel Roller Tangents", "Circles",
        "Two parallel rails $XY$ and $X'Y'$ touch a cylindrical roller of radius $7\text{ cm}$ at diametrically opposite points $P$ and $Q$. Another tangent $AB$ touches the roller at $C$, meeting $XY$ at $A$ and $X'Y'$ at $B$.",
        "What is the distance between the two parallel rails $XY$ and $X'Y'$?", r"$14\text{ cm}$",
        r"The distance between parallel tangents equals the diameter $= 2 \times 7 = 14\text{ cm}$.",
        "Find the measure of $\angle AOB$, where $O$ is the centre of the roller.", r"$90^\circ$",
        r"By congruence $\triangle OAP \cong \triangle OAC$ and $\triangle OBQ \cong \triangle OBC$, $\angle AOB = \frac{1}{2}(180^\circ) = 90^\circ$.",
        "If $AC = 4\text{ cm}$ and $BC = 12.25\text{ cm}$, find the length $AB$ and the area of $\triangle AOB$.", r"$AB = 16.25\text{ cm}$; Area $= 56.875\text{ cm}^2$",
        r"$AB = AC + BC = 4 + 12.25 = 16.25\text{ cm}$. Since $OC \perp AB$ and $OC = 7\text{ cm}$, Area of $\triangle AOB = \frac{1}{2} \times 16.25 \times 7 = 56.875\text{ cm}^2$.",
        "Number of Tangents from a Point", "Hard"
    ))
    items.append(case_q(
        "Chord and Tangent Angle", "Circles",
        "From an external point $P$, tangents $PA$ and $PB$ are drawn to a circle with centre $O$ such that $\angle PAB = 55^\circ$.",
        "Find $\angle PBA$ and $\angle APB$.", r"$\angle PBA = 55^\circ$, $\angle APB = 70^\circ$",
        r"Since $PA = PB$, $\angle PBA = \angle PAB = 55^\circ$, so $\angle APB = 180^\circ - 110^\circ = 70^\circ$.",
        "Find $\angle AOB$.", r"$110^\circ$",
        r"$\angle AOB = 180^\circ - \angle APB = 180^\circ - 70^\circ = 110^\circ$.",
        "Find $\angle OAB$, and verify that $\angle APB = 2\angle OAB$.", r"$\angle OAB = 35^\circ$; $2(35^\circ) = 70^\circ = \angle APB$",
        r"In isosceles $\triangle OAB$ ($OA = OB$), $\angle OAB = \frac{180^\circ - 110^\circ}{2} = 35^\circ$. Clearly $2\angle OAB = 70^\circ = \angle APB$.",
        "Number of Tangents from a Point", "Easy"
    ))

    # Chapter 11: Areas Related to Circles (8 Case Studies)
    items.append(case_q(
        "Lawn Sprinkler Coverage", "Areas Related to Circles",
        "A rotating lawn sprinkler sprays water up to a radius of $14\text{ m}$ over a sector of angle $90^\circ$. (Use $\pi = \frac{22}{7}$)",
        "Find the length of the outer curved arc of the watered sector.", r"$22\text{ m}$",
        r"$l = \frac{90}{360} \times 2 \times \frac{22}{7} \times 14 = 22\text{ m}$.",
        "Find the area of the lawn watered by the sprinkler.", r"$154\text{ m}^2$",
        r"Area $= \frac{1}{4} \times \frac{22}{7} \times 14^2 = 154\text{ m}^2$.",
        "If the sprinkler's range is increased to $21\text{ m}$ with the same $90^\circ$ angle, find the additional area watered.", r"$192.5\text{ m}^2$",
        r"New area $= \frac{1}{4} \times \frac{22}{7} \times 21^2 = \frac{11 \times 63}{2} = 346.5\text{ m}^2$. Additional area $= 346.5 - 154 = 192.5\text{ m}^2$.",
        "Areas of Sector and Segment", "Easy"
    ))
    items.append(case_q(
        "Circular Pizza Slice Geometry", "Areas Related to Circles",
        "A circular pizza of diameter $28\text{ cm}$ is cut into $8$ equal sectors. (Use $\pi = \frac{22}{7}$)",
        "What is the central angle of each pizza slice?", r"$45^\circ$",
        r"$\theta = \frac{360^\circ}{8} = 45^\circ$.",
        "Find the area of one pizza slice.", r"$77\text{ cm}^2$",
        r"$r = 14\text{ cm}$. Area $= \frac{1}{8} \times \frac{22}{7} \times 14^2 = \frac{616}{8} = 77\text{ cm}^2$.",
        "Find the perimeter of one pizza slice (two straight edges plus the crust arc).", r"$39\text{ cm}$",
        r"Arc length $= \frac{1}{8} \times 2 \times \frac{22}{7} \times 14 = 11\text{ cm}$. Perimeter $= 14 + 14 + 11 = 39\text{ cm}$.",
        "Areas of Sector and Segment", "Easy"
    ))
    items.append(case_q(
        "Windshield Wiper Sweep", "Areas Related to Circles",
        "A bus windshield has a single central wiper blade of length $42\text{ cm}$ attached at a pivot, sweeping through an angle of $120^\circ$. (Use $\pi = \frac{22}{7}$)",
        "Find the area of the glass swept by the wiper in one stroke.", r"$1848\text{ cm}^2$",
        r"Area $= \frac{120}{360} \times \frac{22}{7} \times 42^2 = \frac{1}{3} \times 22 \times 6 \times 42 = 1848\text{ cm}^2$.",
        "Find the distance travelled by the outer tip of the wiper blade in one stroke.", r"$88\text{ cm}$",
        r"Arc length $= \frac{1}{3} \times 2 \times \frac{22}{7} \times 42 = 88\text{ cm}$.",
        "If the inner $14\text{ cm}$ of the arm near the pivot has no rubber blade, find the actual area cleaned by the $28\text{ cm}$ rubber strip.", r"$1642.67\text{ cm}^2$ (or $\frac{4928}{3}\text{ cm}^2$)",
        r"Cleaned area $= \frac{1}{3} \times \frac{22}{7} \times (42^2 - 14^2) = \frac{22}{21}(1764 - 196) = \frac{22 \times 1568}{21} = \frac{4928}{3} \approx 1642.67\text{ cm}^2$.",
        "Areas of Sector and Segment", "Medium"
    ))
    items.append(case_q(
        "Stained Glass Window Segment", "Areas Related to Circles",
        "A circular stained glass window of radius $12\text{ cm}$ has a horizontal decorative chord $AB$ subtending an angle of $60^\circ$ at the centre $O$. (Use $\pi = 3.14, \sqrt{3} = 1.73$)",
        "Find the area of the sector $OAB$.", r"$75.36\text{ cm}^2$",
        r"Area of sector $= \frac{60}{360} \times 3.14 \times 144 = 75.36\text{ cm}^2$.",
        "Find the area of $\triangle OAB$.", r"$62.28\text{ cm}^2$",
        r"Since $OA = OB = 12$ and $\angle AOB = 60^\circ$, $\triangle OAB$ is equilateral: Area $= \frac{\sqrt{3}}{4}(12^2) = 36 \times 1.73 = 62.28\text{ cm}^2$.",
        "Find the area of the minor segment and the major segment.", r"Minor $= 13.08\text{ cm}^2$, Major $= 439.08\text{ cm}^2$",
        r"Minor segment $= 75.36 - 62.28 = 13.08\text{ cm}^2$. Circle area $= 3.14 \times 144 = 452.16\text{ cm}^2$, so major segment $= 452.16 - 13.08 = 439.08\text{ cm}^2$.",
        "Areas of Sector and Segment", "Medium"
    ))
    items.append(case_q(
        "Clock Pendulum and Hands", "Areas Related to Circles",
        "An antique wall clock has a minute hand of length $21\text{ cm}$ and a pendulum that swings through an angle of $30^\circ$ with an arc of $11\text{ cm}$. (Use $\pi = \frac{22}{7}$)",
        "Find the angle swept by the minute hand in $20$ minutes.", r"$120^\circ$",
        r"$20 \times 6^\circ = 120^\circ$.",
        "Find the area swept by the minute hand in $20$ minutes.", r"$462\text{ cm}^2$",
        r"Area $= \frac{120}{360} \times \frac{22}{7} \times 21^2 = \frac{1}{3} \times 22 \times 3 \times 21 = 462\text{ cm}^2$.",
        "Find the length of the pendulum and the area swept by it in one swing.", r"Length $= 21\text{ cm}$, Area $= 115.5\text{ cm}^2$",
        r"$\frac{30}{360} \times 2 \times \frac{22}{7} \times R = 11 \implies \frac{11}{21}R = 11 \implies R = 21\text{ cm}$. Area $= \frac{1}{2}lR = \frac{1}{2}(11)(21) = 115.5\text{ cm}^2$.",
        "Areas of Sector and Segment", "Medium"
    ))
    items.append(case_q(
        "Grazing Field Corners", "Areas Related to Circles",
        "A rectangular field of dimensions $30\text{ m} \times 20\text{ m}$ has a cow tied to a peg at one corner with a $7\text{ m}$ long rope. (Use $\pi = \frac{22}{7}$)",
        "What fraction of a full circle can the cow graze inside the rectangular field?", r"One-fourth ($90^\circ$ sector / quadrant)",
        r"Each corner of a rectangle is $90^\circ$, so the cow grazes a quadrant.",
        "Find the area the cow can graze.", r"$38.5\text{ m}^2$",
        r"Area $= \frac{1}{4} \times \frac{22}{7} \times 7^2 = 38.5\text{ m}^2$.",
        "If four cows are tied at all four corners with $7\text{ m}$ ropes, find the remaining un-grazed area of the field.", r"$446\text{ m}^2$",
        r"Total grazed by $4$ corners $= 4 \times 38.5 = 154\text{ m}^2$. Field area $= 30 \times 20 = 600\text{ m}^2$. Remaining area $= 600 - 154 = 446\text{ m}^2$.",
        "Areas of Sector and Segment", "Easy"
    ))
    items.append(case_q(
        "Bicycle Wheel Revolutions", "Areas Related to Circles",
        "A cyclist rides a bicycle whose wheels have a diameter of $70\text{ cm}$ at a uniform speed of $33\text{ km/h}$. (Use $\pi = \frac{22}{7}$)",
        "Find the circumference of each wheel in metres.", r"$2.2\text{ m}$",
        r"Diameter $= 0.7\text{ m}$, Circumference $= \frac{22}{7} \times 0.7 = 2.2\text{ m}$.",
        "How much distance does the bicycle cover in $1$ minute?", r"$550\text{ m}$",
        r"Speed $= 33\text{ km/h} = \frac{33000}{60} = 550\text{ m/min}$.",
        "How many complete revolutions does each wheel make in $2$ minutes, and through what total angle (in degrees) does a spoke turn in $1$ second?", r"$500$ revolutions in $2$ min; $1500^\circ$ in $1$ s",
        r"Distance in $2$ min $= 1100\text{ m}$. Revolutions $= \frac{1100}{2.2} = 500$. In $1$ s, revolutions $= \frac{500}{120} = \frac{25}{6}$, so angle $= \frac{25}{6} \times 360^\circ = 1500^\circ$.",
        "Areas of Sector and Segment", "Hard"
    ))
    items.append(case_q(
        "Archery Target Rings", "Areas Related to Circles",
        "An archery target has a central Gold circle of radius $10.5\text{ cm}$, surrounded by a Red ring of width $10.5\text{ cm}$, and a Blue ring of width $10.5\text{ cm}$. (Use $\pi = \frac{22}{7}$)",
        "Find the area of the Gold region.", r"$346.5\text{ cm}^2$",
        r"Area(Gold) $= \frac{22}{7} \times (10.5)^2 = 346.5\text{ cm}^2$.",
        "Find the area of the Red ring.", r"$1039.5\text{ cm}^2$",
        r"Outer radius of Red $= 21\text{ cm}$. Area(Gold+Red) $= \frac{22}{7} \times 21^2 = 1386\text{ cm}^2$. Area(Red) $= 1386 - 346.5 = 1039.5\text{ cm}^2$.",
        "Find the area of the Blue ring.", r"$1732.5\text{ cm}^2$",
        r"Outer radius of Blue $= 31.5\text{ cm}$. Area(Gold+Red+Blue) $= \frac{22}{7} \times (31.5)^2 = 3118.5\text{ cm}^2$. Area(Blue) $= 3118.5 - 1386 = 1732.5\text{ cm}^2$.",
        "Areas of Sector and Segment", "Medium"
    ))

    # Chapter 12: Surface Areas and Volumes (8 Case Studies)
    items.append(case_q(
        "Industrial Grain Silo", "Surface Areas and Volumes",
        "A grain storage silo consists of a cylindrical body of radius $7\text{ m}$ and height $10\text{ m}$, surmounted by a conical roof of height $24\text{ m}$ and the same radius. (Use $\pi = \frac{22}{7}$)",
        "Find the slant height of the conical roof.", r"$25\text{ m}$",
        r"$l = \sqrt{7^2 + 24^2} = \sqrt{49 + 576} = 25\text{ m}$.",
        "Find the total outer curved surface area of the silo (cylinder + cone).", r"$990\text{ m}^2$",
        r"Area $= 2\pi r h + \pi r l = \frac{22}{7} \times 7 \times (20 + 25) = 22 \times 45 = 990\text{ m}^2$.",
        "Find the total storage volume of the silo.", r"$2772\text{ m}^3$",
        r"Volume $= \pi r^2 h + \frac{1}{3}\pi r^2 H = \frac{22}{7} \times 49 \times (10 + 8) = 154 \times 18 = 2772\text{ m}^3$.",
        "Volume of Combination of Solids", "Medium"
    ))
    items.append(case_q(
        "Ice-Cream Cone Serving", "Surface Areas and Volumes",
        "An ice-cream vendor fills a right circular cone of radius $3.5\text{ cm}$ and height $12\text{ cm}$ up to the brim and tops it with a hemispherical scoop of the same radius. (Use $\pi = \frac{22}{7}$)",
        "Find the slant height of the conical wafer.", r"$12.5\text{ cm}$",
        r"$l = \sqrt{3.5^2 + 12^2} = \sqrt{12.25 + 144} = 12.5\text{ cm}$.",
        "Find the outer surface area of the wafer cone.", r"$137.5\text{ cm}^2$",
        r"CSA $= \pi r l = \frac{22}{7} \times 3.5 \times 12.5 = 11 \times 12.5 = 137.5\text{ cm}^2$.",
        "Find the total volume of ice-cream served in one cone.", r"$243.83\text{ cm}^3$ (or $\frac{731.5}{3}\text{ cm}^3$)",
        r"Volume $= \frac{1}{3}\pi r^2 h + \frac{2}{3}\pi r^3 = \frac{1}{3} \times \frac{22}{7} \times 12.25 \times (12 + 7) = \frac{38.5 \times 19}{3} = \frac{731.5}{3} \approx 243.83\text{ cm}^3$.",
        "Volume of Combination of Solids", "Easy"
    ))
    items.append(case_q(
        "Laboratory Water Tank", "Surface Areas and Volumes",
        "A metallic water tank is made in the shape of a cylinder of radius $3\text{ m}$ and length $7\text{ m}$ with two hemispherical ends. (Use $\pi = \frac{22}{7}$)",
        "Find the total length of the tank from tip to tip.", r"$13\text{ m}$",
        r"Total length $= 7 + 3 + 3 = 13\text{ m}$.",
        "Find the total outer surface area of the tank.", r"$245.14\text{ m}^2$ (or $\frac{1716}{7}\text{ m}^2$)",
        r"TSA $= 2\pi r h + 4\pi r^2 = 2 \times \frac{22}{7} \times 3 \times (7 + 6) = \frac{132 \times 13}{7} = \frac{1716}{7} \approx 245.14\text{ m}^2$.",
        "Find the capacity of the tank in litres ($1\text{ m}^3 = 1000\text{ L}$).", r"$311142.86\text{ litres}$",
        r"Volume $= \pi r^2 h + \frac{4}{3}\pi r^3 = \frac{22}{7} \times 9 \times (7 + 4) = \frac{198 \times 11}{7} = \frac{2178}{7} \approx 311.143\text{ m}^3 = 311142.86\text{ litres}$.",
        "Volume of Combination of Solids", "Medium"
    ))
    items.append(case_q(
        "Wooden Trophy Design", "Surface Areas and Volumes",
        "A trophy is carved from a solid cube of edge $14\text{ cm}$ by scooping out a hemispherical depression of maximum diameter from its top face. (Use $\pi = \frac{22}{7}$)",
        "What is the maximum radius of the hemispherical depression?", r"$7\text{ cm}$",
        r"Maximum diameter $= 14\text{ cm}$, so radius $r = 7\text{ cm}$.",
        "Find the total surface area of the remaining wooden trophy.", r"$1330\text{ cm}^2$",
        r"TSA $= 6a^2 - \pi r^2 + 2\pi r^2 = 6(14^2) + \frac{22}{7}(7^2) = 1176 + 154 = 1330\text{ cm}^2$.",
        "Find the volume of wood remaining in the trophy.", r"$2025.33\text{ cm}^3$ (or $\frac{6076}{3}\text{ cm}^3$)",
        r"Volume $= 14^3 - \frac{2}{3} \times \frac{22}{7} \times 7^3 = 2744 - \frac{2156}{3} = \frac{6076}{3} \approx 2025.33\text{ cm}^3$.",
        "Surface Area of Combination of Solids", "Medium"
    ))
    items.append(case_q(
        "Cylindrical Pillar with Conical Cap", "Surface Areas and Volumes",
        "A decorative gate pillar consists of a cylinder of radius $10\text{ cm}$ and height $40\text{ cm}$, with a conical cap of radius $10\text{ cm}$ and height $24\text{ cm}$ placed on top. (Use $\pi = 3.14$)",
        "Find the slant height of the conical cap.", r"$26\text{ cm}$",
        r"$l = \sqrt{10^2 + 24^2} = \sqrt{100 + 576} = 26\text{ cm}$.",
        "Find the total exposed surface area of the pillar (including its flat bottom base).", r"$3642.4\text{ cm}^2$",
        r"TSA $= 2\pi r h + \pi r^2 + \pi r l = 3.14 \times 10 \times (80 + 10 + 26) = 31.4 \times 116 = 3642.4\text{ cm}^2$.",
        "Find the total volume of the pillar.", r"$15072\text{ cm}^3$",
        r"Volume $= \pi r^2\left(h + \frac{H}{3}\right) = 3.14 \times 100 \times (40 + 8) = 314 \times 48 = 15072\text{ cm}^3$.",
        "Volume of Combination of Solids", "Easy"
    ))
    items.append(case_q(
        "Hollow Cylindrical Toy", "Surface Areas and Volumes",
        "A solid wooden cylinder has height $20\text{ cm}$ and radius $7\text{ cm}$. A hemispherical depression of radius $7\text{ cm}$ is scooped out from the top face, while the bottom remains a flat circular base. (Use $\pi = \frac{22}{7}$)",
        "Find the curved surface area of the cylinder.", r"$880\text{ cm}^2$",
        r"CSA $= 2 \times \frac{22}{7} \times 7 \times 20 = 880\text{ cm}^2$.",
        "Find the total surface area of the carved solid.", r"$1342\text{ cm}^2$",
        r"TSA $= 2\pi r h + \pi r^2 + 2\pi r^2 = 880 + 3 \times \frac{22}{7} \times 49 = 880 + 462 = 1342\text{ cm}^2$.",
        "Find the volume of the carved solid.", r"$2361.33\text{ cm}^3$ (or $\frac{7084}{3}\text{ cm}^3$)",
        r"Volume $= \pi r^2 h - \frac{2}{3}\pi r^3 = \frac{22}{7} \times 49 \times \left(20 - \frac{14}{3}\right) = 154 \times \frac{46}{3} = \frac{7084}{3} \approx 2361.33\text{ cm}^3$.",
        "Surface Area of Combination of Solids", "Medium"
    ))
    items.append(case_q(
        "Aquarium Marble Displacement", "Surface Areas and Volumes",
        "A cylindrical glass beaker of internal radius $6\text{ cm}$ contains water up to a height of $10\text{ cm}$. Some identical spherical glass marbles, each of radius $1.5\text{ cm}$, are dropped into the beaker until the water level rises by $2\text{ cm}$ without overflowing.",
        "Find the volume of water displaced (rise in water volume) in terms of $\pi$.", r"$72\pi\text{ cm}^3$",
        r"Displaced volume $= \pi r^2 \Delta h = \pi(6^2)(2) = 72\pi\text{ cm}^3$.",
        "Find the volume of one spherical marble in terms of $\pi$.", r"$4.5\pi\text{ cm}^3$",
        r"Volume of $1$ marble $= \frac{4}{3}\pi(1.5)^3 = \frac{4}{3}\pi\left(\frac{27}{8}\right) = 4.5\pi\text{ cm}^3$.",
        "How many marbles were dropped into the beaker?", r"$16$ marbles",
        r"Number of marbles $= \frac{72\pi}{4.5\pi} = 16$.",
        "Volume of Combination of Solids", "Medium"
    ))
    items.append(case_q(
        "Joined Cubes Packing Box", "Surface Areas and Volumes",
        "Four identical metal cubes, each of volume $125\text{ cm}^3$, are placed side by side in a single straight row to form a long cuboid.",
        "Find the edge length of each cube.", r"$5\text{ cm}$",
        r"$a = \sqrt[3]{125} = 5\text{ cm}$.",
        "State the dimensions (length, breadth, height) of the resulting cuboid.", r"$20\text{ cm} \times 5\text{ cm} \times 5\text{ cm}$",
        r"Length $= 4 \times 5 = 20\text{ cm}$, breadth $= 5\text{ cm}$, height $= 5\text{ cm}$.",
        "Find the total surface area of the resulting cuboid and compare it with the sum of surface areas of the $4$ separate cubes.", r"Cuboid TSA $= 450\text{ cm}^2$; Sum of 4 cubes $= 600\text{ cm}^2$ ($150\text{ cm}^2$ less)",
        r"Cuboid TSA $= 2(20 \times 5 + 5 \times 5 + 5 \times 20) = 2(100 + 25 + 100) = 450\text{ cm}^2$. Sum of $4$ cubes $= 4 \times 6(25) = 600\text{ cm}^2$.",
        "Surface Area of Combination of Solids", "Easy"
    ))

    # Chapter 13: Statistics (8 Case Studies)
    items.append(case_q(
        "Daily Commute Time Survey", "Statistics",
        "A school surveyed the daily commute time (in minutes) of $50$ students: $0\text{--}10: 6$, $10\text{--}20: 10$, $20\text{--}30: 16$, $30\text{--}40: 12$, $40\text{--}50: 6$.",
        "Identify the modal class and state its class mark.", r"Modal class $20\text{--}30$; Class mark $= 25$",
        r"Highest frequency is $16$ for $20\text{--}30$; class mark $= \frac{20+30}{2} = 25$.",
        "Find the mode of the commute times.", r"$26$ minutes",
        r"$\text{Mode} = 20 + \frac{16 - 10}{32 - 10 - 12} \times 10 = 20 + \frac{6}{10} \times 10 = 26$ minutes.",
        "Find the mean commute time of the $50$ students.", r"$25.4$ minutes",
        r"$\sum f_i x_i = 6(5) + 10(15) + 16(25) + 12(35) + 6(45) = 30 + 150 + 400 + 420 + 270 = 1270$. Mean $= \frac{1270}{50} = 25.4$ minutes.",
        "Mean and Mode of Grouped Data", "Easy"
    ))
    items.append(case_q(
        "Electricity Bill Distribution", "Statistics",
        "The monthly electricity consumption (in units) of $68$ households in a locality is recorded as: $65\text{--}85: 4$, $85\text{--}105: 5$, $105\text{--}125: 13$, $125\text{--}145: 20$, $145\text{--}165: 14$, $165\text{--}185: 8$, $185\text{--}205: 4$.",
        "Find the cumulative frequency just preceding the median class.", r"$22$",
        r"$N/2 = 34$. Cumulative frequencies: $4, 9, 22, 42, 56, 64, 68$. Median class is $125\text{--}145$, so preceding $cf = 22$.",
        "Find the median electricity consumption.", r"$137$ units",
        r"$\text{Median} = 125 + \frac{34 - 22}{20} \times 20 = 125 + 12 = 137$ units.",
        "Find the modal electricity consumption.", r"$135.77$ units",
        r"Modal class $125\text{--}145$: $\text{Mode} = 125 + \frac{20 - 13}{40 - 13 - 14} \times 20 = 125 + \frac{140}{13} = 135.77$ units.",
        "Mode and Median of Grouped Data", "Medium"
    ))
    items.append(case_q(
        "100-Metre Sprint Trials", "Statistics",
        "A sports coach recorded the sprint times (in seconds) of $40$ athletes: $10\text{--}12: 8$, $12\text{--}14: 14$, $14\text{--}16: 10$, $16\text{--}18: 5$, $18\text{--}20: 3$.",
        "Find the modal class and the median class.", r"Modal class $12\text{--}14$, Median class $12\text{--}14$",
        r"Highest frequency is $14$ ($12\text{--}14$). $N/2 = 20$, $cf$ reaches $22$ in $12\text{--}14$.",
        "Calculate the modal sprint time.", r"$13.2$ seconds",
        r"$\text{Mode} = 12 + \frac{14 - 8}{28 - 8 - 10} \times 2 = 12 + \frac{12}{10} = 13.2$ s.",
        "Calculate the median sprint time.", r"$13.71$ seconds",
        r"$\text{Median} = 12 + \frac{20 - 8}{14} \times 2 = 12 + \frac{24}{14} = 13.71$ s.",
        "Mode and Median of Grouped Data", "Easy"
    ))
    items.append(case_q(
        "Missing Frequency in Sales Data", "Statistics",
        "A retail store recorded daily sales (in ₹ thousands) over $50$ days, with mean daily sales equal to ₹$27.8$ thousand: $0\text{--}10: 5$, $10\text{--}20: 8$, $20\text{--}30: f$, $30\text{--}40: 12$, $40\text{--}50: 10$.",
        "Find the missing frequency $f$ using total frequency $50$.", r"$f = 15$",
        r"$5 + 8 + f + 12 + 10 = 50 \implies 35 + f = 50 \implies f = 15$.",
        "Verify that the mean of the completed table is indeed $27.8$.", r"$\frac{1390}{50} = 27.8$",
        r"$\sum f_i x_i = 5(5) + 8(15) + 15(25) + 12(35) + 10(45) = 25 + 120 + 375 + 420 + 450 = 1390$. Mean $= \frac{1390}{50} = 27.8$.",
        "Find the median and mode of this distribution.", r"Median $= 28$, Mode $= 27$",
        r"Median class $20\text{--}30$ ($N/2 = 25, cf = 13, f = 15$): $\text{Median} = 20 + \frac{12}{15} \times 10 = 28$. Modal class $20\text{--}30$: $\text{Mode} = 20 + \frac{15 - 8}{30 - 8 - 12} \times 10 = 27$.",
        "Mean, Median and Mode", "Medium"
    ))
    items.append(case_q(
        "Student Marks Cumulative Table", "Statistics",
        "In a mathematics test of $100$ marks, $50$ students scored as follows: Below $20: 4$, Below $40: 14$, Below $60: 32$, Below $80: 44$, Below $100: 50$.",
        "Convert the cumulative table into a simple grouped frequency distribution.", r"$0\text{--}20: 4$, $20\text{--}40: 10$, $40\text{--}60: 18$, $60\text{--}80: 12$, $80\text{--}100: 6$",
        r"Subtract consecutive cumulative frequencies to get $4, 10, 18, 12, 6$.",
        "Find the median marks.", r"$52.22$ marks",
        r"$N/2 = 25$, median class $40\text{--}60$ ($cf = 14, f = 18$): $\text{Median} = 40 + \frac{25 - 14}{18} \times 20 = 40 + 12.22 = 52.22$.",
        "Find the mean marks.", r"$52.4$ marks",
        r"$\sum f_i x_i = 4(10) + 10(30) + 18(50) + 12(70) + 6(90) = 40 + 300 + 900 + 840 + 540 = 2620$. Mean $= \frac{2620}{50} = 52.4$.",
        "Mean and Median of Grouped Data", "Medium"
    ))
    items.append(case_q(
        "Empirical Relationship Check", "Statistics",
        "For a city's daily temperature dataset over $30$ days, the mean temperature is $28.5^\circ\text{C}$ and the median temperature is $29.0^\circ\text{C}$.",
        "State the empirical relationship connecting Mean, Median, and Mode.", r"$\text{Mode} = 3\,\text{Median} - 2\,\text{Mean}$",
        r"For a moderately skewed distribution, $\text{Mode} = 3\,\text{Median} - 2\,\text{Mean}$.",
        "Estimate the modal temperature using the empirical formula.", r"$30.0^\circ\text{C}$",
        r"$\text{Mode} = 3(29.0) - 2(28.5) = 87.0 - 57.0 = 30.0^\circ\text{C}$.",
        "If each day's temperature reading was recorded $1.5^\circ\text{C}$ too low and we add $1.5^\circ\text{C}$ to every reading, find the corrected Mean, Median, and Mode.", r"Mean $= 30.0^\circ\text{C}$, Median $= 30.5^\circ\text{C}$, Mode $= 31.5^\circ\text{C}$",
        r"Adding a constant $1.5$ to every observation increases Mean, Median, and Mode each by $1.5$.",
        "Empirical Relationship", "Easy"
    ))
    items.append(case_q(
        "Plant Leaf Length Study", "Statistics",
        "A biology class measured the lengths (in $\text{mm}$) of $40$ leaves of a plant: $118\text{--}126: 3$, $127\text{--}135: 5$, $136\text{--}144: 9$, $145\text{--}153: 12$, $154\text{--}162: 5$, $163\text{--}171: 4$, $172\text{--}180: 2$.",
        "Why must the class intervals be converted to continuous form before finding the median?", r"Because the median formula assumes continuous class boundaries with no gaps.",
        r"There is a gap of $1\text{ mm}$ between upper and next lower limits; we adjust by $\pm 0.5\text{ mm}$.",
        "Write the continuous limits of the median class.", r"$144.5\text{--}153.5$",
        r"$N/2 = 20$. Cumulative frequencies are $3, 8, 17, 29, 34, 38, 40$, so median class is $144.5\text{--}153.5$.",
        "Calculate the median length of the leaves.", r"$146.75\text{ mm}$",
        r"$\text{Median} = 144.5 + \frac{20 - 17}{12} \times 9 = 144.5 + 2.25 = 146.75\text{ mm}$.",
        "Median of Grouped Data", "Medium"
    ))
    items.append(case_q(
        "Heartbeats Per Minute Audit", "Statistics",
        "Thirty patients were examined in a clinic and their resting heartbeats per minute were grouped as: $65\text{--}68: 2$, $68\text{--}71: 4$, $71\text{--}74: 3$, $74\text{--}77: 8$, $77\text{--}80: 7$, $80\text{--}83: 4$, $83\text{--}86: 2$.",
        "Choose a suitable assumed mean $a$ and state the class width $h$.", r"$a = 75.5$, $h = 3$",
        r"The middle class $74\text{--}77$ has class mark $75.5$, and $h = 3$.",
        "Calculate the mean heartbeats per minute.", r"$75.9$",
        r"$u_i = -3,-2,-1,0,1,2,3$. $\sum f_i u_i = -6 - 8 - 3 + 0 + 7 + 8 + 6 = 4$. Mean $= 75.5 + 3\left(\frac{4}{30}\right) = 75.5 + 0.4 = 75.9$.",
        "Find the modal heartbeats per minute.", r"$76.5$",
        r"Modal class $74\text{--}77$: $\text{Mode} = 74 + \frac{8 - 3}{16 - 3 - 7} \times 3 = 74 + \frac{15}{6} = 76.5$.",
        "Mean and Mode of Grouped Data", "Medium"
    ))

    # Chapter 14: Probability (8 Case Studies)
    items.append(case_q(
        "School Raffle Draw", "Probability",
        "A school carnival sells $200$ raffle tickets numbered $1$ to $200$. One winning ticket is drawn at random.",
        "What is the probability that the winning ticket bears a multiple of $10$?", r"$\frac{1}{10}$",
        r"Multiples of $10$ from $1$ to $200$ are $20$ in number, so $P = \frac{20}{200} = \frac{1}{10}$.",
        "What is the probability that the winning ticket bears a perfect cube number?", r"$\frac{1}{40}$",
        r"Perfect cubes $\le 200$: $1, 8, 27, 64, 125$ ($5$ numbers), so $P = \frac{5}{200} = \frac{1}{40}$.",
        "What is the probability that the winning ticket is a two-digit number divisible by $5$?", r"$\frac{9}{100}$",
        r"Two-digit multiples of $5$: $10, 15, \dots, 95$. Count $= \frac{95 - 10}{5} + 1 = 18$. $P = \frac{18}{200} = \frac{9}{100}$.",
        "Theoretical Probability", "Easy"
    ))
    items.append(case_q(
        "Board Game Double-Dice Roll", "Probability",
        "In a board game, players roll two standard six-sided dice simultaneously and add the two numbers shown.",
        "How many total equally likely outcomes are in the sample space?", r"$36$",
        r"$6 \times 6 = 36$ outcomes.",
        "Find the probability of rolling a doublet (same number on both dice).", r"$\frac{1}{6}$",
        r"Doublets: $(1,1),(2,2),(3,3),(4,4),(5,5),(6,6)$ ($6$ outcomes) $\implies \frac{6}{36} = \frac{1}{6}$.",
        "Find the probability of getting a sum that is (a) a multiple of $4$, and (b) less than $5$.", r"(a) $\frac{1}{4}$, (b) $\frac{1}{6}$",
        r"(a) Sums $4, 8, 12$: $3 + 5 + 1 = 9$ outcomes $\implies \frac{9}{36} = \frac{1}{4}$. (b) Sums $2, 3, 4$: $1 + 2 + 3 = 6$ outcomes $\implies \frac{6}{36} = \frac{1}{6}$.",
        "Dice Problems", "Easy"
    ))
    items.append(case_q(
        "Card Deck Magic Trick", "Probability",
        "A magician removes all $4$ aces and all $4$ kings from a standard deck of $52$ playing cards, shuffles the remaining cards, and asks a volunteer to pick one card at random.",
        "How many cards remain in the deck?", r"$44$ cards",
        r"$52 - 8 = 44$ cards.",
        "What is the probability that the picked card is a face card?", r"$\frac{2}{11}$",
        r"Remaining face cards are $4$ queens and $4$ jacks ($8$ cards), so $P = \frac{8}{44} = \frac{2}{11}$.",
        "Find the probability that the picked card is (a) a red card, and (b) a black numbered card ($2$ to $10$).", r"(a) $\frac{1}{2}$, (b) $\frac{9}{22}$",
        r"(a) $4$ red cards were removed ($2$ red aces, $2$ red kings), leaving $22$ red cards $\implies \frac{22}{44} = \frac{1}{2}$. (b) Black numbered cards $= 18 \implies \frac{18}{44} = \frac{9}{22}$.",
        "Playing Cards", "Medium"
    ))
    items.append(case_q(
        "Coin Toss Tournament", "Probability",
        "In a school fair game, a player tosses $3$ fair coins simultaneously.",
        "Write all outcomes in the sample space.", r"$\{HHH, HHT, HTH, THH, HTT, THT, TTH, TTT\}$",
        r"There are $2^3 = 8$ equally likely outcomes.",
        "What is the probability of getting all tails?", r"$\frac{1}{8}$",
        r"Only $\{TTT\}$ is favourable, so $P = \frac{1}{8}$.",
        "A player wins a prize if they get at least $2$ heads, and gets a bonus if they get alternating heads and tails ($HTH$ or $THT$). Find both probabilities.", r"$P(\text{prize}) = \frac{1}{2}$, $P(\text{bonus}) = \frac{1}{4}$",
        r"At least $2$ heads: $\{HHH, HHT, HTH, THH\}$ ($4$) $\implies \frac{4}{8} = \frac{1}{2}$. Alternating: $\{HTH, THT\}$ ($2$) $\implies \frac{2}{8} = \frac{1}{4}$.",
        "Coin Problems", "Easy"
    ))
    items.append(case_q(
        "Quality Control Inspection", "Probability",
        "A factory carton holds $150$ LED bulbs, of which $120$ are defect-free, $18$ have minor cosmetic scratches, and $12$ do not light up at all.",
        "One bulb is tested at random. Find the probability that it does not light up.", r"$\frac{2}{25}$ (or $0.08$)",
        r"$P = \frac{12}{150} = \frac{2}{25} = 0.08$.",
        "Find the probability that the bulb is completely defect-free.", r"$\frac{4}{5}$ (or $0.8$)",
        r"$P = \frac{120}{150} = \frac{4}{5} = 0.8$.",
        "If a customer accepts any bulb that lights up (including minor scratches), what is the probability a randomly chosen bulb is accepted? If $5$ defect-free bulbs are removed first, find the new probability of picking a non-working bulb.", r"Accepted: $0.92$; New $P(\text{non-working}) = \frac{12}{145}$",
        r"Accepted bulbs $= 120 + 18 = 138 \implies \frac{138}{150} = 0.92$. After removing $5$ defect-free bulbs, $145$ remain with $12$ non-working, so $P = \frac{12}{145}$.",
        "Theoretical Probability", "Medium"
    ))
    items.append(case_q(
        "Colourful Marble Jar", "Probability",
        "A jar contains $36$ marbles, which are red, blue, or yellow. The probability of drawing a red marble is $\frac{1}{4}$, and the probability of drawing a blue marble is $\frac{4}{9}$.",
        "Find the number of red marbles and blue marbles in the jar.", r"$9$ red, $16$ blue",
        r"Red $= \frac{1}{4} \times 36 = 9$; Blue $= \frac{4}{9} \times 36 = 16$.",
        "Find the probability of drawing a yellow marble.", r"$\frac{11}{36}$",
        r"Yellow marbles $= 36 - (9 + 16) = 11$, so $P(\text{yellow}) = \frac{11}{36}$.",
        "How many more yellow marbles must be added to the jar so that the probability of drawing a yellow marble becomes $\frac{1}{2}$?", r"$14$ yellow marbles",
        r"Let $x$ yellow marbles be added: $\frac{11 + x}{36 + x} = \frac{1}{2} \implies 22 + 2x = 36 + x \implies x = 14$.",
        "Theoretical Probability", "Hard"
    ))
    items.append(case_q(
        "Spinning Wheel Carnival", "Probability",
        "A carnival spinning wheel has $16$ equal sectors numbered $1$ to $16$. Sectors $1$ to $6$ are painted Green, $7$ to $12$ are Blue, and $13$ to $16$ are Gold.",
        "Find the probability that the pointer lands on a Gold sector.", r"$\frac{1}{4}$",
        r"Gold sectors $= 4$, so $P = \frac{4}{16} = \frac{1}{4}$.",
        "Find the probability that the pointer lands on a prime-numbered sector.", r"$\frac{3}{8}$",
        r"Primes from $1$ to $16$: $2, 3, 5, 7, 11, 13$ ($6$) $\implies P = \frac{6}{16} = \frac{3}{8}$.",
        "Find the probability that the pointer lands on a Blue sector bearing an even number.", r"$\frac{3}{16}$",
        r"Blue sectors are $\{7, 8, 9, 10, 11, 12\}$; even ones are $\{8, 10, 12\}$ ($3$). $P = \frac{3}{16}$.",
        "Theoretical Probability", "Easy"
    ))
    items.append(case_q(
        "Calendar Birthday Problem", "Probability",
        "An office HR team checks the calendar for the upcoming year $2028$ (which is a leap year) and also compares it with $2027$ (a non-leap year).",
        "How many weeks and extra days are there in $2027$ and in $2028$?", r"$2027$: $52$ weeks $+ 1$ day; $2028$: $52$ weeks $+ 2$ days",
        r"$365 = 52 \times 7 + 1$; $366 = 52 \times 7 + 2$.",
        "What is the probability that $2027$ has $53$ Fridays?", r"$\frac{1}{7}$",
        r"The $1$ extra day can be any of the $7$ days of the week, so $P = \frac{1}{7}$.",
        "What is the probability that the leap year $2028$ has (a) $53$ Fridays, and (b) $53$ Fridays and $53$ Saturdays?", r"(a) $\frac{2}{7}$, (b) $\frac{1}{7}$",
        r"The $7$ possible consecutive pairs of extra days are (Sun,Mon), (Mon,Tue), (Tue,Wed), (Wed,Thu), (Thu,Fri), (Fri,Sat), (Sat,Sun). Friday appears in $2$ pairs $\implies \frac{2}{7}$; both Friday and Saturday appear in $1$ pair (Fri,Sat) $\implies \frac{1}{7}$.",
        "Calendar Problems", "Medium"
    ))

    return items

if __name__ == "__main__":
    cs2 = get_case_studies_part2()
    print("Case Studies Part 2 count:", len(cs2))
