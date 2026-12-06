from math_bank.math_helpers import ar, subj_q

def get_ars():
    items = []
    # Chapter 1: Real Numbers (4 ARs)
    items.append(ar(
        r"The product of two consecutive positive integers is always divisible by $2$.",
        r"Among any two consecutive positive integers, one is always even and the other is odd.",
        "Real Numbers", 0,
        r"Any two consecutive integers can be written as $n$ and $n+1$. One of them is divisible by $2$, so their product $n(n+1)$ is always even and divisible by $2$. Both A and R are true and R explains A.",
        "Fundamental Theorem of Arithmetic", "Easy"
    ))
    items.append(ar(
        r"For any two positive integers $a$ and $b$, $\text{HCF}(a,b) \times \text{LCM}(a,b) = a \times b$.",
        r"If the HCF of two numbers is $15$ and their product is $1800$, then their LCM is $120$.",
        "Real Numbers", 1,
        r"Both statements are true: the identity $\text{HCF}(a,b) \times \text{LCM}(a,b) = a \times b$ holds for all positive integers $a, b$, and $\frac{1800}{15} = 120$. However, R is a numerical example rather than the reason why the general theorem holds.",
        "HCF and LCM", "Easy"
    ))
    items.append(ar(
        r"The number $4^n$ can end with the digit $0$ for some natural number $n$.",
        r"A positive integer ends with the digit $0$ if and only if its prime factorisation contains both $2$ and $5$.",
        "Real Numbers", 3,
        r"Since $4^n = (2^2)^n = 2^{2n}$, its only prime factor is $2$ and it never contains $5$. Thus $4^n$ can never end with $0$ (A is false). Reason R is true.",
        "Fundamental Theorem of Arithmetic", "Medium"
    ))
    items.append(ar(
        r"$\sqrt{3} + \sqrt{5}$ is an irrational number.",
        r"The sum of two irrational numbers is always an irrational number.",
        "Real Numbers", 2,
        r"$\sqrt{3}+\sqrt{5}$ is irrational, so A is true. However, the sum of two irrational numbers need not be irrational; for example, $(2+\sqrt{3}) + (2-\sqrt{3}) = 4$, which is rational. So R is false.",
        "Irrational Numbers", "Medium"
    ))

    # Chapter 2: Polynomials (4 ARs)
    items.append(ar(
        r"The quadratic polynomial $x^2 + 5x + 6$ has two distinct real zeroes.",
        r"If the discriminant $D = b^2 - 4ac > 0$, then $ax^2 + bx + c$ has two distinct real zeroes.",
        "Polynomials", 0,
        r"For $x^2 + 5x + 6$, $D = 5^2 - 4(1)(6) = 1 > 0$, so it has two distinct real zeroes ($-2$ and $-3$). Both A and R are true and R explains A.",
        "Zeroes of a Polynomial", "Easy"
    ))
    items.append(ar(
        r"A quadratic polynomial having zeroes $-4$ and $7$ is $x^2 - 3x - 28$.",
        r"A quadratic polynomial with sum of zeroes $S$ and product of zeroes $P$ is given by $k(x^2 + Sx + P)$ for $k \neq 0$.",
        "Polynomials", 2,
        r"Sum $= -4+7 = 3$, product $= -28$, so $x^2 - 3x - 28$ has zeroes $-4$ and $7$ (A is true). The correct formula is $k(x^2 - Sx + P)$, not $k(x^2 + Sx + P)$ (R is false).",
        "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(ar(
        r"If one zero of the quadratic polynomial $2x^2 - 5x + k$ is the reciprocal of the other, then $k = 2$.",
        r"The product of the zeroes of $ax^2 + bx + c$ ($a \neq 0$) is $\frac{c}{a}$.",
        "Polynomials", 0,
        r"If $\alpha$ and $\frac{1}{\alpha}$ are the zeroes, their product is $1 = \frac{k}{2} \implies k = 2$. Both A and R are true and R explains A.",
        "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(ar(
        r"The graph of $y = x^2 + 4$ intersects the $x$-axis at two points.",
        r"The number of real zeroes of a polynomial $p(x)$ equals the number of points where the graph of $y = p(x)$ intersects the $x$-axis.",
        "Polynomials", 3,
        r"Since $x^2 + 4 \ge 4 > 0$ for all real $x$, its graph never meets the $x$-axis (A is false). Reason R is true.",
        "Geometrical Meaning of Zeroes", "Easy"
    ))

    # Chapter 3: Pair of Linear Equations in Two Variables (3 ARs)
    items.append(ar(
        r"The pair of linear equations $3x + 2y = 5$ and $6x + 4y = 10$ has infinitely many solutions.",
        r"For a pair $a_1x + b_1y = c_1$ and $a_2x + b_2y = c_2$, if $\frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2}$, the lines are coincident.",
        "Pair of Linear Equations in Two Variables", 0,
        r"Here $\frac{3}{6} = \frac{2}{4} = \frac{5}{10} = \frac{1}{2}$, so the lines are coincident and have infinitely many solutions. Both A and R are true and R explains A.",
        "Graphical Method and Consistency", "Easy"
    ))
    items.append(ar(
        r"The lines represented by $2x - 3y = 7$ and $4x - 6y = 9$ intersect at a unique point.",
        r"Parallel lines represent an inconsistent pair of linear equations with no solution.",
        "Pair of Linear Equations in Two Variables", 3,
        r"Here $\frac{2}{4} = \frac{-3}{-6} = \frac{1}{2} \neq \frac{7}{9}$, so the lines are parallel and never intersect (A is false). R is true.",
        "Graphical Method and Consistency", "Easy"
    ))
    items.append(ar(
        r"The pair of equations $x = 5$ and $y = -2$ has a unique solution $(5, -2)$.",
        r"The lines $x = a$ and $y = b$ are perpendicular to each other and intersect at $(a, b)$.",
        "Pair of Linear Equations in Two Variables", 0,
        r"$x = 5$ is parallel to the $y$-axis and $y = -2$ is parallel to the $x$-axis, so they are perpendicular and intersect uniquely at $(5, -2)$. Both A and R are true and R explains A.",
        "Graphical Method and Consistency", "Easy"
    ))

    # Chapter 4: Quadratic Equations (3 ARs)
    items.append(ar(
        r"The equation $(x - 2)^2 + 1 = 2x - 3$ is a quadratic equation.",
        r"Any equation of the form $ax^2 + bx + c = 0$ where $a, b, c \in \mathbb{R}$ and $a \neq 0$ is a quadratic equation.",
        "Quadratic Equations", 0,
        r"Expanding gives $x^2 - 4x + 5 = 2x - 3 \implies x^2 - 6x + 8 = 0$, which has $a = 1 \neq 0$. Both A and R are true and R explains A.",
        "Standard Form of Quadratic Equations", "Easy"
    ))
    items.append(ar(
        r"The quadratic equation $3x^2 - 6x + 3 = 0$ has two equal real roots.",
        r"A quadratic equation $ax^2 + bx + c = 0$ has two equal real roots if and only if $b^2 - 4ac = 0$.",
        "Quadratic Equations", 0,
        r"Discriminant $D = (-6)^2 - 4(3)(3) = 36 - 36 = 0$, so the roots are real and equal. Both A and R are true and R explains A.",
        "Nature of Roots", "Easy"
    ))
    items.append(ar(
        r"If $x = 2$ is a root of $kx^2 - 7x + 6 = 0$, then $k = 2$.",
        r"A real number $\alpha$ is a root of $ax^2 + bx + c = 0$ if $a\alpha^2 + b\alpha + c = 0$.",
        "Quadratic Equations", 0,
        r"Substituting $x = 2$: $4k - 14 + 6 = 0 \implies 4k = 8 \implies k = 2$. Both A and R are true and R explains A.",
        "Solution by Factorisation", "Medium"
    ))

    # Chapter 5: Arithmetic Progressions (4 ARs)
    items.append(ar(
        r"The sequence $5, 5, 5, 5, \dots$ is an arithmetic progression.",
        r"In an AP, the common difference $d$ can be positive, negative, or zero.",
        "Arithmetic Progressions", 0,
        r"Here $a_{n+1} - a_n = 0$ for all $n$, so $d = 0$ is constant and the sequence is an AP. Both A and R are true and R explains A.",
        "Introduction to AP", "Easy"
    ))
    items.append(ar(
        r"The $10^{\text{th}}$ term of the AP $2, 7, 12, \dots$ is $47$.",
        r"The $n^{\text{th}}$ term of an AP with first term $a$ and common difference $d$ is $a_n = a + nd$.",
        "Arithmetic Progressions", 2,
        r"$a_{10} = 2 + (10-1)(5) = 47$, so A is true. However, the formula is $a_n = a + (n-1)d$, not $a + nd$, so R is false.",
        "nth Term of an AP", "Easy"
    ))
    items.append(ar(
        r"If the $n^{\text{th}}$ term of an AP is $3n + 4$, then its common difference is $3$.",
        r"If $a_n = An + B$ is linear in $n$, then the sequence is an AP with common difference $A$.",
        "Arithmetic Progressions", 0,
        r"$a_{n+1} - a_n = [3(n+1)+4] - (3n+4) = 3$. Both A and R are true and R explains A.",
        "nth Term of an AP", "Medium"
    ))
    items.append(ar(
        r"The sum of the first $20$ natural numbers is $210$.",
        r"The sum of the first $n$ positive integers is $\frac{n(n+1)}{2}$.",
        "Arithmetic Progressions", 0,
        r"Using $S_n = \frac{n(n+1)}{2}$, $S_{20} = \frac{20 \times 21}{2} = 210$. Both A and R are true and R explains A.",
        "Sum of First n Terms", "Easy"
    ))

    # Chapter 6: Triangles (4 ARs)
    items.append(ar(
        r"All congruent triangles are similar, but all similar triangles need not be congruent.",
        r"Two triangles are similar if their corresponding angles are equal and their corresponding sides are in the same ratio.",
        "Triangles", 0,
        r"Congruent triangles have equal corresponding angles and equal corresponding sides (ratio $1:1$), hence they are always similar; similar triangles can have any positive scale factor, so they need not be congruent. Both A and R are true and R explains A.",
        "Similarity of Triangles", "Easy"
    ))
    items.append(ar(
        r"In $\triangle ABC$, if $DE \parallel BC$ with $D$ on $AB$ and $E$ on $AC$, then $\frac{AD}{DB} = \frac{AE}{EC}$.",
        r"By Basic Proportionality Theorem, a line drawn parallel to one side of a triangle intersecting the other two sides divides them in the same ratio.",
        "Triangles", 0,
        r"This is the direct statement of Thales's Theorem (BPT). Both A and R are true and R explains A.",
        "Basic Proportionality Theorem", "Easy"
    ))
    items.append(ar(
        r"If $\triangle ABC \sim \triangle PQR$ with $\angle A = 50^\circ$ and $\angle B = 60^\circ$, then $\angle R = 70^\circ$.",
        r"If two triangles are similar, their corresponding angles are equal.",
        "Triangles", 0,
        r"In $\triangle ABC$, $\angle C = 180^\circ - (50^\circ + 60^\circ) = 70^\circ$. Since $\triangle ABC \sim \triangle PQR$, $\angle R = \angle C = 70^\circ$. Both A and R are true and R explains A.",
        "Criteria for Similarity", "Easy"
    ))
    items.append(ar(
        r"If in $\triangle ABC$ and $\triangle DEF$, $\frac{AB}{DE} = \frac{BC}{FD}$, then they will be similar when $\angle B = \angle E$.",
        r"By SAS similarity criterion, two triangles are similar if one angle of one triangle is equal to one angle of the other and the sides including these angles are proportional.",
        "Triangles", 3,
        r"For $\frac{AB}{DE} = \frac{BC}{FD}$, the included angle between $AB$ and $BC$ is $\angle B$, whereas between $DE$ and $FD$ it is $\angle D$ (not $\angle E$). Thus A is false while R is true.",
        "Criteria for Similarity", "Medium"
    ))

    # Chapter 7: Coordinate Geometry (4 ARs)
    items.append(ar(
        r"The distance of the point $P(-6, 8)$ from the origin is $10$ units.",
        r"The distance of a point $(x, y)$ from the origin $(0, 0)$ is $\sqrt{x^2 + y^2}$.",
        "Coordinate Geometry", 0,
        r"$\sqrt{(-6)^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10$ units. Both A and R are true and R explains A.",
        "Distance Formula", "Easy"
    ))
    items.append(ar(
        r"The midpoint of the line segment joining $A(4, -5)$ and $B(-2, 9)$ is $(1, 2)$.",
        r"The midpoint of $(x_1, y_1)$ and $(x_2, y_2)$ is $\left(\frac{x_1+x_2}{2}, \frac{y_1+y_2}{2}\right)$.",
        "Coordinate Geometry", 0,
        r"Midpoint $= \left(\frac{4+(-2)}{2}, \frac{-5+9}{2}\right) = (1, 2)$. Both A and R are true and R explains A.",
        "Section Formula", "Easy"
    ))
    items.append(ar(
        r"The point $(0, 7)$ lies on the $x$-axis.",
        r"Every point on the $y$-axis has its abscissa ($x$-coordinate) equal to $0$.",
        "Coordinate Geometry", 3,
        r"Since the $x$-coordinate of $(0, 7)$ is $0$ and $y$-coordinate is $7 \neq 0$, it lies on the $y$-axis, not the $x$-axis (A is false). R is true.",
        "Cartesian Coordinates", "Easy"
    ))
    items.append(ar(
        r"The points $A(1, 2)$, $B(4, 2)$, and $C(1, 6)$ form a right-angled triangle.",
        r"$AB = 3$ units, $AC = 4$ units, and $BC = 5$ units satisfy $AB^2 + AC^2 = BC^2$.",
        "Coordinate Geometry", 0,
        r"$AB = |4-1| = 3$, $AC = |6-2| = 4$, $BC = \sqrt{(4-1)^2 + (2-6)^2} = 5$. Since $3^2 + 4^2 = 5^2$, $\triangle ABC$ is right-angled at $A$. Both A and R are true and R explains A.",
        "Distance Formula", "Medium"
    ))

    # Chapter 8: Introduction to Trigonometry (3 ARs)
    items.append(ar(
        r"For an acute angle $\theta$, $\sin\theta = \frac{4}{3}$ is not possible.",
        r"For any acute angle $\theta$, the hypotenuse is the longest side of a right-angled triangle, so $0 < \sin\theta < 1$.",
        "Introduction to Trigonometry", 0,
        r"Since $\sin\theta = \frac{\text{Opposite}}{\text{Hypotenuse}} < 1$ for acute $\theta$, $\sin\theta = \frac{4}{3} > 1$ is impossible. Both A and R are true and R explains A.",
        "Trigonometric Ratios", "Easy"
    ))
    items.append(ar(
        r"The value of $\sin^2 30^\circ + \cos^2 30^\circ$ is $1$.",
        r"For any angle $\theta$, $\sec^2\theta - \tan^2\theta = 1$.",
        "Introduction to Trigonometry", 1,
        r"$\sin^2 30^\circ + \cos^2 30^\circ = \frac{1}{4} + \frac{3}{4} = 1$ (by $\sin^2\theta + \cos^2\theta = 1$). R is also a true identity, but it is a different identity and does not explain A.",
        "Trigonometric Identities", "Easy"
    ))
    items.append(ar(
        r"As $\theta$ increases from $0^\circ$ to $90^\circ$, $\cos\theta$ decreases from $1$ to $0$.",
        r"$\cos 0^\circ = 1$, $\cos 45^\circ = \frac{1}{\sqrt{2}}$, and $\cos 90^\circ = 0$.",
        "Introduction to Trigonometry", 0,
        r"Both A and R are true, and the standard values in R directly illustrate the decreasing behaviour stated in A.",
        "Trigonometric Ratios of Specific Angles", "Easy"
    ))

    # Chapter 9: Some Applications of Trigonometry (3 ARs)
    items.append(ar(
        r"If the shadow of a vertical pole is equal to its height, then the angle of elevation of the Sun is $45^\circ$.",
        r"$\tan 45^\circ = 1$.",
        "Some Applications of Trigonometry", 0,
        r"$\tan\theta = \frac{\text{Height}}{\text{Shadow}} = 1 \implies \theta = 45^\circ$. Both A and R are true and R explains A.",
        "Heights and Distances", "Easy"
    ))
    items.append(ar(
        r"As an observer moves closer to the foot of a vertical tower, the angle of elevation of its top decreases.",
        r"For a fixed height $h$, $\tan\theta = \frac{h}{d}$ increases as horizontal distance $d$ decreases.",
        "Some Applications of Trigonometry", 3,
        r"As $d$ decreases, $\tan\theta$ increases and hence $\theta$ increases (A is false). Reason R is true.",
        "Heights and Distances", "Medium"
    ))
    items.append(ar(
        r"The angle of elevation of an object from a point $A$ is equal to the angle of depression of $A$ from the object.",
        r"Alternate interior angles formed by a transversal intersecting two parallel horizontal lines are equal.",
        "Some Applications of Trigonometry", 0,
        r"The horizontal line at the observer and the horizontal line at the object are parallel, with the line of sight as transversal, making the angle of elevation and angle of depression alternate interior angles. Both A and R are true and R explains A.",
        "Heights and Distances", "Easy"
    ))

    # Chapter 10: Circles (3 ARs)
    items.append(ar(
        r"The tangent at any point of a circle is perpendicular to the radius through the point of contact.",
        r"The length of two tangents drawn from an external point to a circle are equal.",
        "Circles", 1,
        r"Both A (Theorem 10.1) and R (Theorem 10.2) are true theorems about tangents to a circle, but R does not explain A.",
        "Tangent to a Circle", "Easy"
    ))
    items.append(ar(
        r"From an external point $P$, if $PA$ and $PB$ are tangents to a circle with centre $O$ such that $\angle APB = 70^\circ$, then $\angle AOB = 110^\circ$.",
        r"In a cyclic or tangent-radius quadrilateral $OAPB$, $\angle OAP = \angle OBP = 90^\circ$, so $\angle AOB + \angle APB = 180^\circ$.",
        "Circles", 0,
        r"Since $\angle OAP = \angle OBP = 90^\circ$, $\angle AOB = 180^\circ - 70^\circ = 110^\circ$. Both A and R are true and R explains A.",
        "Number of Tangents from a Point", "Easy"
    ))
    items.append(ar(
        r"A circle can have infinitely many parallel tangents.",
        r"A circle can have at most two parallel tangents at the endpoints of a diameter.",
        "Circles", 3,
        r"For any given direction, a circle has at most two parallel tangents (at opposite ends of a diameter perpendicular to the tangents), so A is false and R is true.",
        "Tangent to a Circle", "Medium"
    ))

    # Chapter 11: Areas Related to Circles (3 ARs)
    items.append(ar(
        r"The area of a sector of a circle of radius $r$ and central angle $\theta$ is $\frac{\theta}{360^\circ}\pi r^2$.",
        r"The length of an arc of a sector of radius $r$ and angle $\theta$ is $\frac{\theta}{360^\circ} \cdot 2\pi r$.",
        "Areas Related to Circles", 1,
        r"Both A and R are true standard formulas, though R gives arc length rather than deriving sector area.",
        "Areas of Sector and Segment", "Easy"
    ))
    items.append(ar(
        r"In a circle of radius $7\text{{ cm}}$, the area of a quadrant is $38.5\text{{ cm}}^2$.",
        r"A quadrant corresponds to a central angle of $90^\circ$, so its area is $\frac{1}{4}\pi r^2$.",
        "Areas Related to Circles", 0,
        r"$\frac{1}{4} \times \frac{22}{7} \times 7 \times 7 = \frac{77}{2} = 38.5\text{{ cm}}^2$. Both A and R are true and R explains A.",
        "Areas of Sector and Segment", "Easy"
    ))
    items.append(ar(
        r"The minute hand of a clock sweeps an angle of $6^\circ$ in $1$ minute.",
        r"A minute hand completes one full revolution of $360^\circ$ in $60$ minutes.",
        "Areas Related to Circles", 0,
        r"Angle swept in $1$ minute $= \frac{360^\circ}{60} = 6^\circ$. Both A and R are true and R explains A.",
        "Areas of Sector and Segment", "Easy"
    ))

    # Chapter 12: Surface Areas and Volumes (3 ARs)
    items.append(ar(
        r"If two identical cubes each of edge $4\text{{ cm}}$ are joined end to end, the total surface area of the resulting cuboid is $160\text{{ cm}}^2$.",
        r"When two cubes are joined end to end, two faces are hidden, leaving $10$ square faces exposed.",
        "Surface Areas and Volumes", 0,
        r"Area of one face $= 4^2 = 16\text{{ cm}}^2$. Total surface area of $10$ exposed faces $= 10 \times 16 = 160\text{{ cm}}^2$. Both A and R are true and R explains A.",
        "Surface Area of Combination of Solids", "Medium"
    ))
    items.append(ar(
        r"If a cylinder and a cone have the same radius and same height, the volume of the cylinder is three times the volume of the cone.",
        r"$V_{\text{cylinder}} = \pi r^2 h$ and $V_{\text{cone}} = \frac{1}{3}\pi r^2 h$.",
        "Surface Areas and Volumes", 0,
        r"Directly from the formulas, $\frac{V_{\text{cylinder}}}{V_{\text{cone}}} = 3$. Both A and R are true and R explains A.",
        "Volume of Combination of Solids", "Easy"
    ))
    items.append(ar(
        r"The total surface area of a solid hemisphere of radius $r$ is $2\pi r^2$.",
        r"A solid hemisphere has a curved surface of area $2\pi r^2$ and a flat circular base of area $\pi r^2$.",
        "Surface Areas and Volumes", 3,
        r"Total surface area of a solid hemisphere is $2\pi r^2 + \pi r^2 = 3\pi r^2$, not $2\pi r^2$. Thus A is false and R is true.",
        "Surface Area of Combination of Solids", "Easy"
    ))

    # Chapter 13: Statistics (3 ARs)
    items.append(ar(
        r"For a moderately skewed distribution, $\text{Mode} = 3\,\text{Median} - 2\,\text{Mean}$.",
        r"If the Mean is $20$ and Median is $22$, then the Mode is $26$.",
        "Statistics", 1,
        r"Both A and R are true ($3(22) - 2(20) = 66 - 40 = 26$), and R is an application of the empirical relation in A rather than its proof.",
        "Empirical Relationship", "Easy"
    ))
    items.append(ar(
        r"The class mark of the class interval $15\text{--}25$ is $20$.",
        r"Class mark of an interval is given by $\frac{\text{Upper class limit} + \text{Lower class limit}}{2}$.",
        "Statistics", 0,
        r"$\frac{15+25}{2} = 20$. Both A and R are true and R explains A.",
        "Mean of Grouped Data", "Easy"
    ))
    items.append(ar(
        r"To find the median of grouped data, the class intervals must be continuous.",
        r"If class intervals are inclusive (discontinuous), we convert them to continuous form by subtracting $0.5$ from lower limits and adding $0.5$ to upper limits.",
        "Statistics", 0,
        r"Both A and R are true, and R explains how continuous class boundaries are ensured for the median formula.",
        "Median of Grouped Data", "Medium"
    ))

    # Chapter 14: Probability (4 ARs)
    items.append(ar(
        r"The probability of getting a number greater than $6$ on a single throw of a fair die is $0$.",
        r"The probability of an impossible event is $0$.",
        "Probability", 0,
        r"A standard die has outcomes $\{1, 2, 3, 4, 5, 6\}$, so getting a number $> 6$ is an impossible event with probability $0$. Both A and R are true and R explains A.",
        "Theoretical Probability", "Easy"
    ))
    items.append(ar(
        r"If $P(E) = 0.37$, then $P(\text{not } E) = 0.63$.",
        r"For any event $E$, $P(E) + P(\overline{E}) = 1$.",
        "Probability", 0,
        r"$P(\overline{E}) = 1 - 0.37 = 0.63$. Both A and R are true and R explains A.",
        "Complementary Events", "Easy"
    ))
    items.append(ar(
        r"The probability of an event can be $1.05$.",
        r"For any event $E$, $0 \le P(E) \le 1$.",
        "Probability", 3,
        r"Probability can never exceed $1$, so $1.05$ is impossible (A is false). Reason R is true.",
        "Theoretical Probability", "Easy"
    ))
    items.append(ar(
        r"In a single toss of two coins, the probability of getting at least one head is $\frac{3}{4}$.",
        r"The sample space is $\{HH, HT, TH, TT\}$ and three outcomes have at least one head.",
        "Probability", 0,
        r"Favourable outcomes $\{HH, HT, TH\}$ out of $4$ equally likely outcomes give $\frac{3}{4}$. Both A and R are true and R explains A.",
        "Theoretical Probability", "Easy"
    ))
    return items


def get_vsas():
    items = []
    # Chapter 1: Real Numbers (12 VSAs)
    items.append(subj_q(
        r"Find the HCF and LCM of $96$ and $404$ by the prime factorisation method.",
        "Real Numbers", r"$\text{HCF} = 4$, $\text{LCM} = 9696$",
        r"$96 = 2^5 \times 3$ and $404 = 2^2 \times 101$. Hence $\text{HCF}(96, 404) = 2^2 = 4$. Now $\text{LCM}(96, 404) = \frac{96 \times 404}{4} = 96 \times 101 = 9696$.",
        "1M for prime factorisation & HCF; 1M for LCM.", "Fundamental Theorem of Arithmetic", "Easy"
    ))
    items.append(subj_q(
        r"Explain why $7 \times 11 \times 13 + 13$ is a composite number.",
        "Real Numbers", r"Composite because it has factors other than $1$ and itself (specifically $13$ and $78$).",
        r"$7 \times 11 \times 13 + 13 = 13(7 \times 11 + 1) = 13 \times 78 = 13 \times 2 \times 3 \times 13$. Since it has more than two factors, it is a composite number.",
        "1M for factoring out 13; 1M for concluding composite with reason.", "Fundamental Theorem of Arithmetic", "Easy"
    ))
    items.append(subj_q(
        r"Check whether $6^n$ can end with the digit $0$ for any natural number $n$.",
        "Real Numbers", r"No, $6^n$ cannot end with $0$.",
        r"$6^n = (2 \times 3)^n = 2^n \times 3^n$. For a number to end with $0$, its prime factorisation must contain both $2$ and $5$. By uniqueness of prime factorisation, $5$ does not occur in $6^n$. Hence $6^n$ never ends with $0$.",
        "1M for prime factorisation $2^n \times 3^n$; 1M for uniqueness/absence of 5.", "Fundamental Theorem of Arithmetic", "Easy"
    ))
    items.append(subj_q(
        r"Two positive integers $a$ and $b$ are written as $a = x^3 y^2$ and $b = x y^3$, where $x, y$ are prime numbers. Find $\text{HCF}(a, b)$ and $\text{LCM}(a, b)$.",
        "Real Numbers", r"$\text{HCF} = xy^2$, $\text{LCM} = x^3y^3$",
        r"$\text{HCF}(a, b)$ takes the smallest powers of common primes: $x^1 y^2 = xy^2$. $\text{LCM}(a, b)$ takes the greatest powers of all primes: $x^3 y^3$.",
        "1M for HCF; 1M for LCM.", "HCF and LCM", "Easy"
    ))
    items.append(subj_q(
        r"Three alarm clocks ring at intervals of $12$, $15$, and $18$ minutes respectively. If they ring together at $8:00\text{ AM}$, at what time will they next ring together?",
        "Real Numbers", r"$11:00\text{ AM}$",
        r"$\text{LCM}(12, 15, 18)$: $12 = 2^2 \times 3$, $15 = 3 \times 5$, $18 = 2 \times 3^2$. $\text{LCM} = 2^2 \times 3^2 \times 5 = 180$ minutes $= 3$ hours. Adding $3$ hours to $8:00\text{ AM}$ gives $11:00\text{ AM}$.",
        "1M for finding LCM = 180 min; 1M for converting to 11:00 AM.", "HCF and LCM", "Medium"
    ))
    items.append(subj_q(
        r"Given that $\text{HCF}(306, 657) = 9$, find $\text{LCM}(306, 657)$.",
        "Real Numbers", r"$22338$",
        r"$\text{LCM}(306, 657) = \frac{306 \times 657}{9} = 34 \times 657 = 22338$.",
        "1M for formula; 1M for correct calculation.", "HCF and LCM", "Easy"
    ))
    items.append(subj_q(
        r"Show that $5 - \sqrt{3}$ is irrational, given that $\sqrt{3}$ is irrational.",
        "Real Numbers", r"Proof by contradiction.",
        r"Assume $5 - \sqrt{3} = r$ is rational. Then $\sqrt{3} = 5 - r$. Since $5$ and $r$ are rational, $5 - r$ is rational, which implies $\sqrt{3}$ is rational—contradicting that $\sqrt{3}$ is irrational. Hence $5 - \sqrt{3}$ is irrational.",
        "1M for contradiction setup; 1M for isolating $\sqrt{3}$ and concluding.", "Irrational Numbers", "Medium"
    ))
    items.append(subj_q(
        r"Prove that $3\sqrt{2}$ is irrational, given that $\sqrt{2}$ is irrational.",
        "Real Numbers", r"Proof by contradiction.",
        r"Assume $3\sqrt{2} = \frac{a}{b}$ with integers $a, b$ ($b \neq 0$). Then $\sqrt{2} = \frac{a}{3b}$, which is rational since $a$ and $3b$ are integers ($3b \neq 0$). This contradicts the irrationality of $\sqrt{2}$. Thus $3\sqrt{2}$ is irrational.",
        "1M for assumption; 1M for contradiction.", "Irrational Numbers", "Easy"
    ))
    items.append(subj_q(
        r"Find the largest number which divides $70$ and $125$, leaving remainders $5$ and $8$ respectively.",
        "Real Numbers", r"$13$",
        r"The required number divides $70 - 5 = 65$ and $125 - 8 = 117$ exactly. $65 = 5 \times 13$ and $117 = 3^2 \times 13$. Hence $\text{HCF}(65, 117) = 13$.",
        "1M for subtracting remainders; 1M for HCF = 13.", "HCF and LCM", "Medium"
    ))
    items.append(subj_q(
        r"If the LCM of two numbers is $14$ times their HCF and the sum of LCM and HCF is $600$, find the other number if one number is $280$.",
        "Real Numbers", r"$80$",
        r"Let $\text{HCF} = h$. Then $\text{LCM} = 14h$. Given $h + 14h = 600 \implies 15h = 600 \implies h = 40$, so $\text{LCM} = 560$. Using $a \times b = \text{HCF} \times \text{LCM}$, $280 \times b = 40 \times 560 \implies b = 80$.",
        "1M for HCF = 40, LCM = 560; 1M for second number = 80.", "HCF and LCM", "Hard"
    ))
    items.append(subj_q(
        r"Write the prime factorisation of $3825$ in exponential form.",
        "Real Numbers", r"$3^2 \times 5^2 \times 17$",
        r"$3825 = 3 \times 1275 = 3^2 \times 425 = 3^2 \times 5 \times 85 = 3^2 \times 5^2 \times 17$.",
        "1M for factor tree/division; 1M for exponential form.", "Fundamental Theorem of Arithmetic", "Easy"
    ))
    items.append(subj_q(
        r"Find the smallest number which when increased by $17$ is exactly divisible by both $520$ and $468$.",
        "Real Numbers", r"$4663$",
        r"$520 = 2^3 \times 5 \times 13$ and $468 = 2^2 \times 3^2 \times 13$. $\text{LCM}(520, 468) = 2^3 \times 3^2 \times 5 \times 13 = 4680$. Required number $= 4680 - 17 = 4663$.",
        "1M for LCM = 4680; 1M for subtracting 17 to get 4663.", "HCF and LCM", "Medium"
    ))

    # Chapter 2: Polynomials (12 VSAs)
    items.append(subj_q(
        r"Find the zeroes of the quadratic polynomial $6x^2 - 3 - 7x$ and verify the relationship between the zeroes and the coefficients.",
        "Polynomials", r"Zeroes: $\frac{3}{2}, -\frac{1}{3}$",
        r"$6x^2 - 7x - 3 = (2x - 3)(3x + 1) = 0 \implies x = \frac{3}{2}, -\frac{1}{3}$. Sum $= \frac{3}{2} - \frac{1}{3} = \frac{7}{6} = -\frac{-7}{6}$; Product $= \frac{3}{2} \times (-\frac{1}{3}) = -\frac{1}{2} = \frac{-3}{6}$.",
        "1M for zeroes; 1M for verification.", "Relationship between Zeroes and Coefficients", "Easy"
    ))
    items.append(subj_q(
        r"Find a quadratic polynomial whose sum and product of zeroes are $\sqrt{2}$ and $\frac{1}{3}$ respectively.",
        "Polynomials", r"$3x^2 - 3\sqrt{2}x + 1$",
        r"$p(x) = k\left(x^2 - \sqrt{2}x + \frac{1}{3}\right)$. Taking $k = 3$ gives $3x^2 - 3\sqrt{2}x + 1$.",
        "1M for formula; 1M for polynomial.", "Relationship between Zeroes and Coefficients", "Easy"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of $p(x) = x^2 - 5x + 6$, find the value of $\alpha^2 + \beta^2$.",
        "Polynomials", r"$13$",
        r"$\alpha + \beta = 5$ and $\alpha\beta = 6$. Thus $\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = 25 - 12 = 13$.",
        "1M for sum and product; 1M for $\alpha^2 + \beta^2 = 13$.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"If one zero of $(k^2 + 9)x^2 + 13x + 6k$ is the reciprocal of the other, find the value of $k$.",
        "Polynomials", r"$k = 3$",
        r"Product of zeroes $= \frac{6k}{k^2 + 9} = 1 \implies k^2 - 6k + 9 = 0 \implies (k - 3)^2 = 0 \implies k = 3$.",
        "1M for setting product = 1; 1M for $k = 3$.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"Find the zeroes of $4u^2 + 8u$ and verify the relationship between zeroes and coefficients.",
        "Polynomials", r"Zeroes: $0, -2$",
        r"$4u(u + 2) = 0 \implies u = 0, -2$. Sum $= 0 + (-2) = -2 = -\frac{8}{4}$; Product $= 0 \times (-2) = 0 = \frac{0}{4}$.",
        "1M for zeroes; 1M for verification.", "Relationship between Zeroes and Coefficients", "Easy"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of $2x^2 + 5x + k$ satisfying $\alpha^2 + \beta^2 + \alpha\beta = \frac{21}{4}$, find $k$.",
        "Polynomials", r"$k = 2$",
        r"$\alpha + \beta = -\frac{5}{2}$ and $\alpha\beta = \frac{k}{2}$. $\alpha^2 + \beta^2 + \alpha\beta = (\alpha + \beta)^2 - \alpha\beta = \frac{25}{4} - \frac{k}{2} = \frac{21}{4} \implies \frac{k}{2} = 1 \implies k = 2$.",
        "1M for identity; 1M for $k = 2$.", "Relationship between Zeroes and Coefficients", "Hard"
    ))
    items.append(subj_q(
        r"Find a quadratic polynomial whose zeroes are $3 + \sqrt{5}$ and $3 - \sqrt{5}$.",
        "Polynomials", r"$x^2 - 6x + 4$",
        r"Sum $S = (3+\sqrt{5}) + (3-\sqrt{5}) = 6$. Product $P = 3^2 - (\sqrt{5})^2 = 9 - 5 = 4$. Polynomial is $x^2 - 6x + 4$.",
        "1M for sum and product; 1M for polynomial.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"If $\alpha, \beta$ are zeroes of $x^2 - x - 6$, form a quadratic polynomial whose zeroes are $2\alpha$ and $2\beta$.",
        "Polynomials", r"$x^2 - 2x - 24$",
        r"$\alpha + \beta = 1$, $\alpha\beta = -6$. New sum $= 2(\alpha + \beta) = 2$; new product $= 4\alpha\beta = -24$. Polynomial: $x^2 - 2x - 24$.",
        "1M for new sum and product; 1M for polynomial.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"Find the value of $m$ if $x^2 - (m + 1)x + m = 0$ has zeroes whose difference is $3$.",
        "Polynomials", r"$m = 4$ or $m = -2$",
        r"Here $\alpha + \beta = m + 1$ and $\alpha\beta = m$. $(\alpha - \beta)^2 = (\alpha + \beta)^2 - 4\alpha\beta = (m+1)^2 - 4m = (m-1)^2 = 9 \implies m - 1 = \pm 3 \implies m = 4$ or $m = -2$.",
        "1M for $(m-1)^2 = 9$; 1M for both values of $m$.", "Relationship between Zeroes and Coefficients", "Hard"
    ))
    items.append(subj_q(
        r"Find the zeroes of $t^2 - 15$ and verify the relationship between zeroes and coefficients.",
        "Polynomials", r"Zeroes: $\sqrt{15}, -\sqrt{15}$",
        r"$t^2 - 15 = (t - \sqrt{15})(t + \sqrt{15}) = 0 \implies t = \pm\sqrt{15}$. Sum $= 0 = -\frac{0}{1}$; Product $= -15 = \frac{-15}{1}$.",
        "1M for zeroes; 1M for verification.", "Zeroes of a Polynomial", "Easy"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of $3x^2 - 4x + 1$, find the value of $\frac{1}{\alpha} + \frac{1}{\beta}$.",
        "Polynomials", r"$4$",
        r"$\alpha + \beta = \frac{4}{3}$ and $\alpha\beta = \frac{1}{3}$. Then $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{4/3}{1/3} = 4$.",
        "1M for sum/product; 1M for value 4.", "Relationship between Zeroes and Coefficients", "Easy"
    ))
    items.append(subj_q(
        r"Find the value of $k$ such that $3x^2 + 2kx + x - k - 5$ has the sum of its zeroes equal to half of their product.",
        "Polynomials", r"$k = 1$",
        r"Rewrite as $3x^2 + (2k + 1)x - (k + 5)$. Sum $= -\frac{2k+1}{3}$, Product $= -\frac{k+5}{3}$. Given $-\frac{2k+1}{3} = \frac{1}{2}\left(-\frac{k+5}{3}\right) \implies 2(2k+1) = k+5 \implies 3k = 3 \implies k = 1$.",
        "1M for grouping coefficients; 1M for solving $k = 1$.", "Relationship between Zeroes and Coefficients", "Hard"
    ))

    # Chapter 3: Pair of Linear Equations in Two Variables (12 VSAs)
    items.append(subj_q(
        r"For what value of $k$ will the pair of equations $kx + 3y = k - 3$ and $12x + ky = k$ have infinitely many solutions?",
        "Pair of Linear Equations in Two Variables", r"$k = 6$",
        r"For infinitely many solutions, $\frac{k}{12} = \frac{3}{k} = \frac{k-3}{k}$. From $\frac{k}{12} = \frac{3}{k}$, $k^2 = 36 \implies k = \pm 6$. Checking $\frac{3}{k} = \frac{k-3}{k}$: for $k=6$, $\frac{3}{6} = \frac{3}{6}$ (holds); for $k=-6$, $-\frac{1}{2} \neq \frac{3}{2}$. Thus $k = 6$.",
        "1M for ratio condition; 1M for verifying $k = 6$.", "Graphical Method and Consistency", "Medium"
    ))
    items.append(subj_q(
        r"Solve the pair of linear equations by substitution: $x + y = 14$ and $x - y = 4$.",
        "Pair of Linear Equations in Two Variables", r"$x = 9, y = 5$",
        r"From $x - y = 4$, $x = y + 4$. Substituting into $x + y = 14$ gives $2y + 4 = 14 \implies y = 5$, and $x = 9$.",
        "1M for substitution; 1M for $(9, 5)$.", "Substitution Method", "Easy"
    ))
    items.append(subj_q(
        r"Solve by elimination: $3x + 4y = 10$ and $2x - 2y = 2$.",
        "Pair of Linear Equations in Two Variables", r"$x = 2, y = 1$",
        r"Multiply the second equation by $2$: $4x - 4y = 4$. Adding to $3x + 4y = 10$ gives $7x = 14 \implies x = 2$. Then $2(2) - 2y = 2 \implies y = 1$.",
        "1M for eliminating $y$; 1M for $x=2, y=1$.", "Elimination Method", "Easy"
    ))
    items.append(subj_q(
        r"Find the value of $p$ for which the lines $3x - y - 5 = 0$ and $6x - 2y - p = 0$ are parallel.",
        "Pair of Linear Equations in Two Variables", r"$p \neq 10$",
        r"For parallel lines, $\frac{3}{6} = \frac{-1}{-2} \neq \frac{-5}{-p}$, which gives $\frac{1}{2} \neq \frac{5}{p} \implies p \neq 10$.",
        "1M for parallel condition; 1M for $p \neq 10$.", "Graphical Method and Consistency", "Medium"
    ))
    items.append(subj_q(
        r"Solve for $x$ and $y$: $47x + 31y = 63$ and $31x + 47y = 15$.",
        "Pair of Linear Equations in Two Variables", r"$x = 2, y = -1$",
        r"Adding both equations: $78(x + y) = 78 \implies x + y = 1$. Subtracting: $16(x - y) = 48 \implies x - y = 3$. Solving gives $2x = 4 \implies x = 2$ and $y = -1$.",
        "1M for obtaining $x+y=1$ and $x-y=3$; 1M for $x=2, y=-1$.", "Elimination Method", "Medium"
    ))
    items.append(subj_q(
        r"The sum of two numbers is $35$ and their difference is $13$. Find the numbers.",
        "Pair of Linear Equations in Two Variables", r"$24$ and $11$",
        r"Let numbers be $x > y$. $x + y = 35$ and $x - y = 13$. Adding: $2x = 48 \implies x = 24$, so $y = 11$.",
        "1M for framing equations; 1M for $24, 11$.", "Word Problems", "Easy"
    ))
    items.append(subj_q(
        r"If $(2, 3)$ is a solution of $ax + by = 12$ and $bx + ay = 13$, find $a + b$.",
        "Pair of Linear Equations in Two Variables", r"$5$",
        r"Substituting $x=2, y=3$: $2a + 3b = 12$ and $2b + 3a = 13$. Adding both equations gives $5a + 5b = 25 \implies a + b = 5$.",
        "1M for substituting $(2,3)$; 1M for $a+b = 5$.", "Elimination Method", "Medium"
    ))
    items.append(subj_q(
        r"Find the coordinates of the point where the line $2x + 3y = 12$ meets the $x$-axis and $y$-axis.",
        "Pair of Linear Equations in Two Variables", r"$x$-axis at $(6, 0)$; $y$-axis at $(0, 4)$",
        r"On the $x$-axis, $y = 0 \implies 2x = 12 \implies x = 6$, point $(6, 0)$. On the $y$-axis, $x = 0 \implies 3y = 12 \implies y = 4$, point $(0, 4)$.",
        "1M for $(6,0)$; 1M for $(0,4)$.", "Graphical Method and Consistency", "Easy"
    ))
    items.append(subj_q(
        r"Half the perimeter of a rectangular garden, whose length is $4\text{{ m}}$ more than its width, is $36\text{{ m}}$. Find the dimensions of the garden.",
        "Pair of Linear Equations in Two Variables", r"Length $= 20\text{{ m}}$, Width $= 16\text{{ m}}$",
        r"Let length $= l$ and width $= w$. $l + w = 36$ and $l - w = 4$. Adding gives $2l = 40 \implies l = 20\text{{ m}}$, and $w = 16\text{{ m}}$.",
        "1M for equations; 1M for dimensions.", "Word Problems", "Easy"
    ))
    items.append(subj_q(
        r"For what value of $k$ does the system $x + 2y = 3$ and $5x + ky + 7 = 0$ have a unique solution?",
        "Pair of Linear Equations in Two Variables", r"$k \neq 10$",
        r"For a unique solution, $\frac{a_1}{a_2} \neq \frac{b_1}{b_2} \implies \frac{1}{5} \neq \frac{2}{k} \implies k \neq 10$.",
        "1M for ratio condition; 1M for $k \neq 10$.", "Graphical Method and Consistency", "Easy"
    ))
    items.append(subj_q(
        r"Solve: $\frac{x}{2} + \frac{2y}{3} = -1$ and $x - \frac{y}{3} = 3$.",
        "Pair of Linear Equations in Two Variables", r"$x = 2, y = -3$",
        r"Clearing denominators: $3x + 4y = -6$ and $3x - y = 9$. Subtracting the second from the first gives $5y = -15 \implies y = -3$, and $3x = 9 + (-3) = 6 \implies x = 2$.",
        "1M for simplifying equations; 1M for $x=2, y=-3$.", "Elimination Method", "Medium"
    ))
    items.append(subj_q(
        r"The larger of two supplementary angles exceeds the smaller by $18^\circ$. Find both angles.",
        "Pair of Linear Equations in Two Variables", r"$99^\circ$ and $81^\circ$",
        r"$x + y = 180^\circ$ and $x - y = 18^\circ$. Adding gives $2x = 198^\circ \implies x = 99^\circ$, so $y = 81^\circ$.",
        "1M for equations; 1M for $99^\circ, 81^\circ$.", "Word Problems", "Easy"
    ))

    # Chapter 4: Quadratic Equations (12 VSAs)
    items.append(subj_q(
        r"Find the roots of the quadratic equation $2x^2 - x + \frac{1}{8} = 0$ by factorisation.",
        "Quadratic Equations", r"$x = \frac{1}{4}, \frac{1}{4}$",
        r"Multiply by $8$: $16x^2 - 8x + 1 = 0 \implies (4x - 1)^2 = 0 \implies x = \frac{1}{4}, \frac{1}{4}$.",
        "1M for $(4x-1)^2 = 0$; 1M for both equal roots.", "Solution by Factorisation", "Easy"
    ))
    items.append(subj_q(
        r"Find the values of $k$ for which $2x^2 + kx + 3 = 0$ has two equal real roots.",
        "Quadratic Equations", r"$k = \pm 2\sqrt{6}$",
        r"For equal roots, $D = b^2 - 4ac = 0 \implies k^2 - 4(2)(3) = 0 \implies k^2 = 24 \implies k = \pm 2\sqrt{6}$.",
        "1M for $D = 0$; 1M for $k = \pm 2\sqrt{6}$.", "Nature of Roots", "Easy"
    ))
    items.append(subj_q(
        r"Find the roots of $\sqrt{2}x^2 + 7x + 5\sqrt{2} = 0$ by factorisation.",
        "Quadratic Equations", r"$x = -\sqrt{2}, -\frac{5}{\sqrt{2}}$",
        r"$\sqrt{2}x^2 + 2x + 5x + 5\sqrt{2} = 0 \implies \sqrt{2}x(x + \sqrt{2}) + 5(x + \sqrt{2}) = 0 \implies (\sqrt{2}x + 5)(x + \sqrt{2}) = 0 \implies x = -\frac{5}{\sqrt{2}}, -\sqrt{2}$.",
        "1M for splitting middle term; 1M for roots.", "Solution by Factorisation", "Medium"
    ))
    items.append(subj_q(
        r"Find the nature of roots of $3x^2 - 4\sqrt{3}x + 4 = 0$ and solve it if real roots exist.",
        "Quadratic Equations", r"Real and equal roots: $\frac{2}{\sqrt{3}}, \frac{2}{\sqrt{3}}$",
        r"$D = (-4\sqrt{3})^2 - 4(3)(4) = 48 - 48 = 0$, so roots are real and equal: $x = \frac{4\sqrt{3}}{2(3)} = \frac{2}{\sqrt{3}}$.",
        "1M for $D = 0$; 1M for roots.", "Nature of Roots", "Medium"
    ))
    items.append(subj_q(
        r"Find two consecutive positive integers, the sum of whose squares is $365$.",
        "Quadratic Equations", r"$13$ and $14$",
        r"Let integers be $x$ and $x+1$. $x^2 + (x+1)^2 = 365 \implies 2x^2 + 2x - 364 = 0 \implies x^2 + x - 182 = 0 \implies (x+14)(x-13) = 0$. Since $x > 0$, $x = 13$ and $x+1 = 14$.",
        "1M for quadratic equation; 1M for $13, 14$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"If $x = \frac{2}{3}$ and $x = -3$ are roots of $ax^2 + 7x + b = 0$, find $a$ and $b$.",
        "Quadratic Equations", r"$a = 3, b = -6$",
        r"Sum of roots $= \frac{2}{3} - 3 = -\frac{7}{3} = -\frac{7}{a} \implies a = 3$. Product $= \frac{2}{3}(-3) = -2 = \frac{b}{a} = \frac{b}{3} \implies b = -6$.",
        "1M for $a = 3$; 1M for $b = -6$.", "Solution by Factorisation", "Medium"
    ))
    items.append(subj_q(
        r"Find the value of $p$ for which $px(x - 2) + 6 = 0$ has two equal roots.",
        "Quadratic Equations", r"$p = 6$",
        r"Rewrite as $px^2 - 2px + 6 = 0$ ($p \neq 0$). $D = (-2p)^2 - 4(p)(6) = 4p^2 - 24p = 0 \implies 4p(p - 6) = 0$. Since $p \neq 0$, $p = 6$.",
        "1M for $4p^2 - 24p = 0$; 1M for rejecting $p=0$ and finding $p=6$.", "Nature of Roots", "Medium"
    ))
    items.append(subj_q(
        r"Solve for $x$: $\frac{1}{x} - \frac{1}{x - 2} = 3$ ($x \neq 0, 2$).",
        "Quadratic Equations", r"$x = \frac{3 \pm \sqrt{3}}{3}$",
        r"$\frac{x - 2 - x}{x(x - 2)} = 3 \implies -2 = 3x^2 - 6x \implies 3x^2 - 6x + 2 = 0$. Using quadratic formula, $x = \frac{6 \pm \sqrt{36 - 24}}{6} = \frac{6 \pm 2\sqrt{3}}{6} = \frac{3 \pm \sqrt{3}}{3}$.",
        "1M for reducing to $3x^2 - 6x + 2 = 0$; 1M for roots.", "Quadratic Formula", "Hard"
    ))
    items.append(subj_q(
        r"Check whether $(x + 1)^2 = 2(x - 3)$ is a quadratic equation.",
        "Quadratic Equations", r"Yes, it is a quadratic equation.",
        r"$x^2 + 2x + 1 = 2x - 6 \implies x^2 + 7 = 0$, which is of the form $ax^2 + bx + c = 0$ with $a = 1 \neq 0$. Hence it is a quadratic equation.",
        "1M for simplification to $x^2 + 7 = 0$; 1M for conclusion.", "Standard Form of Quadratic Equations", "Easy"
    ))
    items.append(subj_q(
        r"Find the roots of $100x^2 - 20x + 1 = 0$.",
        "Quadratic Equations", r"$x = \frac{1}{10}, \frac{1}{10}$",
        r"$(10x - 1)^2 = 0 \implies x = \frac{1}{10}, \frac{1}{10}$.",
        "1M for factorisation; 1M for equal roots.", "Solution by Factorisation", "Easy"
    ))
    items.append(subj_q(
        r"Find two numbers whose sum is $27$ and product is $182$.",
        "Quadratic Equations", r"$13$ and $14$",
        r"Let the numbers be $x$ and $27 - x$. $x(27 - x) = 182 \implies x^2 - 27x + 182 = 0 \implies (x - 13)(x - 14) = 0 \implies x = 13$ or $14$.",
        "1M for equation; 1M for $13, 14$.", "Word Problems", "Easy"
    ))
    items.append(subj_q(
        r"If the discriminant of $kx^2 - 2\sqrt{5}x + 4 = 0$ is $0$, find $k$.",
        "Quadratic Equations", r"$k = \frac{5}{4}$",
        r"$D = (-2\sqrt{5})^2 - 4(k)(4) = 20 - 16k = 0 \implies k = \frac{20}{16} = \frac{5}{4}$.",
        "1M for discriminant setup; 1M for $k = 5/4$.", "Nature of Roots", "Medium"
    ))

    # Chapter 5: Arithmetic Progressions (12 VSAs)
    items.append(subj_q(
        r"Which term of the AP $21, 18, 15, \dots$ is $-81$?",
        "Arithmetic Progressions", r"$35^{\text{th}}$ term",
        r"Here $a = 21$, $d = -3$. $a_n = 21 + (n - 1)(-3) = -81 \implies -3(n - 1) = -102 \implies n - 1 = 34 \implies n = 35$.",
        "1M for $a, d$ and formula; 1M for $n = 35$.", "nth Term of an AP", "Easy"
    ))
    items.append(subj_q(
        r"How many two-digit numbers are divisible by $3$?",
        "Arithmetic Progressions", r"$30$",
        r"Two-digit numbers divisible by $3$ are $12, 15, 18, \dots, 99$. $a = 12, d = 3, a_n = 99$. $12 + (n - 1)3 = 99 \implies 3(n - 1) = 87 \implies n = 30$.",
        "1M for AP $12, 15, \dots, 99$; 1M for $n = 30$.", "nth Term of an AP", "Easy"
    ))
    items.append(subj_q(
        r"Find the $11^{\text{th}}$ term from the last term of the AP $10, 7, 4, \dots, -62$.",
        "Arithmetic Progressions", r"$-32$",
        r"Reversing the AP: first term $l = -62$, common difference $= +3$. $11^{\text{th}}$ term from end $= -62 + (11 - 1)(3) = -62 + 30 = -32$.",
        "1M for formula from end; 1M for $-32$.", "nth Term of an AP", "Medium"
    ))
    items.append(subj_q(
        r"Find the sum of the first $22$ terms of the AP $8, 3, -2, \dots$.",
        "Arithmetic Progressions", r"$-979$",
        r"$a = 8, d = -5, n = 22$. $S_{22} = \frac{22}{2}[2(8) + (22 - 1)(-5)] = 11[16 - 105] = 11(-89) = -979$.",
        "1M for formula substitution; 1M for $-979$.", "Sum of First n Terms", "Easy"
    ))
    items.append(subj_q(
        r"Determine the AP whose $3^{\text{rd}}$ term is $5$ and the $7^{\text{th}}$ term is $9$.",
        "Arithmetic Progressions", r"$3, 4, 5, 6, \dots$",
        r"$a + 2d = 5$ and $a + 6d = 9$. Subtracting gives $4d = 4 \implies d = 1$, and $a = 3$. AP is $3, 4, 5, 6, \dots$.",
        "1M for $d = 1, a = 3$; 1M for AP.", "nth Term of an AP", "Easy"
    ))
    items.append(subj_q(
        r"If $2x, x + 10, 3x + 2$ are three consecutive terms of an AP, find the value of $x$.",
        "Arithmetic Progressions", r"$x = 6$",
        r"In an AP, $2(x + 10) = 2x + (3x + 2) \implies 2x + 20 = 5x + 2 \implies 3x = 18 \implies x = 6$.",
        "1M for $2b = a + c$; 1M for $x = 6$.", "Introduction to AP", "Medium"
    ))
    items.append(subj_q(
        r"Find the sum of the first $15$ multiples of $8$.",
        "Arithmetic Progressions", r"$960$",
        r"AP: $8, 16, 24, \dots$, $n = 15$. $S_{15} = \frac{15}{2}[2(8) + 14(8)] = \frac{15}{2} \times 128 = 15 \times 64 = 960$.",
        "1M for AP and $S_n$ setup; 1M for $960$.", "Sum of First n Terms", "Easy"
    ))
    items.append(subj_q(
        r"In an AP, if $d = -4$, $n = 7$, and $a_n = 4$, find $a$.",
        "Arithmetic Progressions", r"$28$",
        r"$a_7 = a + (7 - 1)(-4) = 4 \implies a - 24 = 4 \implies a = 28$.",
        "1M for formula; 1M for $a = 28$.", "nth Term of an AP", "Easy"
    ))
    items.append(subj_q(
        r"If the sum of the first $n$ terms of an AP is $S_n = 3n^2 + 5n$, find its $n^{\text{th}}$ term.",
        "Arithmetic Progressions", r"$6n + 2$",
        r"$a_n = S_n - S_{n-1} = (3n^2 + 5n) - [3(n-1)^2 + 5(n-1)] = 3(2n - 1) + 5 = 6n + 2$.",
        "1M for $a_n = S_n - S_{n-1}$; 1M for $6n + 2$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"Check whether $-150$ is a term of the AP $11, 8, 5, 2, \dots$.",
        "Arithmetic Progressions", r"No, $-150$ is not a term of this AP.",
        r"$11 + (n - 1)(-3) = -150 \implies -3(n - 1) = -161 \implies n = \frac{164}{3} = 54\frac{2}{3}$, which is not a positive integer. Hence $-150$ is not a term.",
        "1M for $n = 164/3$; 1M for concluding not a term.", "nth Term of an AP", "Easy"
    ))
    items.append(subj_q(
        r"Find the middle term of the AP $6, 13, 20, \dots, 216$.",
        "Arithmetic Progressions", r"$111$",
        r"$6 + (n - 1)7 = 216 \implies 7(n - 1) = 210 \implies n = 31$. The middle term is the $\frac{31+1}{2} = 16^{\text{th}}$ term: $a_{16} = 6 + 15(7) = 111$.",
        "1M for $n = 31$; 1M for $a_{16} = 111$.", "nth Term of an AP", "Medium"
    ))
    items.append(subj_q(
        r"In an AP, the $17^{\text{th}}$ term exceeds its $10^{\text{th}}$ term by $7$. Find the common difference.",
        "Arithmetic Progressions", r"$d = 1$",
        r"$a_{17} - a_{10} = 7 \implies (a + 16d) - (a + 9d) = 7 \implies 7d = 7 \implies d = 1$.",
        "1M for equation; 1M for $d = 1$.", "nth Term of an AP", "Easy"
    ))

    # Chapter 6: Triangles (12 VSAs)
    items.append(subj_q(
        r"In $\triangle ABC$, $DE \parallel BC$. If $AD = 1.5\text{{ cm}}$, $DB = 3\text{{ cm}}$, and $AE = 1\text{{ cm}}$, find $EC$.",
        "Triangles", r"$2\text{{ cm}}$",
        r"By BPT, $\frac{AD}{DB} = \frac{AE}{EC} \implies \frac{1.5}{3} = \frac{1}{EC} \implies \frac{1}{2} = \frac{1}{EC} \implies EC = 2\text{{ cm}}$.",
        "1M for BPT ratio; 1M for $EC = 2\text{{ cm}}$.", "Basic Proportionality Theorem", "Easy"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $D$ and $E$ are points on $AB$ and $AC$ respectively such that $AB = 5.6\text{{ cm}}$, $AD = 1.4\text{{ cm}}$, $AC = 7.2\text{{ cm}}$, and $AE = 1.8\text{{ cm}}$. Show that $DE \parallel BC$.",
        "Triangles", r"$DE \parallel BC$ by converse of BPT.",
        r"$\frac{AD}{AB} = \frac{1.4}{5.6} = \frac{1}{4}$ and $\frac{AE}{AC} = \frac{1.8}{7.2} = \frac{1}{4}$. Since $\frac{AD}{AB} = \frac{AE}{AC}$ (or $\frac{AD}{DB} = \frac{AE}{EC} = \frac{1}{3}$), by the converse of BPT, $DE \parallel BC$.",
        "1M for computing equal ratios; 1M for converse of BPT.", "Basic Proportionality Theorem", "Easy"
    ))
    items.append(subj_q(
        r"A vertical pole of length $6\text{{ m}}$ casts a shadow $4\text{{ m}}$ long on the ground and at the same time a tower casts a shadow $28\text{{ m}}$ long. Find the height of the tower.",
        "Triangles", r"$42\text{{ m}}$",
        r"By AA similarity of the two sun-ray triangles, $\frac{\text{Height of tower}}{6} = \frac{28}{4} = 7 \implies \text{Height} = 42\text{{ m}}$.",
        "1M for similarity/proportion; 1M for $42\text{{ m}}$.", "Similarity of Triangles", "Easy"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $DE \parallel BC$ with $AD = x$, $DB = x - 2$, $AE = x + 2$, and $EC = x - 1$. Find the value of $x$.",
        "Triangles", r"$x = 4$",
        r"By BPT, $\frac{x}{x - 2} = \frac{x + 2}{x - 1} \implies x(x - 1) = (x - 2)(x + 2) \implies x^2 - x = x^2 - 4 \implies x = 4$.",
        "1M for BPT equation; 1M for $x = 4$.", "Basic Proportionality Theorem", "Medium"
    ))
    items.append(subj_q(
        r"Diagonals $AC$ and $BD$ of a trapezium $ABCD$ with $AB \parallel DC$ intersect each other at $O$. Using similarity criterion, show that $\frac{OA}{OC} = \frac{OB}{OD}$.",
        "Triangles", r"Proof using AA similarity of $\triangle AOB$ and $\triangle COD$.",
        r"In $\triangle AOB$ and $\triangle COD$, $\angle OAB = \angle OCD$ and $\angle OBA = \angle ODC$ (alternate interior angles as $AB \parallel DC$). By AA similarity, $\triangle AOB \sim \triangle COD$, hence $\frac{OA}{OC} = \frac{OB}{OD}$.",
        "1M for AA similarity; 1M for ratio.", "Criteria for Similarity", "Medium"
    ))
    items.append(subj_q(
        r"If $\triangle ABC \sim \triangle DEF$ such that $AB = 5\text{{ cm}}$, $DE = 7.5\text{{ cm}}$, and the perimeter of $\triangle ABC$ is $18\text{{ cm}}$, find the perimeter of $\triangle DEF$.",
        "Triangles", r"$27\text{{ cm}}$",
        r"Ratio of perimeters equals ratio of corresponding sides: $\frac{\text{Perimeter}(\triangle DEF)}{18} = \frac{7.5}{5} = 1.5 \implies \text{Perimeter}(\triangle DEF) = 27\text{{ cm}}$.",
        "1M for perimeter ratio property; 1M for $27\text{{ cm}}$.", "Criteria for Similarity", "Medium"
    ))
    items.append(subj_q(
        r"In $\triangle PQR$, $S$ and $T$ are points on sides $PR$ and $QR$ such that $\angle P = \angle RTS$. Show that $\triangle RPQ \sim \triangle RTS$.",
        "Triangles", r"Proof by AA similarity.",
        r"In $\triangle RPQ$ and $\triangle RTS$, $\angle R = \angle R$ (common) and $\angle RPQ = \angle RTS$ (given). Therefore by AA similarity criterion, $\triangle RPQ \sim \triangle RTS$.",
        "1M for identifying two equal angles; 1M for AA similarity.", "Criteria for Similarity", "Easy"
    ))
    items.append(subj_q(
        r"If $\frac{QR}{QS} = \frac{QT}{PR}$ and $\angle 1 = \angle 2$ in $\triangle PQR$ where $T$ lies on $QP$ produced and $S$ on $QR$ (with $\angle 1 = \angle PQR$ and $\angle 2 = \angle PRQ$), show that $\triangle PQS \sim \triangle TQR$.",
        "Triangles", r"Proof by SAS similarity.",
        r"Since $\angle 1 = \angle 2$, $PQ = PR$ in $\triangle PQR$. Substituting $PR = PQ$ in $\frac{QR}{QS} = \frac{QT}{PR}$ gives $\frac{QR}{QS} = \frac{QT}{PQ}$ with $\angle Q$ common. By SAS similarity, $\triangle PQS \sim \triangle TQR$.",
        "1M for $PQ = PR$; 1M for SAS similarity.", "Criteria for Similarity", "Hard"
    ))
    items.append(subj_q(
        r"In the figure of $\triangle ABC$, $LM \parallel CB$ and $LN \parallel CD$. Prove that $\frac{AM}{AB} = \frac{AN}{AD}$.",
        "Triangles", r"Proof by applying BPT twice.",
        r"In $\triangle ABC$, $LM \parallel CB \implies \frac{AM}{AB} = \frac{AL}{AC}$. In $\triangle ADC$, $LN \parallel CD \implies \frac{AN}{AD} = \frac{AL}{AC}$. Equating both gives $\frac{AM}{AB} = \frac{AN}{AD}$.",
        "1M for each BPT application; 1M (total 2M) for equating.", "Basic Proportionality Theorem", "Medium"
    ))
    items.append(subj_q(
        r"Two triangles $\triangle ABC$ and $\triangle PQR$ are similar. If $BC = 8\text{{ cm}}$, $QR = 6\text{{ cm}}$, and $AC = 12\text{{ cm}}$, find $PR$.",
        "Triangles", r"$9\text{{ cm}}$",
        r"Since $\triangle ABC \sim \triangle PQR$, $\frac{BC}{QR} = \frac{AC}{PR} \implies \frac{8}{6} = \frac{12}{PR} \implies PR = \frac{12 \times 6}{8} = 9\text{{ cm}}$.",
        "1M for proportion; 1M for $9\text{{ cm}}$.", "Criteria for Similarity", "Easy"
    ))
    items.append(subj_q(
        r"If a line intersects sides $AB$ and $AC$ of $\triangle ABC$ at $D$ and $E$ respectively and is parallel to $BC$, prove that $\frac{AD}{AB} = \frac{AE}{AC}$.",
        "Triangles", r"Proof using BPT.",
        r"By BPT, $\frac{AD}{DB} = \frac{AE}{EC} \implies \frac{DB}{AD} = \frac{EC}{AE}$. Adding $1$ to both sides: $\frac{DB + AD}{AD} = \frac{EC + AE}{AE} \implies \frac{AB}{AD} = \frac{AC}{AE} \implies \frac{AD}{AB} = \frac{AE}{AC}$.",
        "1M for BPT; 1M for adding 1 and taking reciprocal.", "Basic Proportionality Theorem", "Medium"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $D$ is a point on $BC$ such that $\angle ADC = \angle BAC$. Show that $CA^2 = CB \cdot CD$.",
        "Triangles", r"Proof using AA similarity.",
        r"In $\triangle BAC$ and $\triangle ADC$, $\angle BAC = \angle ADC$ (given) and $\angle C = \angle C$ (common). By AA similarity, $\triangle BAC \sim \triangle ADC$. Hence $\frac{CA}{CD} = \frac{CB}{CA} \implies CA^2 = CB \cdot CD$.",
        "1M for AA similarity; 1M for cross-multiplying.", "Criteria for Similarity", "Medium"
    ))

    # Chapter 7: Coordinate Geometry (12 VSAs)
    items.append(subj_q(
        r"Find the distance between the points $(a, b)$ and $(-a, -b)$.",
        "Coordinate Geometry", r"$2\sqrt{a^2 + b^2}$",
        r"$d = \sqrt{(-a - a)^2 + (-b - b)^2} = \sqrt{4a^2 + 4b^2} = 2\sqrt{a^2 + b^2}$.",
        "1M for distance formula; 1M for simplified answer.", "Distance Formula", "Easy"
    ))
    items.append(subj_q(
        r"Find a point on the $x$-axis which is equidistant from $(2, -5)$ and $(-2, 9)$.",
        "Coordinate Geometry", r"$(-7, 0)$",
        r"Let the point be $(x, 0)$. Then $(x - 2)^2 + (0 + 5)^2 = (x + 2)^2 + (0 - 9)^2 \implies x^2 - 4x + 4 + 25 = x^2 + 4x + 4 + 81 \implies -8x = 56 \implies x = -7$. Point is $(-7, 0)$.",
        "1M for equating squared distances; 1M for $(-7, 0)$.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find the values of $y$ for which the distance between $P(2, -3)$ and $Q(10, y)$ is $10$ units.",
        "Coordinate Geometry", r"$y = 3$ or $y = -9$",
        r"$(10 - 2)^2 + (y + 3)^2 = 10^2 \implies 64 + (y + 3)^2 = 100 \implies (y + 3)^2 = 36 \implies y + 3 = \pm 6 \implies y = 3$ or $y = -9$.",
        "1M for $(y+3)^2 = 36$; 1M for both values.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find the coordinates of the point which divides the join of $(-1, 7)$ and $(4, -3)$ in the ratio $2 : 3$.",
        "Coordinate Geometry", r"$(1, 3)$",
        r"$x = \frac{2(4) + 3(-1)}{2 + 3} = \frac{5}{5} = 1$, $y = \frac{2(-3) + 3(7)}{2 + 3} = \frac{15}{5} = 3$. Point is $(1, 3)$.",
        "1M for section formula; 1M for $(1, 3)$.", "Section Formula", "Easy"
    ))
    items.append(subj_q(
        r"In what ratio does the point $(-4, 6)$ divide the line segment joining $A(-6, 10)$ and $B(3, -8)$?",
        "Coordinate Geometry", r"$2 : 7$",
        r"Let ratio be $k : 1$. Then $\frac{3k - 6}{k + 1} = -4 \implies 3k - 6 = -4k - 4 \implies 7k = 2 \implies k = \frac{2}{7}$. Checking $y$: $\frac{-8(2/7) + 10}{2/7 + 1} = \frac{54}{9} = 6$. Ratio is $2 : 7$.",
        "1M for $k : 1$ setup; 1M for $2 : 7$.", "Section Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find the coordinates of a point $A$, where $AB$ is the diameter of a circle whose centre is $(2, -3)$ and $B$ is $(1, 4)$.",
        "Coordinate Geometry", r"$(3, -10)$",
        r"Centre is the midpoint of $AB$. Let $A = (x, y)$. $\frac{x + 1}{2} = 2 \implies x = 3$; $\frac{y + 4}{2} = -3 \implies y = -10$. Thus $A = (3, -10)$.",
        "1M for midpoint relation; 1M for $(3, -10)$.", "Section Formula", "Easy"
    ))
    items.append(subj_q(
        r"Determine if the points $(1, 5)$, $(2, 3)$, and $(-2, -11)$ are collinear.",
        "Coordinate Geometry", r"Not collinear.",
        r"$AB = \sqrt{1^2 + (-2)^2} = \sqrt{5}$, $BC = \sqrt{(-4)^2 + (-14)^2} = \sqrt{212}$, $AC = \sqrt{(-3)^2 + (-16)^2} = \sqrt{265}$. Since $AB + BC \neq AC$, the points are not collinear.",
        "1M for distances; 1M for collinearity check.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find a relation between $x$ and $y$ such that $(x, y)$ is equidistant from $(3, 6)$ and $(-3, 4)$.",
        "Coordinate Geometry", r"$3x + y - 5 = 0$",
        r"$(x - 3)^2 + (y - 6)^2 = (x + 3)^2 + (y - 4)^2 \implies -6x + 9 - 12y + 36 = 6x + 9 - 8y + 16 \implies 12x + 4y - 20 = 0 \implies 3x + y - 5 = 0$.",
        "1M for equating distances; 1M for $3x + y - 5 = 0$.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find the ratio in which the $y$-axis divides the line segment joining $(5, -6)$ and $(-1, -4)$.",
        "Coordinate Geometry", r"$5 : 1$",
        r"On the $y$-axis, $x = 0$. Let ratio be $k : 1$. $\frac{-k + 5}{k + 1} = 0 \implies k = 5$. Thus the ratio is $5 : 1$.",
        "1M for $x = 0$ on $y$-axis; 1M for $5 : 1$.", "Section Formula", "Easy"
    ))
    items.append(subj_q(
        r"If the points $A(6, 1)$, $B(8, 2)$, $C(9, 4)$, and $D(p, 3)$ are the vertices of a parallelogram in order, find $p$.",
        "Coordinate Geometry", r"$p = 7$",
        r"Diagonals $AC$ and $BD$ bisect each other, so their midpoints coincide: $\frac{6 + 9}{2} = \frac{8 + p}{2} \implies 15 = 8 + p \implies p = 7$.",
        "1M for midpoint of diagonals property; 1M for $p = 7$.", "Section Formula", "Medium"
    ))
    items.append(subj_q(
        r"Check whether $(5, -2)$, $(6, 4)$, and $(7, -2)$ are the vertices of an isosceles triangle.",
        "Coordinate Geometry", r"Yes, it is an isosceles triangle.",
        r"$AB = \sqrt{(6-5)^2 + (4+2)^2} = \sqrt{1 + 36} = \sqrt{37}$, $BC = \sqrt{(7-6)^2 + (-2-4)^2} = \sqrt{1 + 36} = \sqrt{37}$, $AC = 2$. Since $AB = BC$, $\triangle ABC$ is isosceles.",
        "1M for side lengths; 1M for concluding isosceles.", "Distance Formula", "Easy"
    ))
    items.append(subj_q(
        r"Find the perimeter of a triangle with vertices $(0, 4)$, $(0, 0)$, and $(3, 0)$.",
        "Coordinate Geometry", r"$12$ units",
        r"Side lengths are $4$, $3$, and $\sqrt{3^2 + 4^2} = 5$. Perimeter $= 4 + 3 + 5 = 12$ units.",
        "1M for three side lengths; 1M for perimeter = 12.", "Distance Formula", "Easy"
    ))

    # Chapter 8: Introduction to Trigonometry (12 VSAs)
    items.append(subj_q(
        r"Given $15\cot A = 8$, find $\sin A$ and $\sec A$.",
        "Introduction to Trigonometry", r"$\sin A = \frac{15}{17}$, $\sec A = \frac{17}{8}$",
        r"$\cot A = \frac{8}{15} = \frac{\text{Adj}}{\text{Opp}}$. Hypotenuse $= \sqrt{8^2 + 15^2} = 17$. Thus $\sin A = \frac{15}{17}$ and $\sec A = \frac{17}{8}$.",
        "1M for hypotenuse = 17; 1M for both ratios.", "Trigonometric Ratios", "Easy"
    ))
    items.append(subj_q(
        r"Evaluate: $\frac{5\cos^2 60^\circ + 4\sec^2 30^\circ - \tan^2 45^\circ}{\sin^2 30^\circ + \cos^2 30^\circ}$.",
        "Introduction to Trigonometry", r"$\frac{67}{12}$",
        r"Numerator $= 5\left(\frac{1}{2}\right)^2 + 4\left(\frac{2}{\sqrt{3}}\right)^2 - 1^2 = \frac{5}{4} + \frac{16}{3} - 1 = \frac{15 + 64 - 12}{12} = \frac{67}{12}$. Denominator $= \frac{1}{4} + \frac{3}{4} = 1$. Value $= \frac{67}{12}$.",
        "1M for exact values; 1M for $\frac{67}{12}$.", "Trigonometric Ratios of Specific Angles", "Medium"
    ))
    items.append(subj_q(
        r"If $\tan(A + B) = \sqrt{3}$ and $\tan(A - B) = \frac{1}{\sqrt{3}}$, $0^\circ < A + B \le 90^\circ$, $A > B$, find $A$ and $B$.",
        "Introduction to Trigonometry", r"$A = 45^\circ, B = 15^\circ$",
        r"$A + B = 60^\circ$ and $A - B = 30^\circ$. Adding gives $2A = 90^\circ \implies A = 45^\circ$, and $B = 15^\circ$.",
        "1M for both angle equations; 1M for $A=45^\circ, B=15^\circ$.", "Trigonometric Ratios of Specific Angles", "Medium"
    ))
    items.append(subj_q(
        r"If $\sin\theta + \cos\theta = \sqrt{3}$, then prove that $\tan\theta + \cot\theta = 1$.",
        "Introduction to Trigonometry", r"Proof by squaring.",
        r"Squaring $\sin\theta + \cos\theta = \sqrt{3}$ gives $\sin^2\theta + \cos^2\theta + 2\sin\theta\cos\theta = 3 \implies 1 + 2\sin\theta\cos\theta = 3 \implies \sin\theta\cos\theta = 1$. Now $\tan\theta + \cot\theta = \frac{\sin^2\theta + \cos^2\theta}{\sin\theta\cos\theta} = \frac{1}{1} = 1$.",
        "1M for $\sin\theta\cos\theta = 1$; 1M for $\tan\theta+\cot\theta = 1$.", "Trigonometric Identities", "Hard"
    ))
    items.append(subj_q(
        r"Prove that $(\sec A + \tan A)(1 - \sin A) = \cos A$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \left(\frac{1}{\cos A} + \frac{\sin A}{\cos A}\right)(1 - \sin A) = \frac{1 - \sin^2 A}{\cos A} = \frac{\cos^2 A}{\cos A} = \cos A = \text{RHS}$.",
        "1M for converting to $\sin A, \cos A$; 1M for simplifying to $\cos A$.", "Trigonometric Identities", "Easy"
    ))
    items.append(subj_q(
        r"If $3\tan\theta = 4$, evaluate $\frac{3\sin\theta + 2\cos\theta}{3\sin\theta - 2\cos\theta}$.",
        "Introduction to Trigonometry", r"$3$",
        r"Divide numerator and denominator by $\cos\theta$: $\frac{3\tan\theta + 2}{3\tan\theta - 2} = \frac{4 + 2}{4 - 2} = \frac{6}{2} = 3$.",
        "1M for dividing by $\cos\theta$; 1M for value 3.", "Trigonometric Ratios", "Medium"
    ))
    items.append(subj_q(
        r"Solve $2\sin^2\theta - 1 = 0$ for an acute angle $\theta$.",
        "Introduction to Trigonometry", r"$\theta = 45^\circ$",
        r"$2\sin^2\theta = 1 \implies \sin\theta = \frac{1}{\sqrt{2}}$ (since $\theta$ is acute). Hence $\theta = 45^\circ$.",
        "1M for $\sin\theta = 1/\sqrt{2}$; 1M for $45^\circ$.", "Trigonometric Ratios of Specific Angles", "Easy"
    ))
    items.append(subj_q(
        r"Express $\cos A$ and $\tan A$ in terms of $\sin A$ for an acute angle $A$.",
        "Introduction to Trigonometry", r"$\cos A = \sqrt{1 - \sin^2 A}$, $\tan A = \frac{\sin A}{\sqrt{1 - \sin^2 A}}$",
        r"From $\sin^2 A + \cos^2 A = 1$ and acute $A$, $\cos A = \sqrt{1 - \sin^2 A}$. Hence $\tan A = \frac{\sin A}{\cos A} = \frac{\sin A}{\sqrt{1 - \sin^2 A}}$.",
        "1M for $\cos A$; 1M for $\tan A$.", "Trigonometric Identities", "Easy"
    ))
    items.append(subj_q(
        r"In $\triangle PQR$ right-angled at $Q$, $PR + QR = 25\text{{ cm}}$ and $PQ = 5\text{{ cm}}$. Find $\sin P$ and $\cos P$.",
        "Introduction to Trigonometry", r"$\sin P = \frac{12}{13}$, $\cos P = \frac{5}{13}$",
        r"Let $QR = x$, so $PR = 25 - x$. By Pythagoras theorem, $(25 - x)^2 = x^2 + 5^2 \implies 625 - 50x = 25 \implies x = 12\text{{ cm}}$, $PR = 13\text{{ cm}}$. Thus $\sin P = \frac{12}{13}$ and $\cos P = \frac{5}{13}$.",
        "1M for $QR = 12, PR = 13$; 1M for $\sin P, \cos P$.", "Trigonometric Ratios", "Medium"
    ))
    items.append(subj_q(
        r"Simplify: $(1 + \tan^2\theta)(1 - \sin\theta)(1 + \sin\theta)$.",
        "Introduction to Trigonometry", r"$1$",
        r"$(1 + \tan^2\theta)(1 - \sin^2\theta) = \sec^2\theta \cdot \cos^2\theta = \frac{1}{\cos^2\theta} \cdot \cos^2\theta = 1$.",
        "1M for identities; 1M for 1.", "Trigonometric Identities", "Easy"
    ))
    items.append(subj_q(
        r"If $\sin(A - B) = \frac{1}{2}$ and $\cos(A + B) = \frac{1}{2}$, $0^\circ < A + B \le 90^\circ$, $A > B$, find $A$ and $B$.",
        "Introduction to Trigonometry", r"$A = 45^\circ, B = 15^\circ$",
        r"$A - B = 30^\circ$ and $A + B = 60^\circ$. Adding gives $2A = 90^\circ \implies A = 45^\circ$ and $B = 15^\circ$.",
        "1M for equations; 1M for $A=45^\circ, B=15^\circ$.", "Trigonometric Ratios of Specific Angles", "Easy"
    ))
    items.append(subj_q(
        r"Prove that $\sqrt{\frac{1 + \sin A}{1 - \sin A}} = \sec A + \tan A$ for acute angle $A$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"Multiply numerator and denominator inside the root by $(1 + \sin A)$: $\sqrt{\frac{(1 + \sin A)^2}{1 - \sin^2 A}} = \frac{1 + \sin A}{\cos A} = \sec A + \tan A$.",
        "1M for rationalising; 1M for final identity.", "Trigonometric Identities", "Medium"
    ))

    # Chapter 9: Some Applications of Trigonometry (10 VSAs)
    items.append(subj_q(
        r"A circus artist is climbing a $20\text{{ m}}$ long rope, which is tightly stretched from the top of a vertical pole to the ground. Find the height of the pole if the angle made by the rope with the ground level is $30^\circ$.",
        "Some Applications of Trigonometry", r"$10\text{{ m}}$",
        r"$\sin 30^\circ = \frac{h}{20} \implies \frac{1}{2} = \frac{h}{20} \implies h = 10\text{{ m}}$.",
        "1M for $\sin 30^\circ$ setup; 1M for $10\text{{ m}}$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"The angle of elevation of the top of a tower from a point on the ground, which is $30\text{{ m}}$ away from the foot of the tower, is $30^\circ$. Find the height of the tower.",
        "Some Applications of Trigonometry", r"$10\sqrt{3}\text{{ m}}$",
        r"$\tan 30^\circ = \frac{h}{30} \implies \frac{1}{\sqrt{3}} = \frac{h}{30} \implies h = \frac{30}{\sqrt{3}} = 10\sqrt{3}\text{{ m}}$.",
        "1M for $\tan 30^\circ$; 1M for $10\sqrt{3}\text{{ m}}$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"A kite is flying at a height of $60\text{{ m}}$ above the ground. The string attached to the kite is temporarily tied to a point on the ground. The inclination of the string with the ground is $60^\circ$. Find the length of the string, assuming no slack.",
        "Some Applications of Trigonometry", r"$40\sqrt{3}\text{{ m}}$",
        r"$\sin 60^\circ = \frac{60}{L} \implies \frac{\sqrt{3}}{2} = \frac{60}{L} \implies L = \frac{120}{\sqrt{3}} = 40\sqrt{3}\text{{ m}}$.",
        "1M for $\sin 60^\circ$; 1M for $40\sqrt{3}\text{{ m}}$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"A ladder $15\text{{ m}}$ long leans against a vertical wall making an angle of $60^\circ$ with the wall. Find the height of the point on the wall where the ladder touches it.",
        "Some Applications of Trigonometry", r"$7.5\text{{ m}}$",
        r"Since the angle with the wall is $60^\circ$, $\cos 60^\circ = \frac{h}{15} \implies \frac{1}{2} = \frac{h}{15} \implies h = 7.5\text{{ m}}$.",
        "1M for $\cos 60^\circ$; 1M for $7.5\text{{ m}}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"If the ratio of the height of a tower and the length of its shadow is $\sqrt{3} : 1$, what is the angle of elevation of the Sun?",
        "Some Applications of Trigonometry", r"$60^\circ$",
        r"$\tan\theta = \frac{\text{Height}}{\text{Shadow}} = \frac{\sqrt{3}}{1} = \sqrt{3} \implies \theta = 60^\circ$.",
        "1M for $\tan\theta = \sqrt{3}$; 1M for $60^\circ$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"From the top of a $50\text{{ m}}$ high cliff, the angle of depression of a boat on the sea is $45^\circ$. Find the horizontal distance of the boat from the base of the cliff.",
        "Some Applications of Trigonometry", r"$50\text{{ m}}$",
        r"By alternate interior angles, angle of elevation from the boat is $45^\circ$. $\tan 45^\circ = \frac{50}{d} \implies d = 50\text{{ m}}$.",
        "1M for angle relation; 1M for $50\text{{ m}}$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"A ramp for unloading a moving truck has an angle of elevation of $30^\circ$. If the top of the ramp is $1.5\text{{ m}}$ above the ground, find the length of the ramp.",
        "Some Applications of Trigonometry", r"$3\text{{ m}}$",
        r"$\sin 30^\circ = \frac{1.5}{L} \implies \frac{1}{2} = \frac{1.5}{L} \implies L = 3\text{{ m}}$.",
        "1M for $\sin 30^\circ$; 1M for $3\text{{ m}}$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"The tops of two poles of heights $20\text{{ m}}$ and $14\text{{ m}}$ are connected by a wire. If the wire makes an angle of $30^\circ$ with the horizontal, find the length of the wire.",
        "Some Applications of Trigonometry", r"$12\text{{ m}}$",
        r"Vertical difference $= 20 - 14 = 6\text{{ m}}$. $\sin 30^\circ = \frac{6}{L} \implies L = 12\text{{ m}}$.",
        "1M for vertical difference = 6 m; 1M for $12\text{{ m}}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"An observer $1.5\text{{ m}}$ tall is $28.5\text{{ m}}$ away from a chimney. The angle of elevation of the top of the chimney from her eyes is $45^\circ$. What is the height of the chimney?",
        "Some Applications of Trigonometry", r"$30\text{{ m}}$",
        r"Height above eye level $= 28.5 \tan 45^\circ = 28.5\text{{ m}}$. Total height $= 28.5 + 1.5 = 30\text{{ m}}$.",
        "1M for height above eyes; 1M for adding $1.5\text{{ m}}$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"A tree breaks due to a storm and the broken part bends so that the top of the tree touches the ground making an angle $30^\circ$ with it. The distance between the foot of the tree and the point where the top touches the ground is $8\text{{ m}}$. Find the height of the tree.",
        "Some Applications of Trigonometry", r"$8\sqrt{3}\text{{ m}}$",
        r"Standing part $h_1 = 8\tan 30^\circ = \frac{8}{\sqrt{3}}\text{{ m}}$. Broken part $h_2 = \frac{8}{\cos 30^\circ} = \frac{16}{\sqrt{3}}\text{{ m}}$. Total height $= \frac{24}{\sqrt{3}} = 8\sqrt{3}\text{{ m}}$.",
        "1M for both parts; 1M for $8\sqrt{3}\text{{ m}}$.", "Heights and Distances", "Medium"
    ))

    # Chapter 10: Circles (12 VSAs)
    items.append(subj_q(
        r"From a point $Q$, the length of the tangent to a circle is $24\text{{ cm}}$ and the distance of $Q$ from the centre is $25\text{{ cm}}$. Find the radius of the circle.",
        "Circles", r"$7\text{{ cm}}$",
        r"Since tangent $\perp$ radius, $r = \sqrt{25^2 - 24^2} = \sqrt{625 - 576} = \sqrt{49} = 7\text{{ cm}}$.",
        "1M for right-triangle relation; 1M for $7\text{{ cm}}$.", "Tangent to a Circle", "Easy"
    ))
    items.append(subj_q(
        r"Prove that the tangents drawn at the ends of a diameter of a circle are parallel.",
        "Circles", r"Proof using $\angle OAB = \angle OCD = 90^\circ$.",
        r"Let $AB$ be a diameter of a circle with centre $O$, and let $PQ$ and $RS$ be tangents at $A$ and $B$. Since tangent $\perp$ radius, $\angle OAQ = 90^\circ$ and $\angle OBS = 90^\circ$ (or alternate angles $\angle PAB = \angle ABS = 90^\circ$). Since alternate interior angles are equal, $PQ \parallel RS$.",
        "1M for $90^\circ$ angles; 1M for parallel conclusion.", "Tangent to a Circle", "Easy"
    ))
    items.append(subj_q(
        r"Two concentric circles are of radii $5\text{{ cm}}$ and $3\text{{ cm}}$. Find the length of the chord of the larger circle which touches the smaller circle.",
        "Circles", r"$8\text{{ cm}}$",
        r"The radius $3\text{{ cm}}$ to the point of contact is perpendicular to the chord and bisects it. Half-chord $= \sqrt{5^2 - 3^2} = 4\text{{ cm}}$. Full chord length $= 2 \times 4 = 8\text{{ cm}}$.",
        "1M for half-chord = 4 cm; 1M for $8\text{{ cm}}$.", "Tangent to a Circle", "Medium"
    ))
    items.append(subj_q(
        r"If tangents $PA$ and $PB$ from a point $P$ to a circle with centre $O$ are inclined to each other at an angle of $80^\circ$, then find $\angle POA$.",
        "Circles", r"$50^\circ$",
        r"$\triangle OAP \cong \triangle OBP$, so $\angle OPA = \frac{80^\circ}{2} = 40^\circ$. In right $\triangle OAP$, $\angle POA = 90^\circ - 40^\circ = 50^\circ$.",
        "1M for $\angle OPA = 40^\circ$; 1M for $\angle POA = 50^\circ$.", "Number of Tangents from a Point", "Easy"
    ))
    items.append(subj_q(
        r"A quadrilateral $ABCD$ is drawn to circumscribe a circle. Prove that $AB + CD = AD + BC$.",
        "Circles", r"Proof using equal tangents from external vertices.",
        r"Let the circle touch $AB, BC, CD, DA$ at $P, Q, R, S$. Tangents from external points are equal: $AP = AS$, $BP = BQ$, $CR = CQ$, $DR = DS$. Adding all four gives $(AP+BP)+(CR+DR) = (AS+DS)+(BQ+CQ) \implies AB + CD = AD + BC$.",
        "1M for tangent equality equations; 1M for adding.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"Prove that the angle between the two tangents drawn from an external point to a circle is supplementary to the angle subtended by the line segment joining the points of contact at the centre.",
        "Circles", r"Proof using angle sum of quadrilateral $OAPB$.",
        r"In quadrilateral $OAPB$, $\angle OAP = \angle OBP = 90^\circ$ (tangent $\perp$ radius). Since the sum of angles of a quadrilateral is $360^\circ$, $\angle APB + \angle AOB + 90^\circ + 90^\circ = 360^\circ \implies \angle APB + \angle AOB = 180^\circ$.",
        "1M for $90^\circ$ angles; 1M for $180^\circ$ sum.", "Number of Tangents from a Point", "Easy"
    ))
    items.append(subj_q(
        r"In the figure, a circle touches all four sides of a quadrilateral $ABCD$ whose sides are $AB = 6\text{{ cm}}$, $BC = 9\text{{ cm}}$, and $CD = 8\text{{ cm}}$. Find $AD$.",
        "Circles", r"$5\text{{ cm}}$",
        r"Since $ABCD$ circumscribes a circle, $AB + CD = AD + BC \implies 6 + 8 = AD + 9 \implies AD = 5\text{{ cm}}$.",
        "1M for $AB+CD = AD+BC$; 1M for $5\text{{ cm}}$.", "Number of Tangents from a Point", "Easy"
    ))
    items.append(subj_q(
        r"A tangent $PQ$ at a point $P$ of a circle of radius $5\text{{ cm}}$ meets a line through the centre $O$ at a point $Q$ so that $OQ = 12\text{{ cm}}$. Find the length $PQ$.",
        "Circles", r"$\sqrt{119}\text{{ cm}}$",
        r"In right $\triangle OPQ$, $PQ = \sqrt{OQ^2 - OP^2} = \sqrt{12^2 - 5^2} = \sqrt{144 - 25} = \sqrt{119}\text{{ cm}}$.",
        "1M for right angle at $P$; 1M for $\sqrt{119}\text{{ cm}}$.", "Tangent to a Circle", "Easy"
    ))
    items.append(subj_q(
        r"Prove that the perpendicular at the point of contact to the tangent to a circle passes through the centre.",
        "Circles", r"Proof by contradiction.",
        r"Let $PQ$ be tangent at $P$ and suppose the perpendicular $PR$ does not pass through centre $O$. Join $OP$. Since $OP \perp PQ$, $\angle OPQ = 90^\circ$. Also $\angle RPQ = 90^\circ$, which is only possible if $PR$ and $OP$ coincide. Hence the perpendicular passes through $O$.",
        "1M for contradiction setup; 1M for concluding coincidence.", "Tangent to a Circle", "Medium"
    ))
    items.append(subj_q(
        r"From an external point $P$, tangents $PA$ and $PB$ are drawn to a circle with centre $O$. If $\angle PAB = 50^\circ$, find $\angle AOB$.",
        "Circles", r"$100^\circ$",
        r"$PA = PB \implies \angle PBA = 50^\circ$, so $\angle APB = 180^\circ - 100^\circ = 80^\circ$. Therefore $\angle AOB = 180^\circ - 80^\circ = 100^\circ$.",
        "1M for $\angle APB = 80^\circ$; 1M for $\angle AOB = 100^\circ$.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"A triangle $ABC$ is drawn to circumscribe a circle of radius $4\text{{ cm}}$ such that the segments $BD$ and $DC$ into which $BC$ is divided by the point of contact $D$ are of lengths $8\text{{ cm}}$ and $6\text{{ cm}}$ respectively. If the perimeter of $\triangle ABC$ is $42\text{{ cm}}$, find the lengths of sides $AB$ and $AC$.",
        "Circles", r"$AB = 15\text{{ cm}}$, $AC = 13\text{{ cm}}$",
        r"Let tangents from $A$ have length $x$. Then $AB = x + 8$, $AC = x + 6$, $BC = 14$. Perimeter $= 2x + 28 = 42 \implies 2x = 14 \implies x = 7\text{{ cm}}$. Hence $AB = 15\text{{ cm}}$ and $AC = 13\text{{ cm}}$.",
        "1M for $x = 7$; 1M for $AB, AC$.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"If two tangents inclined at an angle of $60^\circ$ are drawn to a circle of radius $3\text{{ cm}}$, find the length of each tangent.",
        "Circles", r"$3\sqrt{3}\text{{ cm}}$",
        r"$\angle OPA = 30^\circ$. In right $\triangle OAP$, $\tan 30^\circ = \frac{OA}{PA} = \frac{3}{PA} \implies PA = 3\sqrt{3}\text{{ cm}}$.",
        "1M for $\tan 30^\circ$ relation; 1M for $3\sqrt{3}\text{{ cm}}$.", "Number of Tangents from a Point", "Medium"
    ))

    # Chapter 11: Areas Related to Circles (11 VSAs)
    items.append(subj_q(
        r"Find the area of a sector of a circle with radius $6\text{{ cm}}$ if angle of the sector is $60^\circ$. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"$\frac{132}{7}\text{{ cm}}^2$ (or $18.86\text{{ cm}}^2$)",
        r"Area $= \frac{60^\circ}{360^\circ} \times \frac{22}{7} \times 6^2 = \frac{1}{6} \times \frac{22}{7} \times 36 = \frac{132}{7}\text{{ cm}}^2$.",
        "1M for formula; 1M for $\frac{132}{7}\text{{ cm}}^2$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"Find the area of a quadrant of a circle whose circumference is $22\text{{ cm}}$.",
        "Areas Related to Circles", r"$\frac{77}{8}\text{{ cm}}^2$ (or $9.625\text{{ cm}}^2$)",
        r"$2\pi r = 22 \implies 2 \times \frac{22}{7} r = 22 \implies r = \frac{7}{2}\text{{ cm}}$. Area of quadrant $= \frac{1}{4}\pi r^2 = \frac{1}{4} \times \frac{22}{7} \times \frac{49}{4} = \frac{77}{8}\text{{ cm}}^2$.",
        "1M for $r = 7/2$; 1M for area $\frac{77}{8}\text{{ cm}}^2$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"The length of the minute hand of a clock is $14\text{{ cm}}$. Find the area swept by the minute hand in $5$ minutes.",
        "Areas Related to Circles", r"$\frac{154}{3}\text{{ cm}}^2$ (or $51.33\text{{ cm}}^2$)",
        r"Angle swept in $5$ minutes $= \frac{360^\circ}{60} \times 5 = 30^\circ$. Area $= \frac{30^\circ}{360^\circ} \times \frac{22}{7} \times 14 \times 14 = \frac{1}{12} \times 616 = \frac{154}{3}\text{{ cm}}^2$.",
        "1M for $\theta = 30^\circ$; 1M for $\frac{154}{3}\text{{ cm}}^2$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"In a circle of radius $21\text{{ cm}}$, an arc subtends an angle of $60^\circ$ at the centre. Find the length of the arc.",
        "Areas Related to Circles", r"$22\text{{ cm}}$",
        r"Arc length $= \frac{60^\circ}{360^\circ} \times 2 \times \frac{22}{7} \times 21 = \frac{1}{6} \times 132 = 22\text{{ cm}}$.",
        "1M for formula; 1M for $22\text{{ cm}}$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"The perimeter of a sector of a circle of radius $5.2\text{{ cm}}$ is $16.4\text{{ cm}}$. Find the area of the sector.",
        "Areas Related to Circles", r"$15.6\text{{ cm}}^2$",
        r"Perimeter $= 2r + l = 16.4 \implies 10.4 + l = 16.4 \implies l = 6\text{{ cm}}$. Area $= \frac{1}{2}lr = \frac{1}{2} \times 6 \times 5.2 = 15.6\text{{ cm}}^2$.",
        "1M for arc length $l = 6$; 1M for $15.6\text{{ cm}}^2$.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"A chord of a circle of radius $10\text{{ cm}}$ subtends a right angle at the centre. Find the area of the corresponding minor segment. (Use $\pi = 3.14$)",
        "Areas Related to Circles", r"$28.5\text{{ cm}}^2$",
        r"Area of sector $= \frac{90}{360} \times 3.14 \times 100 = 78.5\text{{ cm}}^2$. Area of right triangle $= \frac{1}{2} \times 10 \times 10 = 50\text{{ cm}}^2$. Minor segment $= 78.5 - 50 = 28.5\text{{ cm}}^2$.",
        "1M for sector and triangle areas; 1M for $28.5\text{{ cm}}^2$.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"For a sector of central angle $p^\circ$ and arc length $l$ in a circle of radius $R$, express its area both in terms of $p, R$ and in terms of $R, l$.",
        "Areas Related to Circles", r"$\frac{1}{2}Rl$ and $\frac{p}{360}\pi R^2$",
        r"$\text{Area} = \frac{p}{360}\pi R^2 = \frac{1}{2} R \left(\frac{p}{360} \cdot 2\pi R\right) = \frac{1}{2}Rl$.",
        "1M for $\frac{p}{360}\pi R^2$; 1M for $\frac{1}{2}Rl$.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"A horse is tied to a peg at one corner of a square-shaped grass field of side $15\text{{ m}}$ by means of a $7\text{{ m}}$ long rope. Find the area of that part of the field in which the horse can graze.",
        "Areas Related to Circles", r"$38.5\text{{ m}}^2$",
        r"Since the corner angle of a square is $90^\circ$, grazing area $= \frac{1}{4}\pi r^2 = \frac{1}{4} \times \frac{22}{7} \times 7 \times 7 = 38.5\text{{ m}}^2$.",
        "1M for quadrant setup; 1M for $38.5\text{{ m}}^2$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"Find the angle subtended at the centre of a circle of radius $14\text{{ cm}}$ by an arc of length $11\text{{ cm}}$.",
        "Areas Related to Circles", r"$45^\circ$",
        r"$\frac{\theta}{360^\circ} \times 2 \times \frac{22}{7} \times 14 = 11 \implies \frac{\theta}{360^\circ} \times 88 = 11 \implies \theta = \frac{360^\circ}{8} = 45^\circ$.",
        "1M for arc length equation; 1M for $45^\circ$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"If the area of a sector is $\frac{5}{18}$ of the area of the circle, find the central angle of the sector.",
        "Areas Related to Circles", r"$100^\circ$",
        r"$\frac{\theta}{360^\circ} = \frac{5}{18} \implies \theta = \frac{5}{18} \times 360^\circ = 100^\circ$.",
        "1M for proportion; 1M for $100^\circ$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"The radii of two circles are $19\text{{ cm}}$ and $9\text{{ cm}}$ respectively. Find the radius of the circle which has circumference equal to the sum of the circumferences of the two circles.",
        "Areas Related to Circles", r"$28\text{{ cm}}$",
        r"$2\pi R = 2\pi(19) + 2\pi(9) \implies R = 19 + 9 = 28\text{{ cm}}$.",
        "1M for equation; 1M for $28\text{{ cm}}$.", "Areas of Sector and Segment", "Easy"
    ))

    # Chapter 12: Surface Areas and Volumes (12 VSAs)
    items.append(subj_q(
        r"$2$ cubes each of volume $64\text{{ cm}}^3$ are joined end to end. Find the surface area of the resulting cuboid.",
        "Surface Areas and Volumes", r"$160\text{{ cm}}^2$",
        r"Edge of each cube $a = \sqrt[3]{64} = 4\text{{ cm}}$. Resulting cuboid has $l = 8\text{{ cm}}, b = 4\text{{ cm}}, h = 4\text{{ cm}}$. Surface area $= 2(lb + bh + hl) = 2(32 + 16 + 32) = 160\text{{ cm}}^2$.",
        "1M for $a = 4\text{{ cm}}$; 1M for $160\text{{ cm}}^2$.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A toy is in the form of a cone of radius $3.5\text{{ cm}}$ mounted on a hemisphere of same radius. The total height of the toy is $15.5\text{{ cm}}$. Find the height and slant height of the conical part.",
        "Surface Areas and Volumes", r"Height $= 12\text{{ cm}}$, Slant height $= 12.5\text{{ cm}}$",
        r"Height of cone $h = 15.5 - 3.5 = 12\text{{ cm}}$. Slant height $l = \sqrt{r^2 + h^2} = \sqrt{3.5^2 + 12^2} = \sqrt{12.25 + 144} = \sqrt{156.25} = 12.5\text{{ cm}}$.",
        "1M for $h = 12\text{{ cm}}$; 1M for $l = 12.5\text{{ cm}}$.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A solid is in the shape of a cone standing on a hemisphere with both their radii being equal to $1\text{{ cm}}$ and the height of the cone is equal to its radius. Find the volume of the solid in terms of $\pi$.",
        "Surface Areas and Volumes", r"$\pi\text{{ cm}}^3$",
        r"Volume $= \frac{1}{3}\pi r^2 h + \frac{2}{3}\pi r^3 = \frac{1}{3}\pi(1)^2(1) + \frac{2}{3}\pi(1)^3 = \pi\text{{ cm}}^3$.",
        "1M for sum of volumes; 1M for $\pi\text{{ cm}}^3$.", "Volume of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A cubical block of side $7\text{{ cm}}$ is surmounted by a hemisphere. What is the greatest diameter the hemisphere can have? Find the surface area of the solid.",
        "Surface Areas and Volumes", r"Diameter $= 7\text{{ cm}}$, Surface area $= 332.5\text{{ cm}}^2$",
        r"Greatest diameter $= 7\text{{ cm}}$, so $r = 3.5\text{{ cm}}$. Surface area $= 6a^2 + \pi r^2 = 6(49) + \frac{22}{7}(3.5)^2 = 294 + 38.5 = 332.5\text{{ cm}}^2$.",
        "1M for diameter = 7 cm; 1M for $332.5\text{{ cm}}^2$.", "Surface Area of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"Find the total surface area of a solid cylinder of radius $7\text{{ cm}}$ and height $10\text{{ cm}}$ with a hemispherical cavity of radius $7\text{{ cm}}$ hollowed out from its top face only.",
        "Surface Areas and Volumes", r"$902\text{{ cm}}^2$",
        r"TSA $= 2\pi r h + \pi r^2 + 2\pi r^2 = 2\pi r h + 3\pi r^2 = 2\left(\frac{22}{7}\right)(7)(10) + 3\left(\frac{22}{7}\right)(49) = 440 + 462 = 902\text{{ cm}}^2$.",
        "1M for formula; 1M for $902\text{{ cm}}^2$.", "Surface Area of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"The volume of a right circular cylinder is $1100\text{{ cm}}^3$ and the radius of its base is $5\text{{ cm}}$. Find its curved surface area.",
        "Surface Areas and Volumes", r"$440\text{{ cm}}^2$",
        r"$\pi r^2 h = 1100 \implies \pi r h = \frac{1100}{5} = 220$. Curved surface area $= 2\pi r h = 2 \times 220 = 440\text{{ cm}}^2$.",
        "1M for $\pi r h = 220$; 1M for $440\text{{ cm}}^2$.", "Surface Area of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"Find the volume of a medicine capsule shaped as a cylinder of length $6\text{{ cm}}$ and radius $3.5\text{{ cm}}$ with two hemispheres stuck to each of its ends.",
        "Surface Areas and Volumes", r"$\frac{1232}{3}\text{{ cm}}^3$ (or $410.67\text{{ cm}}^3$)",
        r"Volume $= \pi r^2 h + \frac{4}{3}\pi r^3 = \pi r^2 \left(h + \frac{4}{3}r\right) = \frac{22}{7} \times \frac{7}{2} \times \frac{7}{2} \left(6 + \frac{14}{3}\right) = \frac{77}{2} \times \frac{32}{3} = \frac{1232}{3}\text{{ cm}}^3$.",
        "1M for formula; 1M for $\frac{1232}{3}\text{{ cm}}^3$.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"Three cubes of edge $3\text{{ cm}}$ each are joined end to end in a row. Find the volume and total surface area of the resulting cuboid.",
        "Surface Areas and Volumes", r"Volume $= 81\text{{ cm}}^3$, TSA $= 126\text{{ cm}}^2$",
        r"Cuboid dimensions: $l = 9\text{{ cm}}, b = 3\text{{ cm}}, h = 3\text{{ cm}}$. Volume $= 9 \times 3 \times 3 = 81\text{{ cm}}^3$. TSA $= 2(27 + 9 + 27) = 126\text{{ cm}}^2$.",
        "1M for volume; 1M for TSA.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"The curved surface area of a cone is $308\text{{ cm}}^2$ and its slant height is $14\text{{ cm}}$. Find the radius of the base and total surface area of the cone.",
        "Surface Areas and Volumes", r"$r = 7\text{{ cm}}$, TSA $= 462\text{{ cm}}^2$",
        r"$\pi r l = 308 \implies \frac{22}{7} \times r \times 14 = 308 \implies 44r = 308 \implies r = 7\text{{ cm}}$. TSA $= 308 + \frac{22}{7}(49) = 308 + 154 = 462\text{{ cm}}^2$.",
        "1M for $r = 7\text{{ cm}}$; 1M for TSA = $462\text{{ cm}}^2$.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"Find the curved surface area of a toy formed by a cone of slant height $10\text{{ cm}}$ and radius $7\text{{ cm}}$ mounted on a hemisphere of the same radius.",
        "Surface Areas and Volumes", r"$528\text{{ cm}}^2$",
        r"CSA $= \pi r l + 2\pi r^2 = \pi r(l + 2r) = \frac{22}{7} \times 7 \times (10 + 14) = 22 \times 24 = 528\text{{ cm}}^2$.",
        "1M for formula; 1M for $528\text{{ cm}}^2$.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A vessel is in the form of a hollow hemisphere mounted by a hollow cylinder. The diameter of the hemisphere is $14\text{{ cm}}$ and the total height of the vessel is $13\text{{ cm}}$. Find the inner surface area of the vessel.",
        "Surface Areas and Volumes", r"$572\text{{ cm}}^2$",
        r"Radius $r = 7\text{{ cm}}$, height of cylinder $h = 13 - 7 = 6\text{{ cm}}$. Inner surface area $= 2\pi r h + 2\pi r^2 = 2\pi r(h + r) = 2 \times \frac{22}{7} \times 7 \times (6 + 7) = 44 \times 13 = 572\text{{ cm}}^2$.",
        "1M for $h = 6\text{{ cm}}$; 1M for $572\text{{ cm}}^2$.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A wooden article was made by scooping out a hemisphere from each end of a solid cylinder of height $10\text{{ cm}}$ and base radius $3.5\text{{ cm}}$. Find the total surface area of the article.",
        "Surface Areas and Volumes", r"$374\text{{ cm}}^2$",
        r"TSA $= 2\pi r h + 2(2\pi r^2) = 2\pi r(h + 2r) = 2 \times \frac{22}{7} \times 3.5 \times (10 + 7) = 22 \times 17 = 374\text{{ cm}}^2$.",
        "1M for formula; 1M for $374\text{{ cm}}^2$.", "Surface Area of Combination of Solids", "Medium"
    ))

    # Chapter 13: Statistics (11 VSAs)
    items.append(subj_q(
        r"Find the mode of the following distribution: Class $0\text{--}10: 5$, $10\text{--}20: 12$, $20\text{--}30: 18$, $30\text{--}40: 9$, $40\text{--}50: 6$.",
        "Statistics", r"$24$",
        r"Modal class is $20\text{--}30$ ($f_1 = 18, f_0 = 12, f_2 = 9, l = 20, h = 10$). $\text{Mode} = 20 + \frac{18 - 12}{2(18) - 12 - 9} \times 10 = 20 + \frac{6}{15} \times 10 = 20 + 4 = 24$.",
        "1M for modal class and formula; 1M for $24$.", "Mode of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"If the mean of $6, 8, 9, x, 13$ is $10$, find the value of $x$.",
        "Statistics", r"$14$",
        r"$\frac{6 + 8 + 9 + x + 13}{5} = 10 \implies 36 + x = 50 \implies x = 14$.",
        "1M for mean equation; 1M for $x = 14$.", "Mean of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"In a grouped data distribution, the median is $32$ and the mean is $30.5$. Find the mode using the empirical relationship.",
        "Statistics", r"$35$",
        r"$\text{Mode} = 3\,\text{Median} - 2\,\text{Mean} = 3(32) - 2(30.5) = 96 - 61 = 35$.",
        "1M for empirical formula; 1M for $35$.", "Empirical Relationship", "Easy"
    ))
    items.append(subj_q(
        r"Find the upper limit of the modal class of the following distribution: Marks below $20: 4$, below $40: 12$, below $60: 27$, below $80: 35$, below $100: 40$.",
        "Statistics", r"$60$",
        r"Class frequencies: $0\text{--}20: 4$, $20\text{--}40: 8$, $40\text{--}60: 15$, $60\text{--}80: 8$, $80\text{--}100: 5$. Highest frequency is $15$ for class $40\text{--}60$. Its upper limit is $60$.",
        "1M for converting cumulative to simple frequencies; 1M for $60$.", "Mode of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"For a grouped frequency distribution, $\sum f_i = 50$, assumed mean $a = 25$, and $\sum f_i d_i = -75$. Find the mean.",
        "Statistics", r"$23.5$",
        r"$\overline{x} = a + \frac{\sum f_i d_i}{\sum f_i} = 25 + \frac{-75}{50} = 25 - 1.5 = 23.5$.",
        "1M for assumed mean formula; 1M for $23.5$.", "Mean of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"Find the median class of the distribution: $0\text{--}10: 6$, $10\text{--}20: 9$, $20\text{--}30: 14$, $30\text{--}40: 11$, $40\text{--}50: 10$.",
        "Statistics", r"$20\text{--}30$",
        r"$N = 50 \implies \frac{N}{2} = 25$. Cumulative frequencies are $6, 15, 29, 40, 50$. The first cf $\ge 25$ is $29$, corresponding to $20\text{--}30$.",
        "1M for cumulative frequencies and $N/2 = 25$; 1M for $20\text{--}30$.", "Median of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"Find the mean of the following data: Class $0\text{--}10: 3$, $10\text{--}20: 5$, $20\text{--}30: 9$, $30\text{--}40: 3$.",
        "Statistics", r"$21$",
        r"Class marks $x_i$: $5, 15, 25, 35$. $\sum f_i x_i = 3(5) + 5(15) + 9(25) + 3(35) = 15 + 75 + 225 + 105 = 420$. $\sum f_i = 20$. Mean $= \frac{420}{20} = 21$.",
        "1M for $\sum f_i x_i = 420$; 1M for Mean = 21.", "Mean of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"If the mode of a distribution is $45$ and the mean is $39$, find the median.",
        "Statistics", r"$41$",
        r"$3\,\text{Median} = \text{Mode} + 2\,\text{Mean} = 45 + 2(39) = 123 \implies \text{Median} = \frac{123}{3} = 41$.",
        "1M for empirical formula; 1M for $41$.", "Empirical Relationship", "Easy"
    ))
    items.append(subj_q(
        r"In the step-deviation method, if $a = 150$, $h = 20$, $\sum f_i u_i = 12$, and $\sum f_i = 40$, find the mean.",
        "Statistics", r"$156$",
        r"$\overline{x} = a + h\left(\frac{\sum f_i u_i}{\sum f_i}\right) = 150 + 20\left(\frac{12}{40}\right) = 150 + 6 = 156$.",
        "1M for formula; 1M for $156$.", "Mean of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"Convert the following inclusive classes into continuous classes and state the class width: $11\text{--}15$, $16\text{--}20$, $21\text{--}25$, $26\text{--}30$.",
        "Statistics", r"$10.5\text{--}15.5$, $15.5\text{--}20.5$, $20.5\text{--}25.5$, $25.5\text{--}30.5$; width $= 5$",
        r"Adjustment $= \frac{16 - 15}{2} = 0.5$. Subtract $0.5$ from lower limits and add $0.5$ to upper limits to get $10.5\text{--}15.5$, $15.5\text{--}20.5$, $20.5\text{--}25.5$, $25.5\text{--}30.5$, each of width $5$.",
        "1M for continuous intervals; 1M for width = 5.", "Median of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"Find the sum of the lower limit of the median class and the upper limit of the modal class for: $0\text{--}5: 10$, $5\text{--}10: 15$, $10\text{--}15: 12$, $15\text{--}20: 20$, $20\text{--}25: 9$.",
        "Statistics", r"$30$",
        r"Highest frequency is $20$ in $15\text{--}20$, so upper limit of modal class $= 20$. Total $N = 66$, $\frac{N}{2} = 33$. Cumulative frequencies: $10, 25, 37, 57, 66$, so median class is $10\text{--}15$ with lower limit $10$. Sum $= 10 + 20 = 30$.",
        "1M for identifying both classes; 1M for sum = 30.", "Mode and Median of Grouped Data", "Medium"
    ))

    # Chapter 14: Probability (12 VSAs)
    items.append(subj_q(
        r"A bag contains $3$ red balls and $5$ black balls. A ball is drawn at random from the bag. What is the probability that the ball drawn is (i) red, (ii) not red?",
        "Probability", r"(i) $\frac{3}{8}$, (ii) $\frac{5}{8}$",
        r"Total balls $= 3 + 5 = 8$. (i) $P(\text{red}) = \frac{3}{8}$. (ii) $P(\text{not red}) = 1 - \frac{3}{8} = \frac{5}{8}$.",
        "1M for each part.", "Theoretical Probability", "Easy"
    ))
    items.append(subj_q(
        r"A die is thrown once. Find the probability of getting (i) a prime number, (ii) a number lying between $2$ and $6$.",
        "Probability", r"(i) $\frac{1}{2}$, (ii) $\frac{1}{2}$",
        r"Sample space $\{1,2,3,4,5,6\}$. (i) Primes are $\{2,3,5\}$, so $P = \frac{3}{6} = \frac{1}{2}$. (ii) Numbers strictly between $2$ and $6$ are $\{3,4,5\}$, so $P = \frac{3}{6} = \frac{1}{2}$.",
        "1M for each part.", "Theoretical Probability", "Easy"
    ))
    items.append(subj_q(
        r"One card is drawn from a well-shuffled deck of $52$ cards. Find the probability of getting (i) a king of red colour, (ii) a face card.",
        "Probability", r"(i) $\frac{1}{26}$, (ii) $\frac{3}{13}$",
        r"(i) There are $2$ red kings, so $P = \frac{2}{52} = \frac{1}{26}$. (ii) There are $12$ face cards, so $P = \frac{12}{52} = \frac{3}{13}$.",
        "1M for each part.", "Playing Cards", "Easy"
    ))
    items.append(subj_q(
        r"Two players, Sangeeta and Reshma, play a tennis match. It is known that the probability of Sangeeta winning the match is $0.62$. What is the probability of Reshma winning the match?",
        "Probability", r"$0.38$",
        r"$P(\text{Reshma wins}) = 1 - P(\text{Sangeeta wins}) = 1 - 0.62 = 0.38$.",
        "1M for complementary rule; 1M for $0.38$.", "Complementary Events", "Easy"
    ))
    items.append(subj_q(
        r"A box contains $90$ discs numbered from $1$ to $90$. If one disc is drawn at random, find the probability that it bears (i) a two-digit number, (ii) a perfect square number.",
        "Probability", r"(i) $\frac{9}{10}$, (ii) $\frac{1}{10}$",
        r"(i) Two-digit numbers from $10$ to $90$ are $81$ in number, so $P = \frac{81}{90} = \frac{9}{10}$. (ii) Perfect squares $\le 90$ are $1,4,9,16,25,36,49,64,81$ ($9$ numbers), so $P = \frac{9}{90} = \frac{1}{10}$.",
        "1M for each part.", "Theoretical Probability", "Medium"
    ))
    items.append(subj_q(
        r"Two dice are thrown simultaneously. What is the probability that the sum of the two numbers appearing on the top is $8$?",
        "Probability", r"$\frac{5}{36}$",
        r"Total outcomes $= 36$. Pairs with sum $8$ are $(2,6), (3,5), (4,4), (5,3), (6,2)$, i.e., $5$ outcomes. Probability $= \frac{5}{36}$.",
        "1M for listing 5 favourable outcomes; 1M for $\frac{5}{36}$.", "Dice Problems", "Easy"
    ))
    items.append(subj_q(
        r"Find the probability that a non-leap year selected at random will contain $53$ Sundays.",
        "Probability", r"$\frac{1}{7}$",
        r"A non-leap year has $365$ days $= 52$ weeks $+ 1$ extra day. That extra day can be any of the $7$ days of the week, so $P(53\text{ Sundays}) = \frac{1}{7}$.",
        "1M for 52 weeks + 1 day; 1M for $\frac{1}{7}$.", "Calendar Problems", "Medium"
    ))
    items.append(subj_q(
        r"A jar contains $24$ marbles, some are green and others are blue. If a marble is drawn at random, the probability that it is green is $\frac{2}{3}$. Find the number of blue marbles in the jar.",
        "Probability", r"$8$",
        r"Number of green marbles $= \frac{2}{3} \times 24 = 16$. Number of blue marbles $= 24 - 16 = 8$.",
        "1M for 16 green marbles; 1M for 8 blue marbles.", "Theoretical Probability", "Easy"
    ))
    items.append(subj_q(
        r"Two coins are tossed simultaneously. Find the probability of getting (i) at most one head, (ii) no head.",
        "Probability", r"(i) $\frac{3}{4}$, (ii) $\frac{1}{4}$",
        r"Sample space $\{HH, HT, TH, TT\}$. (i) At most one head: $\{HT, TH, TT\}$, $P = \frac{3}{4}$. (ii) No head: $\{TT\}$, $P = \frac{1}{4}$.",
        "1M for each part.", "Coin Problems", "Easy"
    ))
    items.append(subj_q(
        r"A card is drawn at random from a deck of $52$ playing cards. Find the probability that the card is neither a spade nor a jack.",
        "Probability", r"$\frac{9}{13}$",
        r"There are $13$ spades and $3$ other jacks, so $16$ cards are spade or jack. Remaining cards $= 52 - 16 = 36$. Probability $= \frac{36}{52} = \frac{9}{13}$.",
        "1M for $36$ favourable cards; 1M for $\frac{9}{13}$.", "Playing Cards", "Medium"
    ))
    items.append(subj_q(
        r"A carton consists of $100$ shirts of which $88$ are good, $8$ have minor defects, and $4$ have major defects. Jimmy will only accept shirts which are good, but Sujatha will only reject shirts which have major defects. One shirt is drawn at random. What is the probability that it is acceptable to (i) Jimmy, (ii) Sujatha?",
        "Probability", r"(i) $0.88$, (ii) $0.96$",
        r"(i) Good shirts $= 88$, so $P = \frac{88}{100} = 0.88$. (ii) Acceptable to Sujatha $= 88 + 8 = 96$, so $P = \frac{96}{100} = 0.96$.",
        "1M for each part.", "Theoretical Probability", "Easy"
    ))
    items.append(subj_q(
        r"A bag contains $5$ red, $8$ white, and $4$ green marbles. One marble is taken out at random. What is the probability that the marble is (i) white, (ii) not green?",
        "Probability", r"(i) $\frac{8}{17}$, (ii) $\frac{13}{17}$",
        r"Total marbles $= 5 + 8 + 4 = 17$. (i) $P(\text{white}) = \frac{8}{17}$. (ii) $P(\text{not green}) = \frac{5 + 8}{17} = \frac{13}{17}$.",
        "1M for each part.", "Theoretical Probability", "Easy"
    ))
    items.append(subj_q(
        r"From a point on a bridge across a river, the angles of depression of the banks on opposite sides of the river are $30^\circ$ and $45^\circ$ respectively. If the bridge is at a height of $3\text{ m}$ from the banks, find the width of the river.",
        "Some Applications of Trigonometry", r"$3(\sqrt{3} + 1)\text{ m}$",
        r"Distances from the point directly below the bridge to the two banks are $3\cot 30^\circ = 3\sqrt{3}\text{ m}$ and $3\cot 45^\circ = 3\text{ m}$. Width $= 3(\sqrt{3} + 1)\text{ m}$.",
        "1M for both bank distances; 1M for sum.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"A brooch is made with silver wire in the form of a circle with diameter $35\text{ mm}$. The wire is also used in making $5$ diameters which divide the circle into $10$ equal sectors. Find the total length of the silver wire required.",
        "Areas Related to Circles", r"$285\text{ mm}$",
        r"Circumference $= \pi d = \frac{22}{7} \times 35 = 110\text{ mm}$. Length of $5$ diameters $= 5 \times 35 = 175\text{ mm}$. Total wire $= 110 + 175 = 285\text{ mm}$.",
        "1M for circumference; 1M for total length.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"Find the mean of the first $10$ prime numbers.",
        "Statistics", r"$12.9$",
        r"First $10$ prime numbers: $2, 3, 5, 7, 11, 13, 17, 19, 23, 29$. Sum $= 129$. Mean $= \frac{129}{10} = 12.9$.",
        "1M for listing primes and sum; 1M for mean.", "Mean of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"A letter of the English alphabet is chosen at random. What is the probability that the chosen letter is a consonant?",
        "Probability", r"$\frac{21}{26}$",
        r"Total letters $= 26$. Vowels $= 5$ ($a, e, i, o, u$), so consonants $= 21$. Probability $= \frac{21}{26}$.",
        "1M for 21 consonants; 1M for $\frac{21}{26}$.", "Theoretical Probability", "Easy"
    ))

    return items

if __name__ == "__main__":
    ars = get_ars()
    vsas = get_vsas()
    print(f"ARs count: {len(ars)}, VSAs count: {len(vsas)}")
