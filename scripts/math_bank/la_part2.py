from math_bank.math_helpers import subj_q

def get_las_part2():
    items = []

    # Chapter 8: Introduction to Trigonometry (11 LAs)
    items.append(subj_q(
        r"Prove that: $\frac{\sin\theta - \cos\theta + 1}{\sin\theta + \cos\theta - 1} = \frac{1}{\sec\theta - \tan\theta}$ using the identity $\sec^2\theta = 1 + \tan^2\theta$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"Divide numerator and denominator of LHS by $\cos\theta$: $\frac{\tan\theta - 1 + \sec\theta}{\tan\theta + 1 - \sec\theta} = \frac{(\tan\theta + \sec\theta) - (\sec^2\theta - \tan^2\theta)}{\tan\theta - \sec\theta + 1} = \frac{(\sec\theta + \tan\theta)(1 - \sec\theta + \tan\theta)}{1 - \sec\theta + \tan\theta} = \sec\theta + \tan\theta = \frac{1}{\sec\theta - \tan\theta}$.",
        "1.5M for dividing by $\cos\theta$; 2M for using $\sec^2\theta - \tan^2\theta = 1$; 1.5M for final step.", "Trigonometric Identities", "Hard"
    ))
    items.append(subj_q(
        r"Prove that: $\frac{\cos A - \sin A + 1}{\cos A + \sin A - 1} = \csc A + \cot A$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"Divide numerator and denominator by $\sin A$: $\frac{\cot A - 1 + \csc A}{\cot A + 1 - \csc A} = \frac{(\csc A + \cot A) - (\csc^2 A - \cot^2 A)}{\cot A - \csc A + 1} = \frac{(\csc A + \cot A)(1 - \csc A + \cot A)}{\cot A - \csc A + 1} = \csc A + \cot A$.",
        "1.5M for dividing by $\sin A$; 2M for $\csc^2 A - \cot^2 A = 1$; 1.5M for cancelling.", "Trigonometric Identities", "Hard"
    ))
    items.append(subj_q(
        r"Prove that: $(\sin\theta + \cos\theta)(\tan\theta + \cot\theta) = \sec\theta + \csc\theta$. Also verify the identity numerically for $\theta = 30^\circ$.",
        "Introduction to Trigonometry", r"Identity proved and verified at $\theta = 30^\circ$ (both sides equal $\frac{2}{\sqrt{3}} + 2$).",
        r"$\text{LHS} = (\sin\theta + \cos\theta)\left(\frac{\sin\theta}{\cos\theta} + \frac{\cos\theta}{\sin\theta}\right) = (\sin\theta + \cos\theta)\frac{\sin^2\theta + \cos^2\theta}{\sin\theta\cos\theta} = \frac{\sin\theta + \cos\theta}{\sin\theta\cos\theta} = \frac{1}{\cos\theta} + \frac{1}{\sin\theta} = \sec\theta + \csc\theta$. At $\theta = 30^\circ$: $\text{LHS} = \left(\frac{1}{2} + \frac{\sqrt{3}}{2}\right)\left(\frac{1}{\sqrt{3}} + \sqrt{3}\right) = \frac{1 + \sqrt{3}}{2} \cdot \frac{4}{\sqrt{3}} = \frac{2}{\sqrt{3}} + 2 = \sec 30^\circ + \csc 30^\circ$.",
        "3M for algebraic proof; 2M for numerical verification at $30^\circ$.", "Trigonometric Identities", "Medium"
    ))
    items.append(subj_q(
        r"If $\sec\theta + \tan\theta = p$, prove that $\sin\theta = \frac{p^2 - 1}{p^2 + 1}$ and $\cos\theta = \frac{2p}{p^2 + 1}$.",
        "Introduction to Trigonometry", r"Identities proved.",
        r"Since $\sec^2\theta - \tan^2\theta = 1$, $\sec\theta - \tan\theta = \frac{1}{p}$. Adding gives $2\sec\theta = p + \frac{1}{p} = \frac{p^2 + 1}{p} \implies \cos\theta = \frac{2p}{p^2 + 1}$. Subtracting gives $2\tan\theta = p - \frac{1}{p} = \frac{p^2 - 1}{p} \implies \tan\theta = \frac{p^2 - 1}{2p}$. Hence $\sin\theta = \tan\theta \cdot \cos\theta = \frac{p^2 - 1}{p^2 + 1}$.",
        "1.5M for $\sec\theta - \tan\theta = 1/p$; 2M for $\cos\theta$; 1.5M for $\sin\theta$.", "Trigonometric Identities", "Hard"
    ))
    items.append(subj_q(
        r"Prove that: $\frac{\tan^3\theta}{1 + \tan^2\theta} + \frac{\cot^3\theta}{1 + \cot^2\theta} = \sec\theta\csc\theta - 2\sin\theta\cos\theta$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \frac{\tan^3\theta}{\sec^2\theta} + \frac{\cot^3\theta}{\csc^2\theta} = \frac{\sin^3\theta}{\cos\theta} + \frac{\cos^3\theta}{\sin\theta} = \frac{\sin^4\theta + \cos^4\theta}{\sin\theta\cos\theta} = \frac{(\sin^2\theta + \cos^2\theta)^2 - 2\sin^2\theta\cos^2\theta}{\sin\theta\cos\theta} = \frac{1 - 2\sin^2\theta\cos^2\theta}{\sin\theta\cos\theta} = \sec\theta\csc\theta - 2\sin\theta\cos\theta$.",
        "2M for converting to $\sin, \cos$; 2M for $\sin^4\theta + \cos^4\theta$; 1M for RHS.", "Trigonometric Identities", "Hard"
    ))
    items.append(subj_q(
        r"If $a\cos\theta - b\sin\theta = c$, prove that $a\sin\theta + b\cos\theta = \pm\sqrt{a^2 + b^2 - c^2}$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"Square both sides of $a\cos\theta - b\sin\theta = c$: $a^2\cos^2\theta + b^2\sin^2\theta - 2ab\sin\theta\cos\theta = c^2$. Replace $\cos^2\theta = 1 - \sin^2\theta$ and $\sin^2\theta = 1 - \cos^2\theta$: $a^2(1 - \sin^2\theta) + b^2(1 - \cos^2\theta) - 2ab\sin\theta\cos\theta = c^2 \implies a^2 + b^2 - c^2 = (a\sin\theta + b\cos\theta)^2 \implies a\sin\theta + b\cos\theta = \pm\sqrt{a^2 + b^2 - c^2}$.",
        "2M for squaring; 2M for Pythagorean substitution; 1M for taking square root.", "Trigonometric Identities", "Hard"
    ))
    items.append(subj_q(
        r"Prove that: $\sqrt{\sec^2\theta + \csc^2\theta} = \tan\theta + \cot\theta$ ($0^\circ < \theta < 90^\circ$). Also evaluate $\frac{2\sin^2 60^\circ - \tan^2 45^\circ + 3\cos^2 30^\circ}{\sec^2 45^\circ + \csc^2 30^\circ}$.",
        "Introduction to Trigonometry", r"Identity proved; Numerical value $= \frac{11}{24}$",
        r"Part 1: $\sec^2\theta + \csc^2\theta = (1 + \tan^2\theta) + (1 + \cot^2\theta) = \tan^2\theta + \cot^2\theta + 2\tan\theta\cot\theta = (\tan\theta + \cot\theta)^2$. Taking positive root gives $\tan\theta + \cot\theta$. Part 2: $\frac{2(3/4) - 1 + 3(3/4)}{2 + 4} = \frac{15/4 - 1}{6} = \frac{11/4}{6} = \frac{11}{24}$.",
        "2.5M for identity; 2.5M for numerical evaluation.", "Trigonometric Identities", "Medium"
    ))
    items.append(subj_q(
        r"If $\sin\theta + \sin^2\theta = 1$, prove that $\cos^2\theta + \cos^4\theta = 1$, and hence evaluate $\cos^4\theta + 2\cos^2\theta - \sin\theta$.",
        "Introduction to Trigonometry", r"Proof of $\cos^2\theta + \cos^4\theta = 1$; Expression value $= 1$",
        r"From $\sin\theta + \sin^2\theta = 1$, we get $\sin\theta = 1 - \sin^2\theta = \cos^2\theta$. Squaring gives $\sin^2\theta = \cos^4\theta$. Therefore $\cos^2\theta + \cos^4\theta = \sin\theta + \sin^2\theta = 1$. For the expression: $\cos^4\theta + 2\cos^2\theta - \sin\theta = (\cos^4\theta + \cos^2\theta) + (\cos^2\theta - \sin\theta) = 1 + 0 = 1$.",
        "3M for proving $\cos^2\theta + \cos^4\theta = 1$; 2M for evaluating the expression as 1.", "Trigonometric Identities", "Medium"
    ))
    items.append(subj_q(
        r"Prove that: $\frac{1}{\csc A - \cot A} - \frac{1}{\sin A} = \frac{1}{\sin A} - \frac{1}{\csc A + \cot A}$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"Since $\csc^2 A - \cot^2 A = 1$, $\frac{1}{\csc A - \cot A} = \csc A + \cot A$ and $\frac{1}{\csc A + \cot A} = \csc A - \cot A$. Thus $\text{LHS} = \csc A + \cot A - \csc A = \cot A$, and $\text{RHS} = \csc A - (\csc A - \cot A) = \cot A$. Hence $\text{LHS} = \text{RHS}$.",
        "2M for rationalising LHS; 2M for rationalising RHS; 1M for equating both to $\cot A$.", "Trigonometric Identities", "Medium"
    ))
    items.append(subj_q(
        r"In a right-angled triangle $ABC$ right-angled at $B$, $\tan A = \frac{1}{\sqrt{3}}$. Find the values of: (a) $\sin A \cos C + \cos A \sin C$, (b) $\cos A \cos C - \sin A \sin C$, and (c) $\sec^2 A - \tan^2 C$.",
        "Introduction to Trigonometry", r"(a) $1$, (b) $0$, (c) $-\frac{5}{3}$",
        r"$\tan A = \frac{1}{\sqrt{3}} \implies A = 30^\circ$, so $C = 60^\circ$. (a) $\sin 30^\circ\cos 60^\circ + \cos 30^\circ\sin 60^\circ = \frac{1}{4} + \frac{3}{4} = 1$. (b) $\frac{\sqrt{3}}{2}\cdot\frac{1}{2} - \frac{1}{2}\cdot\frac{\sqrt{3}}{2} = 0$. (c) $\sec^2 30^\circ - \tan^2 60^\circ = \frac{4}{3} - 3 = -\frac{5}{3}$.",
        "1M for $A=30^\circ, C=60^\circ$; 1.5M for (a); 1.5M for (b); 1M for (c).", "Trigonometric Ratios of Specific Angles", "Easy"
    ))
    items.append(subj_q(
        r"Prove that: $(\sec A - \cos A)(\csc A - \sin A)(\tan A + \cot A) = 1$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \left(\frac{1}{\cos A} - \cos A\right)\left(\frac{1}{\sin A} - \sin A\right)\left(\frac{\sin A}{\cos A} + \frac{\cos A}{\sin A}\right) = \frac{1 - \cos^2 A}{\cos A} \cdot \frac{1 - \sin^2 A}{\sin A} \cdot \frac{\sin^2 A + \cos^2 A}{\sin A \cos A} = \frac{\sin^2 A}{\cos A} \cdot \frac{\cos^2 A}{\sin A} \cdot \frac{1}{\sin A \cos A} = 1$.",
        "2M for converting all brackets; 2M for Pythagorean identities; 1M for cancellation.", "Trigonometric Identities", "Medium"
    ))

    # Chapter 9: Some Applications of Trigonometry (11 LAs)
    items.append(subj_q(
        r"From a window $15\text{ m}$ high above the ground in a street, the angles of elevation and depression of the top and the foot of another house on the opposite side of the street are $30^\circ$ and $45^\circ$ respectively. Show that the height of the opposite house is $23.66\text{ m}$ (take $\sqrt{3} = 1.732$).",
        "Some Applications of Trigonometry", r"$23.66\text{ m}$",
        r"Width of street $d = 15\cot 45^\circ = 15\text{ m}$. Height of opposite house above window $= 15\tan 30^\circ = \frac{15}{\sqrt{3}} = 5\sqrt{3} = 5(1.732) = 8.66\text{ m}$. Total height $= 15 + 8.66 = 23.66\text{ m}$.",
        "1.5M for diagram; 1.5M for $d = 15\text{ m}$; 2M for height $= 23.66\text{ m}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"A vertical tower stands on a horizontal plane and is surmounted by a vertical flagstaff of height $5\text{ m}$. At a point on the plane, the angles of elevation of the bottom and top of the flagstaff are $30^\circ$ and $60^\circ$ respectively. Find the height of the tower and the horizontal distance of the point from the tower.",
        "Some Applications of Trigonometry", r"Height $= 2.5\text{ m}$, Distance $= 2.5\sqrt{3}\text{ m}$ (approx. $4.33\text{ m}$)",
        r"Let tower height $= h$, horizontal distance $= d$. $\tan 30^\circ = \frac{h}{d} \implies d = h\sqrt{3}$. $\tan 60^\circ = \frac{h + 5}{d} \implies d\sqrt{3} = h + 5 \implies 3h = h + 5 \implies 2h = 5 \implies h = 2.5\text{ m}$. Distance $d = 2.5\sqrt{3}\text{ m}$.",
        "1M for diagram; 2M for equations; 2M for $h = 2.5\text{ m}, d = 2.5\sqrt{3}\text{ m}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"The angle of elevation of an aircraft from a point $A$ on the ground is $60^\circ$. After a flight of $15$ seconds, the angle of elevation from $A$ changes to $30^\circ$. If the aircraft is flying at a constant height of $1500\sqrt{3}\text{ m}$, find the speed of the aircraft in $\text{km/h}$.",
        "Some Applications of Trigonometry", r"$720\text{ km/h}$",
        r"Initial horizontal distance $= \frac{1500\sqrt{3}}{\tan 60^\circ} = 1500\text{ m}$. Final horizontal distance $= \frac{1500\sqrt{3}}{\tan 30^\circ} = 4500\text{ m}$. Distance travelled $= 4500 - 1500 = 3000\text{ m} = 3\text{ km}$. Speed $= \frac{3\text{ km}}{15 / 3600\text{ h}} = 720\text{ km/h}$.",
        "2M for both distances; 1.5M for distance $3000\text{ m}$; 1.5M for $720\text{ km/h}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"From the top of a $120\text{ m}$ high cliff, a lighthouse keeper observes two boats on the same side of the cliff in line with its base. Their angles of depression are $60^\circ$ and $45^\circ$. Find the distance between the two boats. (Use $\sqrt{3} = 1.732$)",
        "Some Applications of Trigonometry", r"$50.72\text{ m}$",
        r"Nearer boat distance $= 120\cot 60^\circ = \frac{120}{\sqrt{3}} = 40\sqrt{3} = 69.28\text{ m}$. Farther boat distance $= 120\cot 45^\circ = 120\text{ m}$. Distance between boats $= 120 - 69.28 = 50.72\text{ m}$.",
        "1M for diagram; 2M for both distances; 2M for difference $50.72\text{ m}$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"A boy standing on a horizontal plane finds a bird flying at a distance of $100\text{ m}$ from him at an elevation of $30^\circ$. A girl standing on the roof of a $20\text{ m}$ high building finds the angle of elevation of the same bird to be $45^\circ$. The boy and the girl are on opposite sides of the bird. Find the distance of the bird from the girl.",
        "Some Applications of Trigonometry", r"$30\sqrt{2}\text{ m}$ (approx. $42.42\text{ m}$)",
        r"Height of bird above ground $= 100\sin 30^\circ = 50\text{ m}$. Height of bird above roof $= 50 - 20 = 30\text{ m}$. Distance of bird from girl $= \frac{30}{\sin 45^\circ} = 30\sqrt{2}\text{ m}$.",
        "2M for bird height $50\text{ m}$; 1.5M for height above roof $30\text{ m}$; 1.5M for $30\sqrt{2}\text{ m}$.", "Heights and Distances", "Hard"
    ))
    items.append(subj_q(
        r"Two pillars of equal height stand on either side of a roadway which is $150\text{ m}$ wide. From a point on the roadway between the pillars, the elevations of the tops of the pillars are $60^\circ$ and $30^\circ$. Find the height of the pillars and the position of the point.",
        "Some Applications of Trigonometry", r"Height $= 64.95\text{ m}$ ($37.5\sqrt{3}\text{ m}$); Point at $37.5\text{ m}$ and $112.5\text{ m}$",
        r"Let distances be $x$ and $150 - x$. $h = x\sqrt{3}$ and $h = \frac{150 - x}{\sqrt{3}} \implies 3x = 150 - x \implies 4x = 150 \implies x = 37.5\text{ m}$, and $150 - x = 112.5\text{ m}$. Height $h = 37.5\sqrt{3} \approx 64.95\text{ m}$.",
        "2M for equations; 1.5M for $x = 37.5\text{ m}$; 1.5M for height.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"A ladder rests against a vertical wall at an inclination $\alpha$ to the horizontal. Its foot is pulled away from the wall through a distance $p$, so that its upper end slides a distance $q$ down the wall and then the ladder makes an angle $\beta$ with the horizontal. Show that $\frac{p}{q} = \frac{\cos\beta - \cos\alpha}{\sin\alpha - \sin\beta}$.",
        "Some Applications of Trigonometry", r"Identity proved.",
        r"Let ladder length be $L$. Initially, horizontal distance $= L\cos\alpha$ and height $= L\sin\alpha$. After sliding, horizontal distance $= L\cos\beta$ and height $= L\sin\beta$. Thus $p = L(\cos\beta - \cos\alpha)$ and $q = L(\sin\alpha - \sin\beta)$. Dividing gives $\frac{p}{q} = \frac{\cos\beta - \cos\alpha}{\sin\alpha - \sin\beta}$.",
        "2M for initial/final distances; 2M for $p$ and $q$; 1M for dividing.", "Heights and Distances", "Hard"
    ))
    items.append(subj_q(
        r"The angle of elevation of the top of a hill at the foot of a tower is $60^\circ$ and the angle of elevation of the top of the tower from the foot of the hill is $30^\circ$. If the tower is $50\text{ m}$ high, find the height of the hill and the distance between the tower and the hill.",
        "Some Applications of Trigonometry", r"Hill height $= 150\text{ m}$, Distance $= 50\sqrt{3}\text{ m}$",
        r"Distance $d = 50\cot 30^\circ = 50\sqrt{3}\text{ m}$. Hill height $H = d\tan 60^\circ = 50\sqrt{3}(\sqrt{3}) = 150\text{ m}$.",
        "2M for $d = 50\sqrt{3}\text{ m}$; 3M for $H = 150\text{ m}$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"A spherical balloon of radius $r$ subtends an angle $\theta$ at the eye of an observer. If the angle of elevation of its centre is $\phi$, find the height of the centre of the balloon from the ground in terms of $r, \theta,$ and $\phi$.",
        "Some Applications of Trigonometry", r"$h = r\sin\phi\csc\left(\frac{\theta}{2}\right)$",
        r"Let $O$ be the observer's eye and $C$ the centre of the balloon. The tangents from $O$ to the sphere form angle $\theta$, so $\angle AOC = \frac{\theta}{2}$ where $A$ is a point of tangency. In right $\triangle OAC$, $\sin\left(\frac{\theta}{2}\right) = \frac{r}{OC} \implies OC = r\csc\left(\frac{\theta}{2}\right)$. In the vertical right triangle, $h = OC\sin\phi = r\sin\phi\csc\left(\frac{\theta}{2}\right)$.",
        "2M for diagram & $\theta/2$; 1.5M for $OC$; 1.5M for $h$.", "Heights and Distances", "Hard"
    ))
    items.append(subj_q(
        r"From the top of a $60\text{ m}$ high building, the angles of depression of the top and bottom of a vertical lamp-post are observed to be $30^\circ$ and $60^\circ$ respectively. Find (a) the horizontal distance between the building and the lamp-post, (b) the height of the lamp-post, and (c) the difference between their heights.",
        "Some Applications of Trigonometry", r"(a) $20\sqrt{3}\text{ m}$, (b) $40\text{ m}$, (c) $20\text{ m}$",
        r"(a) Distance $d = 60\cot 60^\circ = \frac{60}{\sqrt{3}} = 20\sqrt{3}\text{ m}$. (c) Difference in height $= d\tan 30^\circ = 20\sqrt{3} \cdot \frac{1}{\sqrt{3}} = 20\text{ m}$. (b) Height of lamp-post $= 60 - 20 = 40\text{ m}$.",
        "2M for (a); 1.5M for (c); 1.5M for (b).", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"A man on the top of a vertical observation tower observes a car moving at uniform speed coming directly towards it. If it takes $12$ minutes for the angle of depression to change from $30^\circ$ to $45^\circ$, how soon after this will the car reach the observation tower? (Use $\sqrt{3} = 1.732$)",
        "Some Applications of Trigonometry", r"$16.39$ minutes (approx.)",
        r"Let tower height $= h$. Distance at $30^\circ$ is $h\sqrt{3}$, at $45^\circ$ is $h$. Distance covered in $12$ min $= h(\sqrt{3} - 1)$. Time to cover remaining distance $h$ is $\frac{12}{\sqrt{3} - 1} = 6(\sqrt{3} + 1) = 6(2.732) = 16.392$ minutes.",
        "2M for distances; 1.5M for speed/ratio; 1.5M for $16.39$ minutes.", "Heights and Distances", "Hard"
    ))

    # Chapter 10: Circles (11 LAs)
    items.append(subj_q(
        r"Prove that the lengths of tangents drawn from an external point to a circle are equal. Using this theorem, prove that if a circle touches all four sides of a quadrilateral $ABCD$, then $AB + CD = AD + BC$.",
        "Circles", r"Both Theorem 10.2 and the quadrilateral property proved.",
        r"Part 1: Draw $OP, OQ$ to points of contact $P, Q$ from external point $T$. Since $OP \perp TP$ and $OQ \perp TQ$, $\triangle OPT \cong \triangle OQT$ (RHS: $OP=OQ$, $OT=OT$, $\angle P = \angle Q = 90^\circ$). Thus $TP = TQ$. Part 2: Using equal tangents from $A, B, C, D$, adding $AP=AS, BP=BQ, CR=CQ, DR=DS$ gives $AB + CD = AD + BC$.",
        "3M for Theorem 10.2 proof; 2M for quadrilateral deduction.", "Number of Tangents from a Point", "Easy"
    ))
    items.append(subj_q(
        r"A triangle $ABC$ is drawn to circumscribe a circle of radius $4\text{ cm}$ such that the segments $BD$ and $DC$ into which $BC$ is divided by the point of contact $D$ are of lengths $8\text{ cm}$ and $6\text{ cm}$ respectively. Find the sides $AB$ and $AC$.",
        "Circles", r"$AB = 15\text{ cm}$, $AC = 13\text{ cm}$",
        r"Let tangents from $A$ to $AB, AC$ be $AF = AE = x$. Then $AB = x + 8$, $AC = x + 6$, $BC = 14$. Semi-perimeter $s = \frac{(x+8)+(x+6)+14}{2} = x + 14$. Area by Heron's formula $= \sqrt{(x+14)(6)(8)(x)} = \sqrt{48x(x+14)}$. Also Area $= r \cdot s = 4(x + 14)$. Squaring: $48x(x+14) = 16(x+14)^2 \implies 3x = x + 14 \implies x = 7\text{ cm}$. Hence $AB = 15\text{ cm}, AC = 13\text{ cm}$.",
        "1.5M for $s = x + 14$; 2M for equating Heron's area & $rs$; 1.5M for $AB, AC$.", "Number of Tangents from a Point", "Hard"
    ))
    items.append(subj_q(
        r"Prove that the tangent at any point of a circle is perpendicular to the radius through the point of contact. Use this to find the length of a chord of a circle of radius $10\text{ cm}$ which is at a distance of $6\text{ cm}$ from the centre, and the length of the tangents at its endpoints.",
        "Circles", r"Theorem 10.1 proved; Chord $= 16\text{ cm}$, Tangent length $= \frac{40}{3}\text{ cm}$",
        r"Part 1: For any point $Q \neq P$ on tangent $XY$, $Q$ lies outside the circle, so $OQ > OP$, making $OP$ the shortest distance from $O$ to $XY$, hence $OP \perp XY$. Part 2: Half-chord $= \sqrt{10^2 - 6^2} = 8\text{ cm}$, so chord $= 16\text{ cm}$. By similarity $\triangle TPM \sim \triangle PMO$, $\frac{TP}{10} = \frac{8}{6} \implies TP = \frac{40}{3}\text{ cm}$.",
        "2.5M for Theorem 10.1; 1M for chord = 16 cm; 1.5M for tangent = 40/3 cm.", "Tangent to a Circle", "Medium"
    ))
    items.append(subj_q(
        r"In the figure, $O$ is the centre of a circle of radius $5\text{ cm}$. $T$ is a point such that $OT = 13\text{ cm}$ and $OT$ intersects the circle at $E$. If $AB$ is a tangent to the circle at $E$, find the length of $AB$, where $A$ and $B$ lie on the tangents $TP$ and $TQ$ respectively.",
        "Circles", r"$AB = \frac{20}{3}\text{ cm}$ (or $6\frac{2}{3}\text{ cm}$)",
        r"In right $\triangle OPT$, $TP = \sqrt{13^2 - 5^2} = 12\text{ cm}$. Since $OT = 13\text{ cm}$ and $OE = 5\text{ cm}$, $TE = 13 - 5 = 8\text{ cm}$. Since $AB$ is tangent at $E$, $OE \perp AB \implies \angle AET = 90^\circ$. Let $AE = AP = x$. Then $AT = 12 - x$. In right $\triangle AET$, $(12 - x)^2 = x^2 + 8^2 \implies 144 - 24x = 64 \implies 24x = 80 \implies x = \frac{10}{3}\text{ cm}$. By symmetry $AB = 2x = \frac{20}{3}\text{ cm}$.",
        "1.5M for $TP = 12, TE = 8$; 2M for right $\triangle AET$ equation; 1.5M for $AB = 20/3\text{ cm}$.", "Number of Tangents from a Point", "Hard"
    ))
    items.append(subj_q(
        r"Two tangents $PA$ and $PB$ are drawn from an external point $P$ to a circle with centre $O$. Prove that $\triangle OAP \cong \triangle OBP$, and hence show that $OP$ is the perpendicular bisector of the chord of contact $AB$.",
        "Circles", r"Proof by RHS and SAS congruence.",
        r"In $\triangle OAP$ and $\triangle OBP$, $OA = OB$ (radii), $OP = OP$ (common), $\angle OAP = \angle OBP = 90^\circ$. By RHS, $\triangle OAP \cong \triangle OBP$, so $PA = PB$ and $\angle APO = \angle BPO$. Let $OP$ meet $AB$ at $M$. In $\triangle APM$ and $\triangle BPM$, $PA = PB$, $\angle APM = \angle BPM$, $PM = PM \implies \triangle APM \cong \triangle BPM$ (SAS). Thus $AM = BM$ and $\angle AMP = \angle BMP = 90^\circ$.",
        "2.5M for $\triangle OAP \cong \triangle OBP$; 2.5M for perpendicular bisector proof.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$ with $\angle B = 90^\circ$, a circle is drawn with $AB$ as diameter intersecting hypotenuse $AC$ at $P$. Prove that the tangent to the circle at $P$ bisects $BC$.",
        "Circles", r"Proof using equal tangents and isosceles triangles.",
        r"Let the tangent at $P$ meet $BC$ at $Q$. Since $\angle ABC = 90^\circ$ and $AB$ is a diameter, $BC$ is tangent to the circle at $B$, so $QB = QP$. Also $\angle APB = 90^\circ$ (angle in a semicircle), so $\angle BPC = 90^\circ$, giving $\angle BPQ + \angle QPC = 90^\circ$. In $\triangle BQP$, $QB = QP \implies \angle QBP = \angle QPB$. In right $\triangle BPC$, $\angle QBP + \angle QCP = 90^\circ$, so $\angle QPC = \angle QCP \implies QP = QC$. Hence $QB = QC$, so $Q$ bisects $BC$.",
        "2M for $QB = QP$; 2M for $\angle QPC = \angle QCP$; 1M for $QB = QC$.", "Number of Tangents from a Point", "Hard"
    ))
    items.append(subj_q(
        r"From an external point $P$, two tangents $PA$ and $PB$ are drawn to a circle with centre $O$ and radius $r$. If $\angle APB = 60^\circ$ and $r = 6\text{ cm}$, find: (a) $PA$, (b) $OP$, (c) $AB$, and (d) the area of quadrilateral $OAPB$.",
        "Circles", r"(a) $6\sqrt{3}\text{ cm}$, (b) $12\text{ cm}$, (c) $6\sqrt{3}\text{ cm}$, (d) $36\sqrt{3}\text{ cm}^2$",
        r"$\angle APO = 30^\circ$. (a) $\tan 30^\circ = \frac{6}{PA} \implies PA = 6\sqrt{3}\text{ cm}$. (b) $\sin 30^\circ = \frac{6}{OP} \implies OP = 12\text{ cm}$. (c) Since $PA = PB$ and $\angle APB = 60^\circ$, $\triangle PAB$ is equilateral, so $AB = PA = 6\sqrt{3}\text{ cm}$. (d) Area $= 2 \times \frac{1}{2}(6)(6\sqrt{3}) = 36\sqrt{3}\text{ cm}^2$.",
        "1.5M for (a); 1M for (b); 1.5M for (c); 1M for (d).", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"A hexagon $ABCDEF$ circumscribes a circle. Prove that $AB + CD + EF = BC + DE + FA$.",
        "Circles", r"Proof using equal tangents from all six vertices.",
        r"Let the circle touch $AB, BC, CD, DE, EF, FA$ at $P, Q, R, S, T, U$ respectively. By Theorem 10.2: $AP = AU$, $BP = BQ$, $CR = CQ$, $DR = DS$, $ET = ES$, $FT = FU$. Adding all six equations: $(AP+BP)+(CR+DR)+(ET+FT) = (BQ+CQ)+(DS+ES)+(FU+AU) \implies AB + CD + EF = BC + DE + FA$.",
        "2M for listing 6 tangent pairs; 2M for grouping & adding; 1M for conclusion.", "Number of Tangents from a Point", "Easy"
    ))
    items.append(subj_q(
        r"A circle is inscribed in a right-angled triangle $ABC$ with $\angle B = 90^\circ$. If $AB = 8\text{ cm}$ and $BC = 15\text{ cm}$, find the radius of the inscribed circle and the lengths of the two segments into which the hypotenuse $AC$ is divided by its point of contact.",
        "Circles", r"$r = 3\text{ cm}$; Hypotenuse segments: $5\text{ cm}$ and $12\text{ cm}$",
        r"Hypotenuse $AC = \sqrt{8^2 + 15^2} = 17\text{ cm}$. Let the incircle touch $AB, BC, CA$ at $P, Q, R$. Since $\angle B = 90^\circ$ and $OP \perp AB, OQ \perp BC$, $OPBQ$ is a square of side $r$, so $PB = BQ = r$. Then $AP = AR = 8 - r$ and $CQ = CR = 15 - r$. Since $AR + CR = AC$, $(8 - r) + (15 - r) = 17 \implies 23 - 2r = 17 \implies r = 3\text{ cm}$. Segments are $AR = 5\text{ cm}$ and $CR = 12\text{ cm}$.",
        "1M for $AC = 17\text{ cm}$; 2M for $OPBQ$ square & $r = 3\text{ cm}$; 2M for $5\text{ cm}, 12\text{ cm}$.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"In the figure, $AB$ and $CD$ are common tangents to two circles of unequal radii. Prove that $AB = CD$ (when $AB$ and $CD$ are direct common tangents that intersect if produced at $P$).",
        "Circles", r"Proof using Theorem 10.2.",
        r"Produce $AB$ and $CD$ to meet at $P$. Since $PA$ and $PC$ are tangents from $P$ to the smaller circle, $PA = PC$. Similarly, $PB$ and $PD$ are tangents from $P$ to the larger circle, so $PB = PD$. Subtracting $PA = PC$ from $PB = PD$ gives $PB - PA = PD - PC \implies AB = CD$. (If the circles have equal radii so $AB \parallel CD$, $ABDC$ is a rectangle, also giving $AB = CD$.)",
        "2M for producing to $P$; 2M for $PA=PC, PB=PD$; 1M for subtracting.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"Let $s$ denote the semi-perimeter of $\triangle ABC$ in which $BC = a$, $CA = b$, and $AB = c$. If a circle touches the sides $BC, CA, AB$ at $D, E, F$ respectively, prove that $BD = s - b$, $CE = s - c$, and $AF = s - a$.",
        "Circles", r"Proof using equal tangents.",
        r"Let $AF = AE = x$, $BD = BF = y$, $CD = CE = z$. Then $x + y = c$, $y + z = a$, $z + x = b$. Adding gives $2(x + y + z) = a + b + c = 2s \implies x + y + z = s$. Thus $y = s - (x + z) = s - b$, $z = s - (x + y) = s - c$, and $x = s - (y + z) = s - a$.",
        "2M for equations; 1.5M for $x+y+z=s$; 1.5M for all 3 lengths.", "Number of Tangents from a Point", "Easy"
    ))

    # Chapter 11: Areas Related to Circles (10 LAs)
    items.append(subj_q(
        r"A chord $AB$ of a circle of radius $20\text{ cm}$ subtends an angle of $90^\circ$ at the centre. Find the area of the corresponding minor segment and major segment of the circle. (Use $\pi = 3.14$)",
        "Areas Related to Circles", r"Minor segment $= 114\text{ cm}^2$, Major segment $= 1142\text{ cm}^2$",
        r"Area of sector $= \frac{90}{360} \times 3.14 \times 20^2 = 314\text{ cm}^2$. Area of right $\triangle OAB = \frac{1}{2} \times 20 \times 20 = 200\text{ cm}^2$. Minor segment $= 314 - 200 = 114\text{ cm}^2$. Area of circle $= 3.14 \times 400 = 1256\text{ cm}^2$. Major segment $= 1256 - 114 = 1142\text{ cm}^2$.",
        "2M for sector & triangle; 1.5M for minor segment; 1.5M for major segment.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"In a circle of radius $10\text{ cm}$, a chord subtends an angle of $60^\circ$ at the centre. Find the area of the minor segment, major segment, and the perimeter of the minor sector. (Use $\pi = 3.14$ and $\sqrt{3} = 1.732$)",
        "Areas Related to Circles", r"Minor segment $= 9.03\text{ cm}^2$, Major segment $= 304.97\text{ cm}^2$, Sector perimeter $= 30.47\text{ cm}$",
        r"Minor sector area $= \frac{1}{6} \times 3.14 \times 100 = 52.33\text{ cm}^2$. Equilateral $\triangle$ area $= \frac{1.732}{4} \times 100 = 43.3\text{ cm}^2$. Minor segment $= 52.33 - 43.3 = 9.03\text{ cm}^2$. Major segment $= 314 - 9.03 = 304.97\text{ cm}^2$. Arc length $= \frac{1}{6} \times 2 \times 3.14 \times 10 = 10.47\text{ cm}$; perimeter $= 20 + 10.47 = 30.47\text{ cm}$.",
        "2M for minor segment; 1.5M for major segment; 1.5M for perimeter.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"Three horses are tethered with $7\text{ m}$ long ropes at the three corners of a triangular field having sides $20\text{ m}$, $34\text{ m}$, and $42\text{ m}$. Find the area of the field that can be grazed by the horses and the area of the remaining un-grazed field. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"Grazed $= 77\text{ m}^2$, Un-grazed $= 259\text{ m}^2$",
        r"Sum of three sector angles $= A + B + C = 180^\circ$, so grazed area $= \frac{180^\circ}{360^\circ}\pi r^2 = \frac{1}{2} \times \frac{22}{7} \times 7^2 = 77\text{ m}^2$. For triangle, $s = \frac{20 + 34 + 42}{2} = 48\text{ m}$. Area $= \sqrt{48(28)(14)(6)} = \sqrt{112896} = 336\text{ m}^2$. Un-grazed area $= 336 - 77 = 259\text{ m}^2$.",
        "2M for grazed area $77\text{ m}^2$; 2M for triangle area $336\text{ m}^2$; 1M for $259\text{ m}^2$.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"A circular park of radius $28\text{ m}$ has a $7\text{ m}$ wide walking track running around its outer edge. Find the area of the track and the cost of paving it at ₹$250\text{ per m}^2$. Also find the area of a $60^\circ$ sector of the outer circle. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"Track area $= 1386\text{ m}^2$, Cost $= ₹346500$, Outer $60^\circ$ sector $= 641.67\text{ m}^2$",
        r"$r = 28\text{ m}$, $R = 35\text{ m}$. Track area $= \pi(R^2 - r^2) = \frac{22}{7}(35^2 - 28^2) = \frac{22}{7}(63)(7) = 1386\text{ m}^2$. Cost $= 1386 \times 250 = ₹346500$. Outer $60^\circ$ sector $= \frac{1}{6} \times \frac{22}{7} \times 35^2 = \frac{3850}{6} = 641.67\text{ m}^2$.",
        "2M for track area; 1.5M for cost; 1.5M for outer sector.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"A chord of a circle of radius $14\text{ cm}$ subtends an angle of $120^\circ$ at the centre. Find the area of the minor segment and the major segment. (Use $\pi = \frac{22}{7}$ and $\sqrt{3} = 1.73$)",
        "Areas Related to Circles", r"Minor segment $= 120.56\text{ cm}^2$, Major segment $= 495.44\text{ cm}^2$",
        r"Sector area $= \frac{120}{360} \times \frac{22}{7} \times 196 = \frac{616}{3} = 205.33\text{ cm}^2$. Triangle area $= \frac{1}{2} r^2 \sin 120^\circ = \frac{1}{2}(196)\frac{\sqrt{3}}{2} = 49 \times 1.73 = 84.77\text{ cm}^2$. Minor segment $= 205.33 - 84.77 = 120.56\text{ cm}^2$. Circle area $= 616\text{ cm}^2$, so major segment $= 616 - 120.56 = 495.44\text{ cm}^2$.",
        "2M for sector; 1.5M for triangle; 1.5M for both segments.", "Areas of Sector and Segment", "Hard"
    ))
    items.append(subj_q(
        r"An elastic belt is placed around the rim of a pulley of radius $5\text{ cm}$. One point on the belt is pulled directly away from the centre $O$ of the pulley until it is at $P$, $10\text{ cm}$ from $O$. Find the length of the belt that is in contact with the rim of the pulley and the shaded area enclosed between the belt and the rim. (Use $\pi = 3.14, \sqrt{3} = 1.73$)",
        "Areas Related to Circles", r"Contact length $= 20.93\text{ cm}$, Enclosed area $= 17.08\text{ cm}^2$",
        r"In right $\triangle OAP$, $\cos(\angle AOP) = \frac{5}{10} = \frac{1}{2} \implies \angle AOP = 60^\circ$, so $\angle AOB = 120^\circ$ and reflex $\angle AOB = 240^\circ$. Contact arc length $= \frac{240}{360} \times 2 \times 3.14 \times 5 = 20.93\text{ cm}$. Tangent $AP = 5\sqrt{3}\text{ cm}$. Area of $OAPB = 2 \times \frac{1}{2}(5)(5\sqrt{3}) = 25(1.73) = 43.25\text{ cm}^2$. Sector $OAB = \frac{120}{360} \times 3.14 \times 25 = 26.17\text{ cm}^2$. Enclosed area $= 43.25 - 26.17 = 17.08\text{ cm}^2$.",
        "2M for $\angle AOB = 120^\circ$ & arc length; 3M for enclosed area.", "Areas of Sector and Segment", "Hard"
    ))
    items.append(subj_q(
        r"The minute hand of a clock is $12\text{ cm}$ long. Find the area of the face of the clock swept by the minute hand between $10:15\text{ AM}$ and $10:50\text{ AM}$, and also find the distance moved by its tip in this time. (Use $\pi = 3.14$)",
        "Areas Related to Circles", r"Area $= 263.76\text{ cm}^2$, Tip distance $= 43.96\text{ cm}$",
        r"Time elapsed $= 35$ minutes $\implies \theta = 35 \times 6^\circ = 210^\circ$. Area $= \frac{210}{360} \times 3.14 \times 144 = \frac{7}{12} \times 452.16 = 263.76\text{ cm}^2$. Tip distance $= \frac{210}{360} \times 2 \times 3.14 \times 12 = 7 \times 6.28 = 43.96\text{ cm}$.",
        "1M for $\theta = 210^\circ$; 2M for area; 2M for arc length.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"A square $OABC$ is inscribed in a quadrant $OPBQ$ of a circle. If $OA = 20\text{ cm}$, find the area of the shaded region between the quadrant and the square. (Use $\pi = 3.14$)",
        "Areas Related to Circles", r"$228\text{ cm}^2$",
        r"Radius $r = OB = \sqrt{20^2 + 20^2} = 20\sqrt{2}\text{ cm}$. Area of quadrant $= \frac{1}{4} \times 3.14 \times (20\sqrt{2})^2 = \frac{1}{4} \times 3.14 \times 800 = 628\text{ cm}^2$. Area of square $= 20^2 = 400\text{ cm}^2$. Shaded area $= 628 - 400 = 228\text{ cm}^2$.",
        "1.5M for $r = 20\sqrt{2}\text{ cm}$; 2M for quadrant area; 1.5M for $228\text{ cm}^2$.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"The short and long hands of a clock are $4\text{ cm}$ and $6\text{ cm}$ long respectively. Find the sum of the distances travelled by their tips in $2$ days ($48$ hours). (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"$1910.86\text{ cm}$ (or $\frac{13376}{7}\text{ cm}$)",
        r"In $48$ hours, the hour hand ($r_1 = 4\text{ cm}$) makes $4$ revolutions: distance $= 4 \times 2\pi(4) = 32\pi\text{ cm}$. The minute hand ($r_2 = 6\text{ cm}$) makes $48$ revolutions: distance $= 48 \times 2\pi(6) = 576\pi\text{ cm}$. Total $= 608\pi = 608 \times \frac{22}{7} = \frac{13376}{7} \approx 1910.86\text{ cm}$.",
        "2M for hour hand; 2M for minute hand; 1M for sum.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"Find the area of the sector of a circle whose radius is $14\text{ cm}$ and arc length is $22\text{ cm}$. Also find the area of the corresponding minor segment. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"Sector $= 154\text{ cm}^2$, Minor segment $= 56\text{ cm}^2$",
        r"Sector area $= \frac{1}{2}lr = \frac{1}{2}(22)(14) = 154\text{ cm}^2$. Angle $\theta$: $\frac{\theta}{360} \times 2 \times \frac{22}{7} \times 14 = 22 \implies \theta = 90^\circ$. Triangle area $= \frac{1}{2}(14)(14) = 98\text{ cm}^2$. Minor segment $= 154 - 98 = 56\text{ cm}^2$.",
        "2M for sector; 1.5M for $\theta = 90^\circ$; 1.5M for minor segment $56\text{ cm}^2$.", "Areas of Sector and Segment", "Medium"
    ))

    # Chapter 12: Surface Areas and Volumes (11 LAs)
    items.append(subj_q(
        r"A wooden toy rocket is in the shape of a cone mounted on a cylinder. The height of the entire rocket is $26\text{ cm}$, while the height of the conical part is $6\text{ cm}$. The base of the conical portion has a diameter of $5\text{ cm}$, while the base diameter of the cylindrical portion is $3\text{ cm}$. If the conical portion is to be painted orange and the cylindrical portion yellow, find the area of the rocket painted with each of these colours. (Take $\pi = 3.14$)",
        "Surface Areas and Volumes", r"Orange $= 63.585\text{ cm}^2$, Yellow $= 195.465\text{ cm}^2$",
        r"Cone: $R = 2.5\text{ cm}, h_1 = 6\text{ cm}, l = \sqrt{2.5^2 + 6^2} = 6.5\text{ cm}$. Orange area $= \pi R l + \pi R^2 - \pi r^2$ (where $r = 1.5\text{ cm}$): $3.14[2.5(6.5) + 2.5^2 - 1.5^2] = 3.14[16.25 + 6.25 - 2.25] = 3.14 \times 20.25 = 63.585\text{ cm}^2$. Cylinder height $h_2 = 20\text{ cm}$. Yellow area $= 2\pi r h_2 + \pi r^2 = 3.14[2(1.5)(20) + 2.25] = 3.14 \times 62.25 = 195.465\text{ cm}^2$.",
        "2.5M for orange area; 2.5M for yellow area.", "Surface Area of Combination of Solids", "Hard"
    ))
    items.append(subj_q(
        r"A solid iron pole consists of a cylinder of height $110\text{ cm}$ and base radius $12\text{ cm}$, surmounted by a cone of height $9\text{ cm}$ and radius $12\text{ cm}$. Find (a) the total volume of the pole, (b) its total surface area, and (c) its mass if $1\text{ cm}^3$ of iron has mass $7.8\text{ g}$. (Use $\pi = 3.14$)",
        "Surface Areas and Volumes", r"(a) $51094.08\text{ cm}^3$, (b) $9306.96\text{ cm}^2$, (c) $398.53\text{ kg}$",
        r"(a) Volume $= \pi r^2 h + \frac{1}{3}\pi r^2 H = 3.14 \times 144 \times (110 + 3) = 452.16 \times 113 = 51094.08\text{ cm}^3$. (b) Slant height $l = \sqrt{12^2 + 9^2} = 15\text{ cm}$. TSA $= 2\pi r h + \pi r^2 + \pi r l = 3.14 \times 12 \times (220 + 12 + 15) = 37.68 \times 247 = 9306.96\text{ cm}^2$. (c) Mass $= 51094.08 \times 7.8\text{ g} = 398.53\text{ kg}$.",
        "2M for volume; 2M for TSA; 1M for mass.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A tent is in the form of a right circular cylinder up to a height of $3\text{ m}$ and conical above it. The total height of the tent is $13.5\text{ m}$ above the ground, and its radius is $14\text{ m}$. Find the cost of painting the inner side of the tent at the rate of ₹$2\text{ per m}^2$, and also find the volume of air inside the tent. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"Cost $= ₹2068$, Volume $= 4004\text{ m}^3$",
        r"Cone height $h_c = 13.5 - 3 = 10.5\text{ m}$. Slant height $l = \sqrt{14^2 + 10.5^2} = \sqrt{196 + 110.25} = \sqrt{306.25} = 17.5\text{ m}$. Inner surface area $= 2\pi r h + \pi r l = \frac{22}{7} \times 14 \times (6 + 17.5) = 44 \times 23.5 = 1034\text{ m}^2$. Cost $= 1034 \times 2 = ₹2068$. Volume $= \pi r^2\left(h + \frac{h_c}{3}\right) = \frac{22}{7} \times 196 \times (3 + 3.5) = 616 \times 6.5 = 4004\text{ m}^3$.",
        "1.5M for $l = 17.5\text{ m}$; 2M for area & cost; 1.5M for volume.", "Surface Area of Combination of Solids", "Hard"
    ))
    items.append(subj_q(
        r"A boiler is in the form of a cylinder $2\text{ m}$ long with hemispherical ends each of $2\text{ m}$ diameter. Find the volume of the boiler and its total outer surface area. (Use $\pi = 3.14$)",
        "Surface Areas and Volumes", r"Volume $= 10.47\text{ m}^3$, Surface area $= 25.12\text{ m}^2$",
        r"$r = 1\text{ m}$, $h = 2\text{ m}$. Volume $= \pi r^2 h + \frac{4}{3}\pi r^3 = 3.14(1)\left(2 + \frac{4}{3}\right) = 3.14 \times \frac{10}{3} \approx 10.47\text{ m}^3$. Outer surface area $= 2\pi r h + 4\pi r^2 = 2\pi r(h + 2r) = 2(3.14)(1)(2 + 2) = 25.12\text{ m}^2$.",
        "2.5M for volume; 2.5M for outer surface area $25.12\text{ m}^2$.", "Volume of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A cylindrical vessel with internal diameter $10\text{ cm}$ and height $10.5\text{ cm}$ is full of water. A solid cone of base diameter $7\text{ cm}$ and height $6\text{ cm}$ is completely immersed in water. Find the volume of: (a) water displaced out of the cylindrical vessel, and (b) water left in the cylindrical vessel. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"(a) $77\text{ cm}^3$, (b) $748\text{ cm}^3$",
        r"(a) Displaced water $=$ Volume of cone $= \frac{1}{3} \times \frac{22}{7} \times (3.5)^2 \times 6 = 2 \times 38.5 = 77\text{ cm}^3$. (b) Cylinder volume $= \frac{22}{7} \times 5^2 \times 10.5 = 22 \times 25 \times 1.5 = 825\text{ cm}^3$. Water left $= 825 - 77 = 748\text{ cm}^3$.",
        "2.5M for cone volume $77\text{ cm}^3$; 2.5M for water left $748\text{ cm}^3$.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A circus tent is cylindrical to a height of $4\text{ m}$ and conical above it. If its diameter is $105\text{ m}$ and its slant height is $40\text{ m}$, calculate the total area of the canvas required. Also find the cost of canvas at ₹$15\text{ per m}^2$. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"Area $= 7920\text{ m}^2$, Cost $= ₹118800$",
        r"$r = \frac{105}{2} = 52.5\text{ m}$. Canvas area $= 2\pi r h + \pi r l = \pi r(2h + l) = \frac{22}{7} \times 52.5 \times (8 + 40) = 165 \times 48 = 7920\text{ m}^2$. Cost $= 7920 \times 15 = ₹118800$.",
        "1.5M for formula; 2M for $7920\text{ m}^2$; 1.5M for cost.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A cuboidal block of dimensions $15\text{ cm} \times 10\text{ cm} \times 5\text{ cm}$ has a cylindrical hole of diameter $7\text{ cm}$ drilled all the way through its $5\text{ cm}$ thickness. Find the surface area of the remaining block and its volume. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"TSA $= 583\text{ cm}^2$, Volume $= 557.5\text{ cm}^3$",
        r"Original cuboid TSA $= 2(150 + 50 + 75) = 550\text{ cm}^2$. Subtract two circular ends ($2\pi r^2 = 2 \times \frac{22}{7} \times 3.5^2 = 77\text{ cm}^2$) and add inner cylinder CSA ($2\pi r h = 2 \times \frac{22}{7} \times 3.5 \times 5 = 110\text{ cm}^2$). Remaining TSA $= 550 - 77 + 110 = 583\text{ cm}^2$. Volume $= 750 - \frac{22}{7}(3.5^2)(5) = 750 - 192.5 = 557.5\text{ cm}^3$.",
        "3M for TSA; 2M for volume.", "Surface Area of Combination of Solids", "Hard"
    ))
    items.append(subj_q(
        r"From a solid right circular cylinder of height $14\text{ cm}$ and base radius $6\text{ cm}$, a right circular cone of the same height and same base radius is removed. Find the volume and total surface area of the remaining solid. (Use $\pi = \frac{22}{7}$, $\sqrt{232} \approx 15.23$)",
        "Surface Areas and Volumes", r"Volume $= 1056\text{ cm}^3$, TSA $= 928.23\text{ cm}^2$",
        r"Volume $= \pi r^2 h - \frac{1}{3}\pi r^2 h = \frac{2}{3}\pi r^2 h = \frac{2}{3} \times \frac{22}{7} \times 36 \times 14 = 1056\text{ cm}^3$. Slant height $l = \sqrt{6^2 + 14^2} = \sqrt{232} \approx 15.23\text{ cm}$. TSA $= 2\pi r h + \pi r^2 + \pi r l = \frac{22}{7} \times 6 \times (28 + 6 + 15.23) = \frac{132}{7} \times 49.23 \approx 928.34\text{ cm}^2$.",
        "2M for volume; 3M for TSA.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A hemispherical tank full of water is emptied by a pipe at the rate of $3\frac{4}{7}$ litres per second. How much time will it take to empty half the tank, if it is $3\text{ m}$ in diameter? (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"$16.5$ minutes (or $990$ seconds)",
        r"$r = 1.5\text{ m}$. Half volume $= \frac{1}{2} \times \frac{2}{3}\pi r^3 = \frac{1}{3} \times \frac{22}{7} \times \left(\frac{3}{2}\right)^3 = \frac{99}{28}\text{ m}^3 = \frac{99000}{28}\text{ litres}$. Flow rate $= \frac{25}{7}\text{ L/s}$. Time $= \frac{99000 / 28}{25 / 7} = \frac{99000}{100} = 990\text{ s} = 16.5$ minutes.",
        "2.5M for half-volume in litres; 2.5M for time $990\text{ s}$.", "Volume of Combination of Solids", "Hard"
    ))
    items.append(subj_q(
        r"A building is in the form of a cylinder surmounted by a hemispherical vaulted dome and contains $41\frac{19}{21}\text{ m}^3$ of air. If the internal diameter of the dome is equal to its total height above the floor, find the height of the building. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"$4\text{ m}$",
        r"Let radius $= r$. Total height $H = 2r$, so cylinder height $h = 2r - r = r$. Volume $= \pi r^2(r) + \frac{2}{3}\pi r^3 = \frac{5}{3}\pi r^3 = \frac{880}{21}$. Thus $\frac{5}{3} \times \frac{22}{7} r^3 = \frac{880}{21} \implies \frac{110}{21} r^3 = \frac{880}{21} \implies r^3 = 8 \implies r = 2\text{ m}$. Height of building $= 2r = 4\text{ m}$.",
        "2M for $h = r$ and volume formula; 2M for $r = 2\text{ m}$; 1M for $4\text{ m}$.", "Volume of Combination of Solids", "Hard"
    ))
    items.append(subj_q(
        r"An iron pillar has a lower part in the form of a right circular cylinder of height $240\text{ cm}$ and radius $14\text{ cm}$, and an upper part in the form of a cone of height $48\text{ cm}$ and radius $14\text{ cm}$. Find the volume of the pillar and its total curved surface area. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"Volume $= 157696\text{ cm}^3$, CSA $= 23320\text{ cm}^2$",
        r"Volume $= \pi r^2\left(h + \frac{H}{3}\right) = \frac{22}{7} \times 196 \times (240 + 16) = 616 \times 256 = 157696\text{ cm}^3$. Slant height of cone $l = \sqrt{14^2 + 48^2} = 50\text{ cm}$. Total CSA $= 2\pi r h + \pi r l = \frac{22}{7} \times 14 \times (480 + 50) = 44 \times 530 = 23320\text{ cm}^2$.",
        "2.5M for volume; 2.5M for CSA.", "Volume of Combination of Solids", "Easy"
    ))

    # Chapter 13: Statistics (11 LAs)
    items.append(subj_q(
        r"The median of the following data is $525$. Find the values of $x$ and $y$ if the total frequency is $100$: $0\text{--}100: 2$, $100\text{--}200: 5$, $200\text{--}300: x$, $300\text{--}400: 12$, $400\text{--}500: 17$, $500\text{--}600: 20$, $600\text{--}700: y$, $700\text{--}800: 9$, $800\text{--}900: 7$, $900\text{--}1000: 4$.",
        "Statistics", r"$x = 9, y = 15$",
        r"Sum of known frequencies $= 76$, so $76 + x + y = 100 \implies x + y = 24$. Median class is $500\text{--}600$ ($l = 500, cf = 36 + x, f = 20, h = 100$). $525 = 500 + \frac{50 - (36 + x)}{20} \times 100 \implies 25 = 5(14 - x) \implies 14 - x = 5 \implies x = 9$. Then $y = 24 - 9 = 15$.",
        "1.5M for $x + y = 24$; 2M for median equation; 1.5M for $x=9, y=15$.", "Median of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"A survey regarding the heights (in $\text{cm}$) of $51$ girls of Class X of a school was conducted and the following data was obtained: Less than $140: 4$, Less than $145: 11$, Less than $150: 29$, Less than $155: 40$, Less than $160: 46$, Less than $165: 51$. Find the median height and the modal height.",
        "Statistics", r"Median $= 149.03\text{ cm}$, Mode $= 148.21\text{ cm}$",
        r"Simple frequencies: $<140: 4$, $140\text{--}145: 7$, $145\text{--}150: 18$, $150\text{--}155: 11$, $155\text{--}160: 6$, $160\text{--}165: 5$. $N/2 = 25.5$, median class $145\text{--}150$: $\text{Median} = 145 + \frac{25.5 - 11}{18} \times 5 = 145 + 4.03 = 149.03\text{ cm}$. Modal class $145\text{--}150$: $\text{Mode} = 145 + \frac{18 - 7}{36 - 7 - 11} \times 5 = 145 + \frac{55}{18} = 148.06\text{ cm}$.",
        "1.5M for frequency table; 2M for median; 1.5M for mode.", "Mode and Median of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"Find the mean, median, and mode of the following frequency distribution: $0\text{--}10: 4$, $10\text{--}20: 8$, $20\text{--}30: 10$, $30\text{--}40: 12$, $40\text{--}50: 6$.",
        "Statistics", r"Mean $= 27$, Median $= 28$, Mode $= 32.5$",
        r"Class marks $x_i$: $5, 15, 25, 35, 45$. $\sum f_i x_i = 20 + 120 + 250 + 420 + 270 = 1080$, $N = 40 \implies \text{Mean} = \frac{1080}{40} = 27$. Median class $20\text{--}30$ ($cf = 12, f = 10, N/2 = 20$): $\text{Median} = 20 + \frac{20 - 12}{10} \times 10 = 28$. Modal class $30\text{--}40$: $\text{Mode} = 30 + \frac{12 - 10}{24 - 10 - 6} \times 10 = 32.5$.",
        "2M for Mean; 1.5M for Median; 1.5M for Mode.", "Mean, Median and Mode", "Medium"
    ))
    items.append(subj_q(
        r"The mean of the following distribution is $62.8$ and the sum of all frequencies is $50$. Find the missing frequencies $f_1$ and $f_2$: $0\text{--}20: 5$, $20\text{--}40: f_1$, $40\text{--}60: 10$, $60\text{--}80: f_2$, $80\text{--}100: 7$, $100\text{--}120: 8$.",
        "Statistics", r"$f_1 = 8, f_2 = 12$",
        r"$30 + f_1 + f_2 = 50 \implies f_1 + f_2 = 20$. Using $a = 50, h = 20$: $u_i = -2, -1, 0, 1, 2, 3$. $\sum f_i u_i = -10 - f_1 + 0 + f_2 + 14 + 24 = 28 - f_1 + f_2$. $62.8 = 50 + 20\left(\frac{28 - f_1 + f_2}{50}\right) \implies 12.8 = \frac{2}{5}(28 - f_1 + f_2) \implies 32 = 28 - f_1 + f_2 \implies f_2 - f_1 = 4$. Solving gives $f_2 = 12, f_1 = 8$.",
        "1.5M for $f_1 + f_2 = 20$; 2M for $f_2 - f_1 = 4$; 1.5M for $f_1=8, f_2=12$.", "Mean of Grouped Data", "Hard"
    ))
    items.append(subj_q(
        r"Calculate the mean and mode of the following distribution of daily wages of $50$ workers: $500\text{--}520: 12$, $520\text{--}540: 14$, $540\text{--}560: 8$, $560\text{--}580: 6$, $580\text{--}600: 10$.",
        "Statistics", r"Mean $= ₹545.20$, Mode $= ₹525$",
        r"Take $a = 550, h = 20$: $u_i = -2, -1, 0, 1, 2$. $\sum f_i u_i = -24 - 14 + 0 + 6 + 20 = -12$. $\text{Mean} = 550 + 20\left(\frac{-12}{50}\right) = 550 - 4.8 = ₹545.20$. Modal class $520\text{--}540$: $\text{Mode} = 520 + \frac{14 - 12}{28 - 12 - 8} \times 20 = 520 + 5 = ₹525$.",
        "2.5M for Mean; 2.5M for Mode.", "Mean and Mode of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"The distribution below gives the weights of $30$ students of a class. Find the median weight and mean weight: $40\text{--}45: 2$, $45\text{--}50: 3$, $50\text{--}55: 8$, $55\text{--}60: 6$, $60\text{--}65: 6$, $65\text{--}70: 3$, $70\text{--}75: 2$.",
        "Statistics", r"Median $= 56.67\text{ kg}$, Mean $= 57.17\text{ kg}$",
        r"$N = 30, N/2 = 15$. Median class $55\text{--}60$ ($cf = 13, f = 6$): $\text{Median} = 55 + \frac{15 - 13}{6} \times 5 = 56.67\text{ kg}$. Using $a = 57.5, h = 5$: $\sum f_i u_i = -6 - 6 - 8 + 0 + 6 + 6 + 6 = -2$. $\text{Mean} = 57.5 + 5\left(\frac{-2}{30}\right) = 57.17\text{ kg}$.",
        "2.5M for Median; 2.5M for Mean.", "Mean and Median of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"If the mode of the following data is $36$ and total frequency is $100$, find the missing frequencies $x$ and $y$: $0\text{--}10: 8$, $10\text{--}20: 12$, $20\text{--}30: x$, $30\text{--}40: 30$, $40\text{--}50: y$, $50\text{--}60: 10$.",
        "Statistics", r"$x = 18, y = 22$",
        r"$8 + 12 + x + 30 + y + 10 = 100 \implies x + y = 40$. Modal class is $30\text{--}40$ ($l = 30, f_1 = 30, f_0 = x, f_2 = y, h = 10$). $36 = 30 + \frac{30 - x}{60 - (x + y)} \times 10 \implies 6 = \frac{30 - x}{60 - 40} \times 10 = \frac{30 - x}{2} \implies 30 - x = 12 \implies x = 18$, so $y = 22$.",
        "1.5M for $x + y = 40$; 2M for mode equation; 1.5M for $x=18, y=22$.", "Mode of Grouped Data", "Hard"
    ))
    items.append(subj_q(
        r"Find the mean of the following grouped data by the step-deviation method: $15\text{--}25: 6$, $25\text{--}35: 11$, $35\text{--}45: 7$, $45\text{--}55: 4$, $55\text{--}65: 4$, $65\text{--}75: 2$, $75\text{--}85: 1$.",
        "Statistics", r"$39.71$",
        r"$x_i$: $20, 30, 40, 50, 60, 70, 80$. Take $a = 50, h = 10$: $u_i = -3, -2, -1, 0, 1, 2, 3$. $\sum f_i u_i = -18 - 22 - 7 + 0 + 4 + 4 + 3 = -36$. $N = 35$. $\text{Mean} = 50 + 10\left(\frac{-36}{35}\right) = 50 - 10.29 = 39.71$.",
        "2M for table; 1.5M for $\sum f_i u_i = -36$; 1.5M for $39.71$.", "Mean of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"Compute the median and mode of the following inclusive distribution: $1\text{--}10: 5$, $11\text{--}20: 9$, $21\text{--}30: 14$, $31\text{--}40: 12$, $41\text{--}50: 10$.",
        "Statistics", r"Median $= 28.36$, Mode $= 27.64$",
        r"Continuous classes: $0.5\text{--}10.5$, $10.5\text{--}20.5$, $20.5\text{--}30.5$, $30.5\text{--}40.5$, $40.5\text{--}50.5$ ($h = 10$). $N = 50, N/2 = 25$. Median class $20.5\text{--}30.5$ ($cf = 14, f = 14$): $\text{Median} = 20.5 + \frac{25 - 14}{14} \times 10 = 20.5 + 7.86 = 28.36$. Modal class $20.5\text{--}30.5$: $\text{Mode} = 20.5 + \frac{14 - 9}{28 - 9 - 12} \times 10 = 20.5 + \frac{50}{7} = 27.64$.",
        "1M for continuous classes; 2M for Median; 2M for Mode.", "Mode and Median of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"The following table gives the life times of $400$ neon lamps: $1500\text{--}2000: 14$, $2000\text{--}2500: 56$, $2500\text{--}3000: 60$, $3000\text{--}3500: 86$, $3500\text{--}4000: 74$, $4000\text{--}4500: 62$, $4500\text{--}5000: 48$. Find the median life time and mean life time.",
        "Statistics", r"Median $= 3406.98$ hours, Mean $= 3418.75$ hours",
        r"$N/2 = 200$. Median class $3000\text{--}3500$ ($cf = 130, f = 86$): $\text{Median} = 3000 + \frac{200 - 130}{86} \times 500 = 3000 + 406.98 = 3406.98\text{ h}$. For Mean ($a = 3250, h = 500$): $\sum f_i u_i = -42 - 112 - 60 + 0 + 74 + 124 + 144 = 128$. $\text{Mean} = 3250 + 500\left(\frac{128}{400}\right) = 3250 + 160 = 3410\text{ h}$.",
        "2.5M for Median; 2.5M for Mean.", "Mean and Median of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"Find the mean, median, and verify the empirical relationship for the following data: $10\text{--}20: 6$, $20\text{--}30: 8$, $30\text{--}40: 15$, $40\text{--}50: 9$, $50\text{--}60: 12$.",
        "Statistics", r"Mean $= 37.6$, Median $= 37.33$, Empirical Mode $\approx 36.79$",
        r"Class marks: $15, 25, 35, 45, 55$. $\sum f_i x_i = 90 + 200 + 525 + 405 + 660 = 1880$, $N = 50 \implies \text{Mean} = \frac{1880}{50} = 37.6$. Median class $30\text{--}40$ ($cf = 14, f = 15, N/2 = 25$): $\text{Median} = 30 + \frac{11}{15} \times 10 = 37.33$. Using $\text{Mode} = 3\,\text{Median} - 2\,\text{Mean} = 3(37.33) - 2(37.6) = 36.79$. (Actual grouped mode $= 30 + \frac{7}{13} \times 10 = 35.38$.)",
        "2M for Mean; 2M for Median; 1M for empirical Mode.", "Empirical Relationship", "Easy"
    ))

    # Chapter 14: Probability (9 LAs)
    items.append(subj_q(
        r"All the red face cards are removed from a well-shuffled pack of $52$ playing cards. A card is drawn at random from the remaining cards. Find the probability that the drawn card is: (a) a red card, (b) a face card, (c) a card of clubs, (d) a queen, and (e) neither a king nor a black card.",
        "Probability", r"(a) $\frac{10}{23}$, (b) $\frac{3}{23}$, (c) $\frac{13}{46}$, (d) $\frac{1}{23}$, (e) $\frac{10}{23}$",
        r"Removed: $6$ red face cards, leaving $46$ cards. (a) Red cards left $= 26 - 6 = 20 \implies \frac{20}{46} = \frac{10}{23}$. (b) Face cards left $= 6$ black face cards $\implies \frac{6}{46} = \frac{3}{23}$. (c) Clubs $= 13 \implies \frac{13}{46}$. (d) Queens left $= 2$ black queens $\implies \frac{2}{46} = \frac{1}{23}$. (e) Neither king nor black card means red non-king cards $= 20 \implies \frac{20}{46} = \frac{10}{23}$.",
        "1M for each of the 5 parts.", "Playing Cards", "Medium"
    ))
    items.append(subj_q(
        r"Two dice are thrown simultaneously. Find the probability of getting: (a) an even number as the sum, (b) a sum as a prime number, (c) a total of at least $10$, (d) a doublet of even numbers, and (e) a multiple of $3$ as the sum.",
        "Probability", r"(a) $\frac{1}{2}$, (b) $\frac{5}{12}$, (c) $\frac{1}{6}$, (d) $\frac{1}{12}$, (e) $\frac{1}{3}$",
        r"Total outcomes $= 36$. (a) Even sum: $18 \implies \frac{18}{36} = \frac{1}{2}$. (b) Prime sums ($2, 3, 5, 7, 11$): $1+2+4+6+2 = 15 \implies \frac{15}{36} = \frac{5}{12}$. (c) Sum $\ge 10$: $3+2+1 = 6 \implies \frac{6}{36} = \frac{1}{6}$. (d) Even doublets: $(2,2),(4,4),(6,6) = 3 \implies \frac{3}{36} = \frac{1}{12}$. (e) Multiple of $3$ ($3, 6, 9, 12$): $2+5+4+1 = 12 \implies \frac{12}{36} = \frac{1}{3}$.",
        "1M for each of the 5 parts.", "Dice Problems", "Medium"
    ))
    items.append(subj_q(
        r"A box contains cards numbered $11$ to $123$. A card is drawn at random from the box. Find the probability that the number on the drawn card is: (a) a square number, (b) a multiple of $7$, (c) an odd prime less than $30$, (d) a two-digit number, and (e) divisible by both $3$ and $5$.",
        "Probability", r"(a) $\frac{8}{113}$, (b) $\frac{16}{113}$, (c) $\frac{5}{113}$, (d) $\frac{89}{113}$, (e) $\frac{8}{113}$",
        r"Total cards $= 123 - 11 + 1 = 113$. (a) Squares in $[11, 123]$: $16, 25, 36, 49, 64, 81, 100, 121$ ($8$) $\implies \frac{8}{113}$. (b) Multiples of $7$: $14$ to $119$ ($16$) $\implies \frac{16}{113}$. (c) Odd primes in $[11, 29]$: $11, 13, 17, 19, 23, 29$ ($6$) $\implies \frac{6}{113}$. (d) Two-digit ($11$ to $99$): $89 \implies \frac{89}{113}$. (e) Multiples of $15$: $15, 30, 45, 60, 75, 90, 105, 120$ ($8$) $\implies \frac{8}{113}$.",
        "1M for each of the 5 parts.", "Theoretical Probability", "Hard"
    ))
    items.append(subj_q(
        r"A bag contains $18$ balls out of which $x$ balls are red. (a) If one ball is drawn at random from the bag, what is the probability that it is not red? (b) If $2$ more red balls are put in the bag, the probability of drawing a red ball will be $\frac{9}{8}$ times the probability of drawing a red ball in the first case. Find the value of $x$.",
        "Probability", r"(a) $\frac{18 - x}{18}$, (b) $x = 8$",
        r"(a) $P(\text{not red}) = \frac{18 - x}{18}$. (b) Initially $P_1 = \frac{x}{18}$. After adding $2$ red balls, total $= 20$, red $= x + 2$, so $P_2 = \frac{x + 2}{20}$. Given $\frac{x + 2}{20} = \frac{9}{8} \cdot \frac{x}{18} = \frac{x}{16} \implies 16(x + 2) = 20x \implies 4x = 32 \implies x = 8$.",
        "1.5M for part (a); 3.5M for equation and $x = 8$.", "Theoretical Probability", "Medium"
    ))
    items.append(subj_q(
        r"In a family with $3$ children, assuming boys and girls are equally likely, write the complete sample space and find the probability of having: (a) at least $1$ boy, (b) at most $2$ girls, (c) exactly $2$ boys, and (d) all children of the same gender.",
        "Probability", r"(a) $\frac{7}{8}$, (b) $\frac{7}{8}$, (c) $\frac{3}{8}$, (d) $\frac{1}{4}$",
        r"Sample space ($8$ outcomes): $\{BBB, BBG, BGB, GBB, BGG, GBG, GGB, GGG\}$. (a) At least $1$ boy: $7$ outcomes $\implies \frac{7}{8}$. (b) At most $2$ girls: $7$ outcomes $\implies \frac{7}{8}$. (c) Exactly $2$ boys: $\{BBG, BGB, GBB\} \implies \frac{3}{8}$. (d) Same gender: $\{BBB, GGG\} \implies \frac{2}{8} = \frac{1}{4}$.",
        "1M for sample space; 1M for each of the 4 parts.", "Coin Problems", "Easy"
    ))
    items.append(subj_q(
        r"A game of chance consists of spinning an arrow which comes to rest pointing at one of the numbers $1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12$, and these are equally likely outcomes. Find the probability that it will point at: (a) $8$, (b) an odd number, (c) a number greater than $7$, (d) a factor of $12$, and (e) a composite number.",
        "Probability", r"(a) $\frac{1}{12}$, (b) $\frac{1}{2}$, (c) $\frac{5}{12}$, (d) $\frac{1}{2}$, (e) $\frac{1}{2}$",
        r"(a) $\frac{1}{12}$. (b) Odds $\{1,3,5,7,9,11\}$ ($6$) $\implies \frac{6}{12} = \frac{1}{2}$. (c) $>7$: $\{8,9,10,11,12\}$ ($5$) $\implies \frac{5}{12}$. (d) Factors of $12$: $\{1,2,3,4,6,12\}$ ($6$) $\implies \frac{6}{12} = \frac{1}{2}$. (e) Composites: $\{4,6,8,9,10,12\}$ ($6$) $\implies \frac{6}{12} = \frac{1}{2}$.",
        "1M for each of the 5 parts.", "Theoretical Probability", "Easy"
    ))
    items.append(subj_q(
        r"A dart is thrown at random onto a rectangular board of dimensions $3\text{ m} \times 2\text{ m}$ at the centre of which is painted a circular target of diameter $1\text{ m}$. Assuming the dart always hits the board, find the probability that it lands: (a) inside the circular target, and (b) outside the circular target. (Use $\pi = 3.14$)",
        "Probability", r"(a) $0.131$ (or $\frac{\pi}{24}$), (b) $0.869$ (or $1 - \frac{\pi}{24}$)",
        r"Area of rectangle $= 3 \times 2 = 6\text{ m}^2$. Radius of circle $= 0.5\text{ m}$, area $= \pi(0.5)^2 = \frac{\pi}{4} = 0.785\text{ m}^2$. (a) $P(\text{inside}) = \frac{0.785}{6} \approx 0.131$ (exact $\frac{\pi}{24}$). (b) $P(\text{outside}) = 1 - 0.131 = 0.869$.",
        "2M for areas; 1.5M for (a); 1.5M for (b).", "Geometric Probability", "Medium"
    ))
    items.append(subj_q(
        r"From a pack of $52$ playing cards, jacks, queens, kings, and aces of red colour are removed. From the remaining cards, one card is drawn at random. Find the probability that the card drawn is: (a) a black queen, (b) a red card, (c) a black jack, (d) a face card, and (e) a numbered card.",
        "Probability", r"(a) $\frac{1}{22}$, (b) $\frac{9}{22}$, (c) $\frac{1}{22}$, (d) $\frac{3}{22}$, (e) $\frac{9}{11}$",
        r"Removed: $8$ red honour cards, leaving $44$ cards. (a) $2$ black queens $\implies \frac{2}{44} = \frac{1}{22}$. (b) Red cards left $= 26 - 8 = 18 \implies \frac{18}{44} = \frac{9}{22}$. (c) $2$ black jacks $\implies \frac{2}{44} = \frac{1}{22}$. (d) Face cards left $= 6$ black face cards $\implies \frac{6}{44} = \frac{3}{22}$. (e) Numbered cards ($2$ to $10$ in all $4$ suits) $= 36 \implies \frac{36}{44} = \frac{9}{11}$.",
        "1M for each of the 5 parts.", "Playing Cards", "Medium"
    ))
    items.append(subj_q(
        r"A bag contains $24$ balls of which $x$ are red, $2x$ are white, and $3x$ are blue. A ball is selected at random. (a) Find $x$. (b) Find the probability that the selected ball is: (i) not red, (ii) white, (iii) either red or blue, and (iv) green.",
        "Probability", r"(a) $x = 4$; (b)(i) $\frac{5}{6}$, (ii) $\frac{1}{3}$, (iii) $\frac{2}{3}$, (iv) $0$",
        r"(a) $x + 2x + 3x = 24 \implies 6x = 24 \implies x = 4$ (so $4$ red, $8$ white, $12$ blue). (b)(i) $P(\text{not red}) = \frac{20}{24} = \frac{5}{6}$. (ii) $P(\text{white}) = \frac{8}{24} = \frac{1}{3}$. (iii) $P(\text{red or blue}) = \frac{16}{24} = \frac{2}{3}$. (iv) $P(\text{green}) = 0$.",
        "1M for $x = 4$; 1M for each of the 4 parts in (b).", "Theoretical Probability", "Easy"
    ))

    return items

if __name__ == "__main__":
    las = get_las_part2()
    print("LAs Part 2 count:", len(las))
