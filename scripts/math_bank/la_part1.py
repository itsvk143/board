from math_bank.math_helpers import subj_q

def get_las_part1():
    items = []

    # Chapter 1: Real Numbers (8 LAs)
    items.append(subj_q(
        r"(a) Prove that $\sqrt{7}$ is an irrational number. (b) Using part (a), prove that $4 - 3\sqrt{7}$ is also irrational.",
        "Real Numbers", r"Proof by contradiction for both parts.",
        r"(a) Suppose $\sqrt{7} = \frac{p}{q}$ where $p, q$ are coprime integers ($q \neq 0$). Squaring gives $7q^2 = p^2$, so $7 \mid p^2 \implies 7 \mid p$. Writing $p = 7k$, we get $7q^2 = 49k^2 \implies q^2 = 7k^2 \implies 7 \mid q$, contradicting $\gcd(p, q) = 1$. Thus $\sqrt{7}$ is irrational. (b) If $4 - 3\sqrt{7} = r$ (rational), then $\sqrt{7} = \frac{4 - r}{3}$, which is rational, a contradiction. Hence $4 - 3\sqrt{7}$ is irrational.",
        "3M for proving $\sqrt{7}$ irrational; 2M for proving $4 - 3\sqrt{7}$ irrational.", "Irrational Numbers", "Medium"
    ))
    items.append(subj_q(
        r"A school library is organising $312$ Physics books, $260$ Chemistry books, and $156$ Mathematics books into equal-sized bundles by subject without mixing subjects. (a) Find the maximum number of books in each bundle. (b) How many total bundles are formed? (c) Verify $\text{HCF}(312, 260) \times \text{LCM}(312, 260) = 312 \times 260$.",
        "Real Numbers", r"(a) $52$ books/bundle, (b) $14$ bundles, (c) $52 \times 1560 = 81120$",
        r"(a) $312 = 2^3 \times 3 \times 13$, $260 = 2^2 \times 5 \times 13$, $156 = 2^2 \times 3 \times 13$. $\text{HCF} = 2^2 \times 13 = 52$. (b) Bundles $= \frac{312}{52} + \frac{260}{52} + \frac{156}{52} = 6 + 5 + 3 = 14$. (c) $\text{LCM}(312, 260) = 2^3 \times 3 \times 5 \times 13 = 1560$. $52 \times 1560 = 81120 = 312 \times 260$.",
        "2M for HCF = 52; 1.5M for 14 bundles; 1.5M for LCM & product verification.", "HCF and LCM", "Medium"
    ))
    items.append(subj_q(
        r"(a) Prove that $\sqrt{11}$ is irrational. (b) Show that $\frac{2\sqrt{11} + 5}{3}$ cannot be a rational number.",
        "Real Numbers", r"Proof by contradiction.",
        r"(a) Assume $\sqrt{11} = \frac{a}{b}$ with $\gcd(a, b) = 1, b \neq 0$. Then $a^2 = 11b^2 \implies 11 \mid a \implies a = 11m \implies 11b^2 = 121m^2 \implies b^2 = 11m^2 \implies 11 \mid b$, contradicting coprimality. (b) If $\frac{2\sqrt{11} + 5}{3} = q \in \mathbb{Q}$, then $\sqrt{11} = \frac{3q - 5}{2} \in \mathbb{Q}$, contradicting (a).",
        "3M for $\sqrt{11}$ irrationality; 2M for part (b).", "Irrational Numbers", "Medium"
    ))
    items.append(subj_q(
        r"Three automated sprinklers in a botanical park activate every $24$ minutes, $36$ minutes, and $54$ minutes respectively. (a) If all three start together at $6:00\text{ AM}$, when will they next activate simultaneously? (b) How many times in total do they activate together from $6:00\text{ AM}$ to $6:00\text{ PM}$ (inclusive)? (c) Find the smallest $5$-digit number divisible by $24, 36,$ and $54$.",
        "Real Numbers", r"(a) $9:36\text{ AM}$, (b) $4$ times, (c) $10152$",
        r"(a) $\text{LCM}(24, 36, 54) = 2^3 \times 3^3 = 216\text{ min} = 3\text{ hr } 36\text{ min}$. Next time $= 9:36\text{ AM}$. (b) From $6:00\text{ AM}$ to $6:00\text{ PM}$ is $720\text{ min}$: $\lfloor 720 / 216 \rfloor + 1 = 3 + 1 = 4$ times ($6:00, 9:36, 1:12, 4:48$). (c) $10000 = 216 \times 46 + 64$, so smallest $5$-digit multiple $= 216 \times 47 = 10152$.",
        "2M for LCM & 9:36 AM; 1.5M for 4 times; 1.5M for 10152.", "HCF and LCM", "Hard"
    ))
    items.append(subj_q(
        r"(a) Explain why $12^n$ cannot end with the digit $0$ or $5$ for any natural number $n$. (b) Factorise $4095$ into prime factors and find the smallest natural number by which $4095$ must be multiplied to make it a perfect square.",
        "Real Numbers", r"(a) Prime factors of $12^n$ are only $2$ and $3$ (no $5$). (b) $4095 = 3^2 \times 5 \times 7 \times 13$; multiplier $= 455$",
        r"(a) $12^n = (2^2 \times 3)^n = 2^{2n} \times 3^n$. Since $5$ is absent, $12^n$ is never divisible by $5$ or $10$, so it cannot end with $0$ or $5$. (b) $4095 = 9 \times 455 = 3^2 \times 5 \times 7 \times 13$. To pair the unpaired primes $5, 7, 13$, multiply by $5 \times 7 \times 13 = 455$.",
        "2M for part (a); 1.5M for prime factorisation; 1.5M for multiplier 455.", "Fundamental Theorem of Arithmetic", "Medium"
    ))
    items.append(subj_q(
        r"Prove that $\sqrt{p} + \sqrt{q}$ is irrational, where $p$ and $q$ are distinct prime numbers.",
        "Real Numbers", r"Proof by contradiction.",
        r"Assume $\sqrt{p} + \sqrt{q} = r$ is rational ($r > 0$). Then $\sqrt{p} = r - \sqrt{q}$. Squaring: $p = r^2 + q - 2r\sqrt{q} \implies \sqrt{q} = \frac{r^2 + q - p}{2r}$. Since $p, q, r$ are rational and $r \neq 0$, the RHS is rational, implying $\sqrt{q}$ is rational. However, for any prime $q$, $\sqrt{q}$ is irrational (if $\sqrt{q} = a/b$ with $\gcd(a, b) = 1$, $q \mid a$ and $q \mid b$, contradiction). Hence $\sqrt{p} + \sqrt{q}$ is irrational.",
        "2M for isolating $\sqrt{q}$; 2M for proving $\sqrt{q}$ irrational for prime $q$; 1M for conclusion.", "Irrational Numbers", "Hard"
    ))
    items.append(subj_q(
        r"The LCM of two numbers is $9$ times their HCF, and the sum of their LCM and HCF is $500$. (a) Find the HCF and LCM. (b) If one of the numbers is $100$, find the other number. (c) Find the prime factorisation of both numbers.",
        "Real Numbers", r"(a) $\text{HCF} = 50$, $\text{LCM} = 450$; (b) $225$; (c) $100 = 2^2 \times 5^2$, $225 = 3^2 \times 5^2$",
        r"(a) Let $\text{HCF} = h$, $\text{LCM} = 9h$. $h + 9h = 500 \implies 10h = 500 \implies h = 50$, $\text{LCM} = 450$. (b) Other number $= \frac{50 \times 450}{100} = 225$. (c) $100 = 2^2 \times 5^2$ and $225 = 3^2 \times 5^2$.",
        "2M for HCF and LCM; 1.5M for other number; 1.5M for prime factorisations.", "HCF and LCM", "Medium"
    ))
    items.append(subj_q(
        r"Find the largest positive integer that divides $445$, $572$, and $699$ leaving remainders $4$, $5$, and $6$ respectively. Also find the LCM of the three exact multiples obtained after subtracting the remainders.",
        "Real Numbers", r"Largest divisor $= 63$; $\text{LCM} = 39690$",
        r"Subtracting remainders: $445 - 4 = 441 = 3^2 \times 7^2$; $572 - 5 = 567 = 3^4 \times 7$; $699 - 6 = 693 = 3^2 \times 7 \times 11$. $\text{HCF} = 3^2 \times 7 = 63$. $\text{LCM} = 3^4 \times 7^2 \times 11 = 81 \times 49 \times 11 = 43659$? Let's compute: $81 \times 49 = 3969$; $3969 \times 11 = 43659$.",
        "1.5M for subtracting remainders & prime factors; 1.5M for HCF = 63; 2M for LCM = 43659.", "HCF and LCM", "Hard"
    ))

    # Chapter 2: Polynomials (9 LAs)
    items.append(subj_q(
        r"Find the zeroes of the quadratic polynomial $p(x) = 6x^2 - 13x + 6$, verify the relationship between its zeroes and coefficients, and form a new quadratic polynomial whose zeroes are the reciprocals of the zeroes of $p(x)$.",
        "Polynomials", r"Zeroes: $\frac{3}{2}, \frac{2}{3}$; New polynomial: $6x^2 - 13x + 6$",
        r"$6x^2 - 9x - 4x + 6 = (2x - 3)(3x - 2) = 0 \implies x = \frac{3}{2}, \frac{2}{3}$. Sum $= \frac{3}{2} + \frac{2}{3} = \frac{13}{6} = -\frac{-13}{6}$; Product $= \frac{3}{2} \cdot \frac{2}{3} = 1 = \frac{6}{6}$. Since the zeroes are reciprocals of each other, the new polynomial has the same zeroes $\frac{2}{3}, \frac{3}{2}$, giving $6x^2 - 13x + 6$.",
        "2M for zeroes; 1.5M for verification; 1.5M for new polynomial.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of $f(x) = 3x^2 - 5x - 2$, find the values of: (a) $\alpha^2 + \beta^2$, (b) $\frac{1}{\alpha^2} + \frac{1}{\beta^2}$, and (c) $\alpha^3 + \beta^3$.",
        "Polynomials", r"(a) $\frac{37}{9}$, (b) $\frac{37}{4}$, (c) $\frac{215}{27}$",
        r"$\alpha + \beta = \frac{5}{3}$, $\alpha\beta = -\frac{2}{3}$. (a) $\alpha^2 + \beta^2 = \frac{25}{9} - 2\left(-\frac{2}{3}\right) = \frac{37}{9}$. (b) $\frac{\alpha^2 + \beta^2}{(\alpha\beta)^2} = \frac{37/9}{4/9} = \frac{37}{4}$. (c) $\alpha^3 + \beta^3 = \left(\frac{5}{3}\right)^3 - 3\left(-\frac{2}{3}\right)\left(\frac{5}{3}\right) = \frac{125}{27} + \frac{10}{3} = \frac{215}{27}$.",
        "1M for $\alpha+\beta, \alpha\beta$; 1M for (a); 1.5M for (b); 1.5M for (c).", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of $p(x) = 2x^2 - 7x + 3$, form a quadratic polynomial whose zeroes are $\alpha^2$ and $\beta^2$.",
        "Polynomials", r"$4x^2 - 37x + 9$",
        r"$\alpha + \beta = \frac{7}{2}$, $\alpha\beta = \frac{3}{2}$. New sum $S = \alpha^2 + \beta^2 = \frac{49}{4} - 3 = \frac{37}{4}$. New product $P = (\alpha\beta)^2 = \frac{9}{4}$. Polynomial $= k\left(x^2 - \frac{37}{4}x + \frac{9}{4}\right)$. Setting $k = 4$ gives $4x^2 - 37x + 9$.",
        "1M for $\alpha+\beta, \alpha\beta$; 2M for $S$ and $P$; 2M for polynomial.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"Find the zeroes of $p(x) = 4\sqrt{3}x^2 + 5x - 2\sqrt{3}$ and verify the relationship between its zeroes and coefficients.",
        "Polynomials", r"Zeroes: $\frac{\sqrt{3}}{4}, -\frac{2}{\sqrt{3}}$",
        r"$4\sqrt{3}x^2 + 8x - 3x - 2\sqrt{3} = 4x(\sqrt{3}x + 2) - \sqrt{3}(\sqrt{3}x + 2) = (4x - \sqrt{3})(\sqrt{3}x + 2) = 0 \implies x = \frac{\sqrt{3}}{4}, -\frac{2}{\sqrt{3}}$. Sum $= \frac{3 - 8}{4\sqrt{3}} = -\frac{5}{4\sqrt{3}} = -\frac{b}{a}$. Product $= -\frac{2}{4} = -\frac{1}{2} = \frac{-2\sqrt{3}}{4\sqrt{3}} = \frac{c}{a}$.",
        "2M for factorisation; 1M for zeroes; 2M for verification.", "Relationship between Zeroes and Coefficients", "Hard"
    ))
    items.append(subj_q(
        r"If the sum of the squares of the zeroes of $f(x) = x^2 - 8x + k$ is $40$, find $k$. Also find the zeroes of the polynomial for this value of $k$.",
        "Polynomials", r"$k = 12$; Zeroes: $6, 2$",
        r"$\alpha + \beta = 8$, $\alpha\beta = k$. $\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = 64 - 2k = 40 \implies 2k = 24 \implies k = 12$. Solving $x^2 - 8x + 12 = 0 \implies (x - 6)(x - 2) = 0 \implies x = 6, 2$.",
        "2.5M for finding $k = 12$; 2.5M for finding zeroes $6, 2$.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of $x^2 - 3x - 10$, form a quadratic polynomial whose zeroes are $\frac{\alpha}{\beta}$ and $\frac{\beta}{\alpha}$.",
        "Polynomials", r"$10x^2 + 29x + 10$",
        r"$\alpha + \beta = 3$, $\alpha\beta = -10$. New sum $S = \frac{\alpha^2 + \beta^2}{\alpha\beta} = \frac{9 - 2(-10)}{-10} = -\frac{29}{10}$. New product $P = \frac{\alpha}{\beta} \cdot \frac{\beta}{\alpha} = 1$. Polynomial $= 10\left(x^2 + \frac{29}{10}x + 1\right) = 10x^2 + 29x + 10$.",
        "1M for $\alpha+\beta, \alpha\beta$; 2M for $S$ and $P$; 2M for polynomial.", "Relationship between Zeroes and Coefficients", "Hard"
    ))
    items.append(subj_q(
        r"Find the values of $a$ and $b$ if $\frac{2}{3}$ and $-3$ are the zeroes of $ax^2 + 7x + b$. Also find a quadratic polynomial whose zeroes are $a + b$ and $a - b$.",
        "Polynomials", r"$a = 3, b = -6$; New polynomial: $x^2 - 6x - 27$",
        r"Sum $= \frac{2}{3} - 3 = -\frac{7}{3} = -\frac{7}{a} \implies a = 3$. Product $= -2 = \frac{b}{3} \implies b = -6$. New zeroes are $a + b = -3$ and $a - b = 9$. Sum $= 6$, product $= -27$, giving $x^2 - 6x - 27$.",
        "2.5M for $a, b$; 2.5M for new polynomial.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"For what value of $k$ does the polynomial $p(x) = x^2 - (k + 6)x + 2(2k - 1)$ have the sum of its zeroes equal to half of their product? For that $k$, find the zeroes of $p(x)$.",
        "Polynomials", r"$k = 7$; Zeroes: $\frac{13 \pm \sqrt{65}}{2}$",
        r"Sum $= k + 6$, Product $= 2(2k - 1)$. Given $k + 6 = \frac{1}{2}[2(2k - 1)] = 2k - 1 \implies k = 7$. Then $p(x) = x^2 - 13x + 26$. Using the quadratic formula, zeroes are $x = \frac{13 \pm \sqrt{169 - 104}}{2} = \frac{13 \pm \sqrt{65}}{2}$.",
        "2.5M for $k = 7$; 2.5M for zeroes.", "Zeroes of a Polynomial", "Hard"
    ))
    items.append(subj_q(
        r"(a) Draw or describe the shape of the graph of $y = x^2 - 4x + 3$, state the coordinates of its vertex and its $x$- and $y$-intercepts. (b) How many zeroes does $y = x^2 + 2x + 5$ have? Justify.",
        "Polynomials", r"(a) Upward parabola, vertex $(2, -1)$, $x$-intercepts $(1, 0), (3, 0)$, $y$-intercept $(0, 3)$; (b) $0$ real zeroes",
        r"(a) $y = (x - 2)^2 - 1$ opens upwards with vertex $(2, -1)$. At $y = 0$, $(x-1)(x-3)=0 \implies (1,0), (3,0)$. At $x = 0$, $y = 3 \implies (0, 3)$. (b) For $x^2 + 2x + 5 = (x+1)^2 + 4 > 0$, discriminant $D = 4 - 20 = -16 < 0$, so the graph never intersects the $x$-axis and has $0$ real zeroes.",
        "3M for part (a); 2M for part (b).", "Geometrical Meaning of Zeroes", "Medium"
    ))

    # Chapter 3: Pair of Linear Equations in Two Variables (11 LAs)
    items.append(subj_q(
        r"Solve the following system of linear equations graphically: $x - y + 1 = 0$ and $3x + 2y - 12 = 0$. Determine the coordinates of the vertices of the triangle formed by these lines and the $x$-axis, and calculate its area.",
        "Pair of Linear Equations in Two Variables", r"Solution $(2, 3)$; Vertices $(-1, 0), (4, 0), (2, 3)$; Area $= 7.5\text{ sq. units}$",
        r"Line $1$: meets $x$-axis at $(-1, 0)$ and $y$-axis at $(0, 1)$. Line $2$: meets $x$-axis at $(4, 0)$ and $y$-axis at $(0, 6)$. Intersection: $y = x + 1 \implies 3x + 2(x + 1) = 12 \implies 5x = 10 \implies x = 2, y = 3$. Base on $x$-axis $= 4 - (-1) = 5$ units, height $= 3$ units. Area $= \frac{1}{2} \times 5 \times 3 = 7.5\text{ sq. units}$.",
        "2M for table of points/graph; 1.5M for vertices; 1.5M for area = 7.5.", "Graphical Method and Consistency", "Medium"
    ))
    items.append(subj_q(
        r"A motorboat travels $30\text{ km}$ upstream and $44\text{ km}$ downstream in $10$ hours. In $13$ hours, it can travel $40\text{ km}$ upstream and $55\text{ km}$ downstream. Determine the speed of the stream and that of the boat in still water.",
        "Pair of Linear Equations in Two Variables", r"Boat $= 8\text{ km/h}$, Stream $= 3\text{ km/h}$",
        r"Let boat speed $= x$, stream $= y$. Put $u = \frac{1}{x - y}, v = \frac{1}{x + y}$. Then $30u + 44v = 10$ and $40u + 55v = 13$. Eliminating $u$: $120u + 176v = 40$ and $120u + 165v = 39 \implies 11v = 1 \implies v = \frac{1}{11}$, so $u = \frac{1}{5}$. Thus $x + y = 11$ and $x - y = 5 \implies x = 8\text{ km/h}, y = 3\text{ km/h}$.",
        "1.5M for equations; 2M for $u, v$; 1.5M for $x=8, y=3$.", "Word Problems", "Hard"
    ))
    items.append(subj_q(
        r"A railway half-ticket costs half the full fare, but the reservation charges are the same on a half-ticket as on a full ticket. One reserved first-class ticket from city A to city B costs ₹$2530$. Also, one reserved first-class ticket and one reserved first-class half-ticket from A to B cost ₹$3810$. Find the full first-class fare and the reservation charges for one ticket.",
        "Pair of Linear Equations in Two Variables", r"Full fare $= ₹2500$, Reservation charge $= ₹30$",
        r"Let full fare $= x$ and reservation charge $= y$. $x + y = 2530$, and $(x + y) + \left(\frac{x}{2} + y\right) = 3810 \implies \frac{x}{2} + y = 3810 - 2530 = 1280$. Subtracting gives $\frac{x}{2} = 1250 \implies x = 2500$, and $y = 30$.",
        "2M for framing equations; 2M for solving $x = 2500$; 1M for $y = 30$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Places $P$ and $Q$ are $100\text{ km}$ apart on a highway. One car starts from $P$ and another from $Q$ at the same time. If the cars travel in the same direction at different speeds, they meet in $5$ hours. If they travel towards each other, they meet in $1$ hour. What are the speeds of the two cars?",
        "Pair of Linear Equations in Two Variables", r"$60\text{ km/h}$ and $40\text{ km/h}$",
        r"Let speeds be $x > y\text{ km/h}$. Same direction: $5(x - y) = 100 \implies x - y = 20$. Opposite direction: $1(x + y) = 100 \implies x + y = 100$. Adding gives $2x = 120 \implies x = 60\text{ km/h}$, and $y = 40\text{ km/h}$.",
        "2M for equations; 1.5M for $x = 60$; 1.5M for $y = 40$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"The area of a rectangle gets reduced by $9$ square units if its length is reduced by $5$ units and breadth is increased by $3$ units. If we increase the length by $3$ units and the breadth by $2$ units, the area increases by $67$ square units. Find the dimensions of the rectangle.",
        "Pair of Linear Equations in Two Variables", r"Length $= 17$ units, Breadth $= 9$ units",
        r"$(l - 5)(b + 3) = lb - 9 \implies 3l - 5b = 6$. $(l + 3)(b + 2) = lb + 67 \implies 2l + 3b = 61$. Multiplying first by $3$ and second by $5$: $9l - 15b = 18$ and $10l + 15b = 305$. Adding gives $19l = 323 \implies l = 17$, and $b = 9$.",
        "2M for two equations; 1.5M for $l = 17$; 1.5M for $b = 9$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"A two-digit number is obtained by either multiplying the sum of the digits by $8$ and then subtracting $5$, or by multiplying the difference of the digits by $16$ and then adding $3$. Find the number (consider both cases if needed, and state the valid two-digit number).",
        "Pair of Linear Equations in Two Variables", r"$83$",
        r"Let number be $10x + y$. $10x + y = 8(x + y) - 5 \implies 2x - 7y = -5$. Case 1 ($x \ge y$): $10x + y = 16(x - y) + 3 \implies 6x - 17y = -3$. Multiplying first by $3$: $6x - 21y = -15$. Subtracting gives $4y = 12 \implies y = 3, x = 8$, number $= 83$. Case 2 ($y > x$): $10x + y = 16(y - x) + 3 \implies 26x - 15y = 3$, which gives non-integer digits ($y = 136/152$). Valid number is $83$.",
        "2M for equations; 2M for solving Case 1 ($83$); 1M for checking Case 2.", "Word Problems", "Hard"
    ))
    items.append(subj_q(
        r"Solve the system graphically: $2x + y = 6$ and $2x - y + 2 = 0$. Find the ratio of the areas of the two triangles formed by the lines with the $x$-axis and the $y$-axis respectively.",
        "Pair of Linear Equations in Two Variables", r"Solution $(1, 4)$; Ratio of areas $= 4 : 1$",
        r"Intersection: adding gives $4x = 4 \implies x = 1, y = 4$. With $x$-axis: $x$-intercepts are $(3, 0)$ and $(-1, 0)$, base $= 4$, height $= 4$, Area$_1 = \frac{1}{2}(4)(4) = 8$. With $y$-axis: $y$-intercepts are $(0, 6)$ and $(0, 2)$, base $= 4$, height $= 1$, Area$_2 = \frac{1}{2}(4)(1) = 2$. Ratio $= 8 : 2 = 4 : 1$.",
        "2M for $(1, 4)$; 2M for both areas; 1M for ratio $4:1$.", "Graphical Method and Consistency", "Hard"
    ))
    items.append(subj_q(
        r"$8$ women and $12$ men can finish an embroidery work together in $10$ days, while $6$ women and $8$ men can finish it in $14$ days. Find the time taken by $1$ woman alone to finish the work, and also that taken by $1$ man alone.",
        "Pair of Linear Equations in Two Variables", r"$1$ woman: $140$ days, $1$ man: $280$ days",
        r"Let $1$ woman take $x$ days and $1$ man take $y$ days. $\frac{8}{x} + \frac{12}{y} = \frac{1}{10}$ and $\frac{6}{x} + \frac{8}{y} = \frac{1}{14}$. Put $u = \frac{1}{x}, v = \frac{1}{y}$: $8u + 12v = \frac{1}{10}$ and $6u + 8v = \frac{1}{14}$. Multiply first by $2$ and second by $3$: $16u + 24v = \frac{1}{5}$, $18u + 24v = \frac{3}{14}$. Subtracting: $2u = \frac{3}{14} - \frac{1}{5} = \frac{1}{70} \implies u = \frac{1}{140} \implies x = 140$. Then $v = \frac{1}{280} \implies y = 280$.",
        "1.5M for equations; 2M for solving $u, v$; 1.5M for $140, 280$ days.", "Word Problems", "Hard"
    ))
    items.append(subj_q(
        r"Roohi travels $300\text{ km}$ to her home partly by train and partly by bus. She takes $4$ hours if she travels $60\text{ km}$ by train and the remaining by bus. If she travels $100\text{ km}$ by train and the remaining by bus, she takes $10$ minutes longer. Find the speed of the train and the bus separately.",
        "Pair of Linear Equations in Two Variables", r"Train $= 60\text{ km/h}$, Bus $= 80\text{ km/h}$",
        r"Let train speed $= x$, bus speed $= y$. $\frac{60}{x} + \frac{240}{y} = 4$ and $\frac{100}{x} + \frac{200}{y} = \frac{25}{6}$. Let $u = \frac{1}{x}, v = \frac{1}{y}$: $15u + 60v = 1$ and $24u + 48v = 1$. Multiplying by $4$ and $5$: $60u + 240v = 4$ and $120u + 240v = 5 \implies 60u = 1 \implies x = 60\text{ km/h}$. Then $60v = \frac{3}{4} \implies v = \frac{1}{80} \implies y = 80\text{ km/h}$.",
        "1.5M for equations; 2M for $u, v$; 1.5M for $60, 80\text{ km/h}$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"In a cyclic quadrilateral $ABCD$, $\angle A = (2x + 4)^\circ$, $\angle B = (y + 3)^\circ$, $\angle C = (2y + 10)^\circ$, and $\angle D = (4x - 5)^\circ$. Find all four angles of the cyclic quadrilateral.",
        "Pair of Linear Equations in Two Variables", r"$\angle A = 70^\circ, \angle B = 53^\circ, \angle C = 110^\circ, \angle D = 127^\circ$",
        r"Opposite angles of a cyclic quadrilateral sum to $180^\circ$. $\angle A + \angle C = 180 \implies 2x + 2y = 166 \implies x + y = 83$. $\angle B + \angle D = 180 \implies 4x + y = 182$. Subtracting gives $3x = 99 \implies x = 33$, and $y = 50$. Angles: $A = 70^\circ, B = 53^\circ, C = 110^\circ, D = 127^\circ$.",
        "2M for equations; 1.5M for $x=33, y=50$; 1.5M for all 4 angles.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Determine the values of $m$ and $n$ so that the following system of linear equations has infinitely many solutions: $(2m - 1)x + 3y - 5 = 0$ and $3x + (n - 1)y - 2 = 0$.",
        "Pair of Linear Equations in Two Variables", r"$m = \frac{17}{4}, n = \frac{11}{5}$",
        r"For infinitely many solutions, $\frac{2m - 1}{3} = \frac{3}{n - 1} = \frac{5}{2}$. From $\frac{2m - 1}{3} = \frac{5}{2} \implies 4m - 2 = 15 \implies m = \frac{17}{4}$. From $\frac{3}{n - 1} = \frac{5}{2} \implies 5n - 5 = 6 \implies n = \frac{11}{5}$.",
        "1.5M for ratio condition; 1.5M for $m$; 2M for $n$.", "Graphical Method and Consistency", "Medium"
    ))

    # Chapter 4: Quadratic Equations (12 LAs)
    items.append(subj_q(
        r"An express train takes $1$ hour less than a passenger train to travel $132\text{ km}$ between stations A and B. If the average speed of the express train is $11\text{ km/h}$ more than that of the passenger train, find the average speed of the two trains.",
        "Quadratic Equations", r"Passenger $= 33\text{ km/h}$, Express $= 44\text{ km/h}$",
        r"Let passenger speed $= x\text{ km/h}$. $\frac{132}{x} - \frac{132}{x + 11} = 1 \implies 132(11) = x(x + 11) \implies x^2 + 11x - 1452 = 0 \implies (x + 44)(x - 33) = 0$. Since $x > 0$, $x = 33\text{ km/h}$, and express speed $= 44\text{ km/h}$.",
        "2M for equation; 2M for factorisation; 1M for both speeds.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Two water taps together can fill a tank in $9\frac{3}{8}$ hours. The tap of larger diameter takes $10$ hours less than the smaller one to fill the tank separately. Find the time in which each tap can separately fill the tank.",
        "Quadratic Equations", r"Smaller tap: $25$ hours, Larger tap: $15$ hours",
        r"Let smaller tap take $x$ hours ($x > 10$), larger take $x - 10$ hours. Combined rate: $\frac{1}{x} + \frac{1}{x - 10} = \frac{8}{75} \implies \frac{2x - 10}{x^2 - 10x} = \frac{8}{75} \implies 4x^2 - 115x + 375 = 0 \implies (4x - 15)(x - 25) = 0$. Since $x > 10$, $x = 25$ hours, larger $= 15$ hours.",
        "2M for equation; 2M for solving quadratic; 1M for rejecting $15/4$ and stating $25, 15$.", "Word Problems", "Hard"
    ))
    items.append(subj_q(
        r"A motor boat whose speed is $18\text{ km/h}$ in still water takes $1$ hour more to go $24\text{ km}$ upstream than to return downstream to the same spot. Find the speed of the stream.",
        "Quadratic Equations", r"$6\text{ km/h}$",
        r"Let stream speed $= x\text{ km/h}$ ($0 < x < 18$). $\frac{24}{18 - x} - \frac{24}{18 + x} = 1 \implies 24(2x) = 324 - x^2 \implies x^2 + 48x - 324 = 0 \implies (x + 54)(x - 6) = 0$. Since $x > 0$, $x = 6\text{ km/h}$.",
        "2M for equation; 2M for quadratic & factorisation; 1M for $6\text{ km/h}$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Sum of the areas of two squares is $468\text{ m}^2$. If the difference of their perimeters is $24\text{ m}$, find the sides of the two squares.",
        "Quadratic Equations", r"$18\text{ m}$ and $12\text{ m}$",
        r"Let sides be $x$ and $y$ ($x > y$). $4x - 4y = 24 \implies x - y = 6 \implies x = y + 6$. Area sum: $(y + 6)^2 + y^2 = 468 \implies 2y^2 + 12y - 432 = 0 \implies y^2 + 6y - 216 = 0 \implies (y + 18)(y - 12) = 0 \implies y = 12\text{ m}$, $x = 18\text{ m}$.",
        "1.5M for $x = y + 6$; 2M for quadratic; 1.5M for sides.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"A rectangular park is to be designed whose breadth is $3\text{ m}$ less than its length. Its area is to be $4$ square metres more than the area of a park that has already been made in the shape of an isosceles triangle with its base as the breadth of the rectangular park and of altitude $12\text{ m}$. Find its length and breadth.",
        "Quadratic Equations", r"Length $= 7\text{ m}$, Breadth $= 4\text{ m}$",
        r"Let breadth $= x\text{ m}$, length $= (x + 3)\text{ m}$. Area of rectangle $= x(x + 3)$. Area of triangle $= \frac{1}{2}(x)(12) = 6x$. Given $x(x + 3) = 6x + 4 \implies x^2 - 3x - 4 = 0 \implies (x - 4)(x + 1) = 0 \implies x = 4\text{ m}$. Length $= 7\text{ m}$.",
        "2M for equation; 2M for solving; 1M for $7\text{ m}, 4\text{ m}$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Solve for $x$: $\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x}$ ($a, b, x \neq 0, x \neq -(a+b)$).",
        "Quadratic Equations", r"$x = -a$ or $x = -b$",
        r"$\frac{1}{a + b + x} - \frac{1}{x} = \frac{1}{a} + \frac{1}{b} \implies \frac{-(a + b)}{x(a + b + x)} = \frac{a + b}{ab}$. Dividing by $(a+b) \neq 0$: $x^2 + (a + b)x + ab = 0 \implies (x + a)(x + b) = 0 \implies x = -a, -b$.",
        "2M for rearranging & simplifying; 2M for factorisation; 1M for roots.", "Solution by Factorisation", "Hard"
    ))
    items.append(subj_q(
        r"In a flight of $600\text{ km}$, an aircraft was slowed down due to bad weather. Its average speed for the trip was reduced by $200\text{ km/h}$ and the time of flight increased by $30$ minutes. Find the original duration of the flight.",
        "Quadratic Equations", r"$1$ hour",
        r"Let original speed $= x\text{ km/h}$. $\frac{600}{x - 200} - \frac{600}{x} = \frac{1}{2} \implies \frac{600(200)}{x(x - 200)} = \frac{1}{2} \implies x^2 - 200x - 240000 = 0 \implies (x - 600)(x + 400) = 0 \implies x = 600\text{ km/h}$. Original duration $= \frac{600}{600} = 1$ hour.",
        "2M for equation; 2M for $x = 600\text{ km/h}$; 1M for duration $= 1$ hour.", "Word Problems", "Hard"
    ))
    items.append(subj_q(
        r"A shopkeeper buys a number of books for ₹$80$. If he had bought $4$ more books for the same amount, each book would have cost ₹$1$ less. How many books did he buy?",
        "Quadratic Equations", r"$16$ books",
        r"Let books bought $= x$. $\frac{80}{x} - \frac{80}{x + 4} = 1 \implies 320 = x^2 + 4x \implies x^2 + 4x - 320 = 0 \implies (x + 20)(x - 16) = 0$. Since $x > 0$, $x = 16$ books.",
        "2M for equation; 2M for solving; 1M for $16$ books.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"If the roots of $(a^2 + b^2)x^2 - 2(ac + bd)x + (c^2 + d^2) = 0$ are equal, prove that $\frac{a}{b} = \frac{c}{d}$ (assuming $b, d \neq 0$).",
        "Quadratic Equations", r"Proof using $D = 0$.",
        r"$D = 4(ac + bd)^2 - 4(a^2 + b^2)(c^2 + d^2) = 0 \implies (a^2c^2 + b^2d^2 + 2abcd) - (a^2c^2 + a^2d^2 + b^2c^2 + b^2d^2) = 0 \implies -(ad - bc)^2 = 0 \implies ad = bc \implies \frac{a}{b} = \frac{c}{d}$.",
        "2M for $D = 0$; 2M for $(ad - bc)^2 = 0$; 1M for result.", "Nature of Roots", "Hard"
    ))
    items.append(subj_q(
        r"The diagonal of a rectangular field is $60$ metres more than the shorter side. If the longer side is $30$ metres more than the shorter side, find the sides of the field and its perimeter.",
        "Quadratic Equations", r"Sides: $90\text{ m}$ and $120\text{ m}$; Perimeter $= 420\text{ m}$",
        r"Let shorter side $= x\text{ m}$, longer $= x + 30$, diagonal $= x + 60$. $(x + 60)^2 = x^2 + (x + 30)^2 \implies x^2 + 120x + 3600 = 2x^2 + 60x + 900 \implies x^2 - 60x - 2700 = 0 \implies (x - 90)(x + 30) = 0 \implies x = 90\text{ m}$. Longer side $= 120\text{ m}$, perimeter $= 2(90 + 120) = 420\text{ m}$.",
        "2M for Pythagoras equation; 2M for $x = 90$; 1M for perimeter $420\text{ m}$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Solve for $x$: $\frac{x - 1}{x - 2} + \frac{x - 3}{x - 4} = 3\frac{1}{3}$ ($x \neq 2, 4$).",
        "Quadratic Equations", r"$x = 5$ or $x = \frac{5}{2}$",
        r"$\frac{(x-1)(x-4) + (x-3)(x-2)}{(x-2)(x-4)} = \frac{10}{3} \implies \frac{2x^2 - 10x + 10}{x^2 - 6x + 8} = \frac{10}{3} \implies 6x^2 - 30x + 30 = 10x^2 - 60x + 80 \implies 4x^2 - 30x + 50 = 0 \implies 2x^2 - 15x + 25 = 0 \implies (2x - 5)(x - 5) = 0 \implies x = \frac{5}{2}, 5$.",
        "2M for clearing fractions; 2M for $2x^2 - 15x + 25 = 0$; 1M for roots.", "Solution by Factorisation", "Hard"
    ))
    items.append(subj_q(
        r"Find the value of $k$ for which the equation $x^2 + 5kx + 16 = 0$ has no real roots. Also find the least positive integer $k$ for which the equation has distinct real roots.",
        "Quadratic Equations", r"No real roots for $-\frac{8}{5} < k < \frac{8}{5}$; Least positive integer $k = 2$",
        r"$D = 25k^2 - 64$. For no real roots, $25k^2 - 64 < 0 \implies k^2 < \frac{64}{25} \implies -\frac{8}{5} < k < \frac{8}{5}$. For distinct real roots, $k^2 > \frac{64}{25} \implies |k| > 1.6$, so the least positive integer is $k = 2$.",
        "2.5M for no real roots range; 2.5M for least positive integer $k = 2$.", "Nature of Roots", "Medium"
    ))

    # Chapter 5: Arithmetic Progressions (11 LAs)
    items.append(subj_q(
        r"If the sum of the first $m$ terms of an AP is $n$ and the sum of its first $n$ terms is $m$ ($m \neq n$), show that the sum of its first $(m + n)$ terms is $-(m + n)$.",
        "Arithmetic Progressions", r"$S_{m+n} = -(m + n)$",
        r"$\frac{m}{2}[2a + (m-1)d] = n$ and $\frac{n}{2}[2a + (n-1)d] = m$. Thus $2am + m(m-1)d = 2n$ and $2an + n(n-1)d = 2m$. Subtracting: $2a(m-n) + d[(m^2-n^2) - (m-n)] = -2(m-n)$. Dividing by $(m-n)$: $2a + (m+n-1)d = -2$. Hence $S_{m+n} = \frac{m+n}{2}[2a + (m+n-1)d] = \frac{m+n}{2}(-2) = -(m+n)$.",
        "2M for equations; 2M for finding $2a + (m+n-1)d = -2$; 1M for $S_{m+n}$.", "Sum of First n Terms", "Hard"
    ))
    items.append(subj_q(
        r"The houses of a row are numbered consecutively from $1$ to $49$. Show that there is a value of $x$ such that the sum of the numbers of the houses preceding the house numbered $x$ is equal to the sum of the numbers of the houses following it. Find this value of $x$.",
        "Arithmetic Progressions", r"$x = 35$",
        r"$S_{x-1} = S_{49} - S_x \implies \frac{(x-1)x}{2} = \frac{49 \times 50}{2} - \frac{x(x+1)}{2} \implies x^2 - x + x^2 + x = 2450 \implies 2x^2 = 2450 \implies x^2 = 1225 \implies x = 35$.",
        "2M for setting up $S_{x-1} = S_{49} - S_x$; 2M for $x^2 = 1225$; 1M for $x = 35$.", "Sum of First n Terms", "Hard"
    ))
    items.append(subj_q(
        r"A manufacturer of TV sets produced $600$ sets in the third year and $700$ sets in the seventh year. Assuming that the production increases uniformly by a fixed number every year, find: (a) the production in the $1^{\text{st}}$ year, (b) the production in the $10^{\text{th}}$ year, and (c) the total production in first $7$ years.",
        "Arithmetic Progressions", r"(a) $550$, (b) $775$, (c) $4375$",
        r"$a + 2d = 600$ and $a + 6d = 700 \implies 4d = 100 \implies d = 25, a = 550$. (a) $550$. (b) $a_{10} = 550 + 9(25) = 775$. (c) $S_7 = \frac{7}{2}(550 + 700) = \frac{7}{2}(1250) = 4375$.",
        "2M for $a, d$; 1M for (a); 1M for (b); 1M for (c).", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"The sum of three numbers in an AP is $24$ and the sum of their squares is $194$. Find the numbers.",
        "Arithmetic Progressions", r"$7, 8, 9$ (or $9, 8, 7$)",
        r"Let numbers be $a - d, a, a + d$. Sum $= 3a = 24 \implies a = 8$. $(8 - d)^2 + 8^2 + (8 + d)^2 = 194 \implies 64 + 2d^2 + 128 = 194 \implies 2d^2 = 2 \implies d = \pm 1$. Numbers are $7, 8, 9$.",
        "1.5M for $a = 8$; 2M for $d^2 = 1$; 1.5M for $7, 8, 9$.", "Introduction to AP", "Medium"
    ))
    items.append(subj_q(
        r"If the ratio of the sum of the first $n$ terms of two APs is $(7n + 1) : (4n + 27)$, find the ratio of their $9^{\text{th}}$ terms.",
        "Arithmetic Progressions", r"$24 : 19$",
        r"$\frac{S_n}{S'_n} = \frac{2a + (n-1)d}{2a' + (n-1)d'} = \frac{a + \frac{n-1}{2}d}{a' + \frac{n-1}{2}d'} = \frac{7n + 1}{4n + 27}$. To get the $9^{\text{th}}$ terms $a + 8d$ and $a' + 8d'$, set $\frac{n - 1}{2} = 8 \implies n = 17$. Substituting $n = 17$: $\frac{7(17) + 1}{4(17) + 27} = \frac{120}{95} = \frac{24}{19}$.",
        "2M for ratio expression; 1.5M for $n = 17$; 1.5M for $24 : 19$.", "Sum of First n Terms", "Hard"
    ))
    items.append(subj_q(
        r"A spiral is made up of successive semicircles, with centres alternately at $A$ and $B$, starting with centre at $A$, of radii $0.5\text{ cm}, 1.0\text{ cm}, 1.5\text{ cm}, 2.0\text{ cm}, \dots$. What is the total length of such a spiral made up of thirteen consecutive semicircles? (Take $\pi = \frac{22}{7}$)",
        "Arithmetic Progressions", r"$143\text{ cm}$",
        r"Lengths are $\pi(0.5), \pi(1.0), \dots, \pi(6.5)$. Here $a = 0.5\pi$, $d = 0.5\pi$, $n = 13$. $S_{13} = \frac{13}{2}[2(0.5\pi) + 12(0.5\pi)] = \frac{13}{2}(7\pi) = \frac{13}{2} \times 7 \times \frac{22}{7} = 13 \times 11 = 143\text{ cm}$.",
        "2M for identifying AP of semicircle lengths; 2M for $S_{13}$ setup; 1M for $143\text{ cm}$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"Solve the equation: $1 + 4 + 7 + 10 + \dots + x = 287$.",
        "Arithmetic Progressions", r"$x = 40$",
        r"Here $a = 1, d = 3, a_n = x, S_n = 287$. $\frac{n}{2}[2(1) + (n - 1)3] = 287 \implies 3n^2 - n - 574 = 0 \implies (3n + 41)(n - 14) = 0 \implies n = 14$. Thus $x = a_{14} = 1 + 13(3) = 40$.",
        "2M for quadratic; 1.5M for $n = 14$; 1.5M for $x = 40$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"If $S_n$ denotes the sum of the first $n$ terms of an AP, prove that $S_{12} = 3(S_8 - S_4)$.",
        "Arithmetic Progressions", r"Identity proved.",
        r"$S_8 - S_4 = 4(2a + 7d) - 2(2a + 3d) = 8a + 28d - 4a - 6d = 4a + 22d = 2(2a + 11d)$. Multiplying by $3$: $3(S_8 - S_4) = 6(2a + 11d) = \frac{12}{2}[2a + (12 - 1)d] = S_{12}$.",
        "2M for $S_8 - S_4$; 2M for $3(S_8 - S_4)$; 1M for matching $S_{12}$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"Two APs have the same common difference. The difference between their $100^{\text{th}}$ terms is $100$. What is the difference between their $1000^{\text{th}}$ terms? Also find the difference between the sums of their first $50$ terms.",
        "Arithmetic Progressions", r"$1000^{\text{th}}$ term diff $= 100$; Sum diff of $50$ terms $= 5000$",
        r"Let first terms be $a$ and $b$, common difference $d$. $a_{100} - b_{100} = (a + 99d) - (b + 99d) = a - b = 100$. Thus $a_{1000} - b_{1000} = a - b = 100$. Sum difference $= \frac{50}{2}[2a + 49d] - \frac{50}{2}[2b + 49d] = 25 \times 2(a - b) = 50 \times 100 = 5000$.",
        "2.5M for $a - b = 100$ and $1000^{\text{th}}$ diff; 2.5M for sum diff $5000$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"The sum of the $5^{\text{th}}$ and $9^{\text{th}}$ terms of an AP is $30$. If its $25^{\text{th}}$ term is three times its $8^{\text{th}}$ term, find the AP and the sum of its first $20$ terms.",
        "Arithmetic Progressions", r"AP: $3, 5, 7, \dots$; $S_{20} = 440$",
        r"$(a + 4d) + (a + 8d) = 30 \implies a + 6d = 15$. Also $a + 24d = 3(a + 7d) \implies 2a = 3d$. Substituting $a = \frac{3}{2}d$: $\frac{15}{2}d = 15 \implies d = 2, a = 3$. AP is $3, 5, 7, \dots$. $S_{20} = \frac{20}{2}[6 + 19(2)] = 10 \times 44 = 440$.",
        "2M for equations; 1.5M for AP; 1.5M for $S_{20} = 440$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"Find the sum of all integers between $50$ and $500$ which are divisible by $7$. How many of these integers are also divisible by $5$?",
        "Arithmetic Progressions", r"Sum $= 17696$; Divisible by both $7$ and $5$: $13$ integers",
        r"Multiples of $7$ between $50$ and $500$: $56, 63, \dots, 497$. $56 + (n - 1)7 = 497 \implies n = 64$. Sum $= \frac{64}{2}(56 + 497) = 32 \times 553 = 17696$. Multiples of $\text{LCM}(7, 5) = 35$: $70, 105, \dots, 490$, count $= \frac{490 - 70}{35} + 1 = 13$.",
        "2M for $n = 64$; 1.5M for sum $17696$; 1.5M for $13$ integers.", "Sum of First n Terms", "Hard"
    ))

    # Chapter 6: Triangles (12 LAs)
    items.append(subj_q(
        r"State and prove the Basic Proportionality Theorem (Thales's Theorem).",
        "Triangles", r"Statement and complete geometric proof.",
        r"Statement: If a line is drawn parallel to one side of a triangle to intersect the other two sides in distinct points, the other two sides are divided in the same ratio. Proof: In $\triangle ABC$, let $DE \parallel BC$. Join $BE, CD$ and draw $DM \perp AC$, $EN \perp AB$. $\frac{\text{ar}(\triangle ADE)}{\text{ar}(\triangle BDE)} = \frac{\frac{1}{2}AD \cdot EN}{\frac{1}{2}BD \cdot EN} = \frac{AD}{BD}$, and $\frac{\text{ar}(\triangle ADE)}{\text{ar}(\triangle CDE)} = \frac{AE}{EC}$. Since $\triangle BDE$ and $\triangle CDE$ lie on the same base $DE$ and between the same parallels $DE \parallel BC$, $\text{ar}(\triangle BDE) = \text{ar}(\triangle CDE)$. Hence $\frac{AD}{BD} = \frac{AE}{EC}$.",
        "1M for statement; 1M for construction; 2M for area ratios; 1M for equating.", "Basic Proportionality Theorem", "Medium"
    ))
    items.append(subj_q(
        r"Using Basic Proportionality Theorem, prove that a line drawn through the midpoint of one side of a triangle parallel to another side bisects the third side. Hence, in $\triangle ABC$, if $D, E$ are midpoints of $AB, AC$ and $DE = 4.5\text{ cm}$, find $BC$.",
        "Triangles", r"Proof + $BC = 9\text{ cm}$",
        r"Let $D$ be the midpoint of $AB$, so $AD = DB \implies \frac{AD}{DB} = 1$. Since $DE \parallel BC$, by BPT $\frac{AE}{EC} = \frac{AD}{DB} = 1 \implies AE = EC$, so $E$ bisects $AC$. Also $\triangle ADE \sim \triangle ABC$ (AA), so $\frac{DE}{BC} = \frac{AD}{AB} = \frac{1}{2} \implies BC = 2(4.5) = 9\text{ cm}$.",
        "3M for proof; 2M for $BC = 9\text{ cm}$.", "Basic Proportionality Theorem", "Easy"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$ and $\triangle PQR$, $AD$ and $PM$ are medians respectively, where $\triangle ABC \sim \triangle PQR$. Prove that $\frac{AB}{PQ} = \frac{AD}{PM}$. Further, if $AB = 12\text{ cm}$, $PQ = 18\text{ cm}$, and $AD = 8\text{ cm}$, find $PM$.",
        "Triangles", r"Proof by SAS similarity; $PM = 12\text{ cm}$",
        r"Since $\triangle ABC \sim \triangle PQR$, $\angle B = \angle Q$ and $\frac{AB}{PQ} = \frac{BC}{QR} = \frac{2BD}{2QM} = \frac{BD}{QM}$. By SAS similarity, $\triangle ABD \sim \triangle PQM$, hence $\frac{AB}{PQ} = \frac{AD}{PM}$. Putting values: $\frac{12}{18} = \frac{8}{PM} \implies PM = 12\text{ cm}$.",
        "3.5M for proof; 1.5M for $PM = 12\text{ cm}$.", "Criteria for Similarity", "Medium"
    ))
    items.append(subj_q(
        r"If a line is drawn parallel to the base $BC$ of $\triangle ABC$ intersecting $AB$ at $D$ and $AC$ at $E$, and $CD$ and $BE$ intersect at $O$, prove that $\triangle DOE \sim \triangle COB$ and find $\frac{OD}{OC}$ if $\frac{AD}{DB} = \frac{2}{3}$.",
        "Triangles", r"Proof by AA similarity; $\frac{OD}{OC} = \frac{2}{5}$",
        r"Since $DE \parallel BC$, $\angle ODE = \angle OCB$ and $\angle OED = \angle OBC$ (alternate interior angles), so $\triangle DOE \sim \triangle COB$ (AA). Also $\triangle ADE \sim \triangle ABC$ (AA), giving $\frac{DE}{BC} = \frac{AD}{AB} = \frac{2}{2 + 3} = \frac{2}{5}$. Hence $\frac{OD}{OC} = \frac{DE}{BC} = \frac{2}{5}$.",
        "2.5M for AA similarity; 2.5M for ratio $2/5$.", "Criteria for Similarity", "Medium"
    ))
    items.append(subj_q(
        r"In the figure of $\triangle ABC$, $EF \parallel BC$ and $FD \parallel AB$ where $E$ lies on $AB$, $F$ on $AC$, and $D$ on $BC$. Prove that $\triangle AEF \sim \triangle FDC$. If $AE = 4\text{ cm}$, $EB = 6\text{ cm}$, and $BC = 15\text{ cm}$, find $BD$ and $DC$.",
        "Triangles", r"Proof by AA similarity; $BD = 6\text{ cm}, DC = 9\text{ cm}$",
        r"Since $EF \parallel BC$, $\angle AEF = \angle B$ and $\angle AFE = \angle C$. Since $FD \parallel AB$, $\angle FDC = \angle B = \angle AEF$. With $\angle AFE = \angle FCD$, $\triangle AEF \sim \triangle FDC$ (AA). By BPT, $\frac{AF}{FC} = \frac{AE}{EB} = \frac{4}{6} = \frac{2}{3}$, and $\frac{BD}{DC} = \frac{AF}{FC} = \frac{2}{3}$. Since $BD + DC = 15$, $BD = 6\text{ cm}$ and $DC = 9\text{ cm}$.",
        "2.5M for similarity; 2.5M for $BD = 6\text{ cm}, DC = 9\text{ cm}$.", "Basic Proportionality Theorem", "Hard"
    ))
    items.append(subj_q(
        r"A streetlamp is mounted at the top of a $6\text{ m}$ tall pole. A boy $1.5\text{ m}$ tall stands $9\text{ m}$ away from the base of the pole. (a) Find the length of his shadow. (b) If he walks $3\text{ m}$ further away from the pole, by how much does his shadow increase?",
        "Triangles", r"(a) $3\text{ m}$, (b) Increases by $1\text{ m}$",
        r"(a) Let shadow $= s$. By AA similarity, $\frac{6}{1.5} = \frac{9 + s}{s} \implies 4s = 9 + s \implies 3s = 9 \implies s = 3\text{ m}$. (b) At distance $9 + 3 = 12\text{ m}$, $4s' = 12 + s' \implies 3s' = 12 \implies s' = 4\text{ m}$. Increase $= 4 - 3 = 1\text{ m}$.",
        "2.5M for part (a); 2.5M for part (b).", "Similarity of Triangles", "Medium"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $\angle ACB = 90^\circ$ and $CD \perp AB$. Prove that $\frac{BC^2}{AC^2} = \frac{BD}{AD}$.",
        "Triangles", r"Proof using similarity of $\triangle ACD, \triangle CBD,$ and $\triangle ABC$.",
        r"$\triangle ACD \sim \triangle ABC$ (AA) $\implies \frac{AC}{AB} = \frac{AD}{AC} \implies AC^2 = AB \cdot AD$. Similarly, $\triangle CBD \sim \triangle ABC$ (AA) $\implies \frac{BC}{AB} = \frac{BD}{BC} \implies BC^2 = AB \cdot BD$. Dividing the second equation by the first gives $\frac{BC^2}{AC^2} = \frac{BD}{AD}$.",
        "2M for $AC^2 = AB \cdot AD$; 2M for $BC^2 = AB \cdot BD$; 1M for dividing.", "Criteria for Similarity", "Medium"
    ))
    items.append(subj_q(
        r"In $\triangle PQR$, $N$ is a point on $PR$ such that $QN \perp PR$. If $PN \cdot NR = QN^2$, prove that $\angle PQR = 90^\circ$.",
        "Triangles", r"Proof by SAS similarity.",
        r"From $PN \cdot NR = QN^2$, we have $\frac{PN}{QN} = \frac{QN}{NR}$. Also $\angle PNQ = \angle QNR = 90^\circ$. By SAS similarity, $\triangle PNQ \sim \triangle QNR$. Therefore $\angle PQN = \angle QRN$ and $\angle QPN = \angle RQN$. In $\triangle PQR$, $\angle P + \angle Q + \angle R = 180^\circ \implies \angle RQN + \angle Q + \angle PQN = 180^\circ \implies 2\angle PQR = 180^\circ \implies \angle PQR = 90^\circ$.",
        "2.5M for SAS similarity; 2.5M for angle sum deduction.", "Criteria for Similarity", "Hard"
    ))
    items.append(subj_q(
        r"State and prove the Converse of the Basic Proportionality Theorem? Or: Prove that if a line divides any two sides of a triangle in the same ratio, then the line is parallel to the third side. Use it to check if $PQ \parallel BC$ when $AP = 4\text{ cm}, PB = 6\text{ cm}, AQ = 6\text{ cm}, QC = 9\text{ cm}$.",
        "Triangles", r"Proof by contradiction + Yes, $PQ \parallel BC$ (ratio $2:3$).",
        r"Let $DE$ divide $AB, AC$ so $\frac{AD}{DB} = \frac{AE}{EC}$. If $DE$ is not parallel to $BC$, draw $DE' \parallel BC$ meeting $AC$ at $E'$. By BPT, $\frac{AD}{DB} = \frac{AE'}{E'C}$, so $\frac{AE}{EC} = \frac{AE'}{E'C}$. Adding $1$ gives $\frac{AC}{EC} = \frac{AC}{E'C} \implies EC = E'C$, so $E$ and $E'$ coincide, proving $DE \parallel BC$. For the check: $\frac{4}{6} = \frac{6}{9} = \frac{2}{3}$, so $PQ \parallel BC$.",
        "3.5M for converse proof; 1.5M for numerical check.", "Basic Proportionality Theorem", "Medium"
    ))
    items.append(subj_q(
        r"$E$ is a point on the side $AD$ produced of a parallelogram $ABCD$ and $BE$ intersects $CD$ at $F$. (a) Show that $\triangle ABE \sim \triangle CFB$. (b) If $AB = 10\text{ cm}$, $CF = 4\text{ cm}$, and $BC = 6\text{ cm}$, find $AE$.",
        "Triangles", r"(a) Proof by AA similarity; (b) $AE = 15\text{ cm}$",
        r"(a) In $\triangle ABE$ and $\triangle CFB$, $\angle A = \angle C$ (opposite angles of parallelogram $ABCD$) and $\angle AEB = \angle CBF$ (alternate interior angles since $AE \parallel BC$). By AA similarity, $\triangle ABE \sim \triangle CFB$. (b) $\frac{AE}{CB} = \frac{AB}{CF} \implies \frac{AE}{6} = \frac{10}{4} \implies AE = 15\text{ cm}$.",
        "2.5M for AA similarity; 2.5M for $AE = 15\text{ cm}$.", "Criteria for Similarity", "Easy"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, altitudes $AD$ and $BE$ intersect at $H$. Prove that: (a) $\triangle AHE \sim \triangle BHD$, (b) $AH \cdot HD = BH \cdot HE$, and (c) $\triangle ADC \sim \triangle BEC$.",
        "Triangles", r"Proof by AA similarity.",
        r"(a) $\angle AEH = \angle BDH = 90^\circ$ and $\angle AHE = \angle BHD$ (vertically opposite), so $\triangle AHE \sim \triangle BHD$ (AA). (b) From (a), $\frac{AH}{BH} = \frac{HE}{HD} \implies AH \cdot HD = BH \cdot HE$. (c) In $\triangle ADC$ and $\triangle BEC$, $\angle ADC = \angle BEC = 90^\circ$ and $\angle C$ is common, so $\triangle ADC \sim \triangle BEC$ (AA).",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Criteria for Similarity", "Medium"
    ))
    items.append(subj_q(
        r"A trapezium $ABCD$ has $AB \parallel DC$ with $AB = 2CD$. Its diagonals $AC$ and $BD$ intersect at $O$. (a) Prove that $\triangle AOB \sim \triangle COD$. (b) If $AC = 15\text{ cm}$, find $OA$ and $OC$. (c) If $BD = 12\text{ cm}$, find $OB$ and $OD$.",
        "Triangles", r"(a) AA similarity; (b) $OA = 10\text{ cm}, OC = 5\text{ cm}$; (c) $OB = 8\text{ cm}, OD = 4\text{ cm}$",
        r"(a) Alternate interior angles $\angle OAB = \angle OCD$ and $\angle OBA = \angle ODC$ give $\triangle AOB \sim \triangle COD$ (AA). (b) $\frac{OA}{OC} = \frac{AB}{CD} = 2 \implies OA = 2OC$. Since $OA + OC = 15$, $OC = 5\text{ cm}, OA = 10\text{ cm}$. (c) Similarly $OB = 2OD$ and $OB + OD = 12 \implies OD = 4\text{ cm}, OB = 8\text{ cm}$.",
        "2M for (a); 1.5M for (b); 1.5M for (c).", "Criteria for Similarity", "Easy"
    ))

    # Chapter 7: Coordinate Geometry (12 LAs)
    items.append(subj_q(
        r"Show that the points $A(2, -2)$, $B(14, 10)$, $C(11, 13)$, and $D(-1, 1)$ are the vertices of a rectangle. Also find its perimeter.",
        "Coordinate Geometry", r"Rectangle proved; Perimeter $= 30\sqrt{2}$ units",
        r"$AB = \sqrt{12^2 + 12^2} = 12\sqrt{2}$, $BC = \sqrt{(-3)^2 + 3^2} = 3\sqrt{2}$, $CD = \sqrt{(-12)^2 + (-12)^2} = 12\sqrt{2}$, $DA = \sqrt{3^2 + (-3)^2} = 3\sqrt{2}$. Opposite sides are equal. Diagonals: $AC = \sqrt{9^2 + 15^2} = \sqrt{306}$, $BD = \sqrt{(-15)^2 + (-9)^2} = \sqrt{306}$. Equal diagonals prove it is a rectangle. Perimeter $= 2(12\sqrt{2} + 3\sqrt{2}) = 30\sqrt{2}$ units.",
        "2.5M for opposite sides equal; 1.5M for equal diagonals; 1M for perimeter $30\sqrt{2}$.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"If $A(-1, 3)$, $B(1, -1)$, and $C(5, 1)$ are the vertices of a triangle $ABC$, find the lengths of all three medians of $\triangle ABC$.",
        "Coordinate Geometry", r"$AD = 5$ units, $BE = \sqrt{10}$ units, $CF = 5$ units",
        r"Midpoints: $D$ of $BC = (3, 0)$, $E$ of $AC = (2, 2)$, $F$ of $AB = (0, 1)$. Lengths: $AD = \sqrt{(3+1)^2 + (0-3)^2} = \sqrt{16 + 9} = 5$; $BE = \sqrt{(2-1)^2 + (2+1)^2} = \sqrt{1 + 9} = \sqrt{10}$; $CF = \sqrt{(0-5)^2 + (1-1)^2} = 5$.",
        "1.5M for 3 midpoints; 3.5M for 3 median lengths.", "Section Formula", "Medium"
    ))
    items.append(subj_q(
        r"The line segment joining $A(3, -4)$ and $B(1, 2)$ is trisected at the points $P(p, -2)$ and $Q\left(\frac{5}{3}, q\right)$. Find the values of $p$ and $q$, and verify that $PQ = \frac{1}{3}AB$.",
        "Coordinate Geometry", r"$p = \frac{7}{3}, q = 0$",
        r"$P$ divides $AB$ in ratio $1 : 2$: $p = \frac{1(1) + 2(3)}{3} = \frac{7}{3}$. $Q$ divides $AB$ in ratio $2 : 1$: $q = \frac{2(2) + 1(-4)}{3} = 0$. $AB = \sqrt{(-2)^2 + 6^2} = \sqrt{40} = 2\sqrt{10}$. $PQ = \sqrt{\left(\frac{5}{3} - \frac{7}{3}\right)^2 + (0 + 2)^2} = \sqrt{\frac{4}{9} + 4} = \frac{2\sqrt{10}}{3} = \frac{1}{3}AB$.",
        "1.5M for $p$; 1.5M for $q$; 2M for $PQ = \frac{1}{3}AB$ verification.", "Section Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find the coordinates of the point equidistant from the three vertices of the right-angled triangle $O(0, 0)$, $A(2a, 0)$, and $B(0, 2b)$. Also verify that this point is the midpoint of the hypotenuse $AB$.",
        "Coordinate Geometry", r"$(a, b)$",
        r"Let $P(x, y)$ be equidistant from $O, A, B$. $PO^2 = PA^2 \implies x^2 + y^2 = (x - 2a)^2 + y^2 \implies 4ax = 4a^2 \implies x = a$. $PO^2 = PB^2 \implies x^2 + y^2 = x^2 + (y - 2b)^2 \implies 4by = 4b^2 \implies y = b$. Midpoint of $AB = \left(\frac{2a+0}{2}, \frac{0+2b}{2}\right) = (a, b)$.",
        "3M for solving $P(a, b)$; 2M for midpoint verification.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"If the points $A(-2, 1)$, $B(a, b)$, and $C(4, -1)$ are collinear (i.e., $B$ lies on segment $AC$ such that $AB : BC = 1 : 2$? Or: $B(a, b)$ satisfies $a - b = 1$ and $AB = BC$), find the values of $a$ and $b$.",
        "Coordinate Geometry", r"$a = 1, b = 0$",
        r"Since $AB = BC$ and $A, B, C$ are collinear, $B$ is the midpoint of $AC$: $a = \frac{-2 + 4}{2} = 1$, $b = \frac{1 + (-1)}{2} = 0$. Checking $a - b = 1 - 0 = 1$, which holds.",
        "2.5M for midpoint relation; 2.5M for $a=1, b=0$.", "Section Formula", "Easy"
    ))
    items.append(subj_q(
        r"Point $P$ divides the line segment joining $A(-1, 3)$ and $B(9, 8)$ such that $\frac{AP}{PB} = \frac{k}{1}$. If $P$ lies on the line $x - y + 2 = 0$, find the value of $k$ and the coordinates of $P$.",
        "Coordinate Geometry", r"$k = \frac{2}{3}$; $P(3, 5)$",
        r"$P = \left(\frac{9k - 1}{k + 1}, \frac{8k + 3}{k + 1}\right)$. Substituting into $x - y + 2 = 0$: $\frac{9k - 1 - 8k - 3 + 2k + 2}{k + 1} = 0 \implies 3k - 2 = 0 \implies k = \frac{2}{3}$. Thus $P = \left(\frac{6 - 1}{5/3}, \frac{16/3 + 3}{5/3}\right) = (3, 5)$.",
        "2M for coordinates in terms of $k$; 1.5M for $k = 2/3$; 1.5M for $P(3, 5)$.", "Section Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find the vertices of a triangle, the midpoints of whose sides are $(3, 1)$, $(5, 6)$, and $(-3, 2)$.",
        "Coordinate Geometry", r"$(-5, -3)$, $(11, 5)$, and $(-1, 7)$",
        r"Let vertices be $A(x_1, y_1), B(x_2, y_2), C(x_3, y_3)$. Midpoint equations: $x_1 + x_2 = 6, x_2 + x_3 = 10, x_3 + x_1 = -6 \implies x_1 + x_2 + x_3 = 5$, so $x_3 = -1, x_1 = -5, x_2 = 11$. Similarly, $y_1 + y_2 = 2, y_2 + y_3 = 12, y_3 + y_1 = 4 \implies y_1 + y_2 + y_3 = 9$, so $y_3 = 7, y_1 = -3, y_2 = 5$. Vertices: $(-5, -3), (11, 5), (-1, 7)$.",
        "2.5M for $x$-coordinates; 2.5M for $y$-coordinates.", "Section Formula", "Hard"
    ))
    items.append(subj_q(
        r"A point $P(x, y)$ is equidistant from $A(a + b, b - a)$ and $B(a - b, a + b)$. Prove that $bx = ay$. Also find the coordinates of $P$ if $a = 3, b = 4$ and $P$ lies on the line $x + y = 7$.",
        "Coordinate Geometry", r"Proof of $bx = ay$; $P(3, 4)$",
        r"$PA^2 = PB^2 \implies [x - (a+b)]^2 + [y - (b-a)]^2 = [x - (a-b)]^2 + [y - (a+b)]^2$. Expanding and cancelling $x^2 + y^2 + a^2 + b^2$ terms: $-2x(a+b) - 2y(b-a) = -2x(a-b) - 2y(a+b) \implies -4bx + 4ay = 0 \implies bx = ay$. For $a=3, b=4$: $4x = 3y$ and $x + y = 7 \implies x = 3, y = 4$.",
        "3.5M for proving $bx = ay$; 1.5M for $P(3, 4)$.", "Distance Formula", "Hard"
    ))
    items.append(subj_q(
        r"Prove that the diagonals of a rectangle $ABCD$ with vertices $A(0, 0)$, $B(a, 0)$, $C(a, b)$, and $D(0, b)$ are equal and bisect each other. Also check the condition under which $AC \perp BD$.",
        "Coordinate Geometry", r"Diagonals $= \sqrt{a^2+b^2}$, midpoint $\left(\frac{a}{2}, \frac{b}{2}\right)$; perpendicular when $a = b$ (square).",
        r"$AC = \sqrt{a^2 + b^2}$, $BD = \sqrt{(-a)^2 + b^2} = \sqrt{a^2 + b^2}$. Midpoint of $AC = \left(\frac{a}{2}, \frac{b}{2}\right) =$ Midpoint of $BD$. Let $M$ be the intersection; $MA^2 + MB^2 = AB^2 \implies \frac{a^2+b^2}{4} + \frac{a^2+b^2}{4} = a^2 \implies a^2 + b^2 = 2a^2 \implies a = b$.",
        "2M for equal diagonals; 1.5M for midpoint; 1.5M for $a = b$.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find the ratio in which the line segment joining $P(-3, 10)$ and $Q(6, -8)$ is divided by $R(-1, 6)$. Also find a point $S$ on $PQ$ produced beyond $Q$ such that $PQ = QS$.",
        "Coordinate Geometry", r"Ratio $2 : 7$; $S(15, -26)$",
        r"Let ratio be $k : 1$. $\frac{6k - 3}{k + 1} = -1 \implies 6k - 3 = -k - 1 \implies 7k = 2 \implies k = \frac{2}{7}$ (ratio $2 : 7$). Since $Q(6, -8)$ is the midpoint of $PS$, $\frac{-3 + x_S}{2} = 6 \implies x_S = 15$ and $\frac{10 + y_S}{2} = -8 \implies y_S = -26$. Thus $S = (15, -26)$.",
        "2.5M for ratio $2 : 7$; 2.5M for $S(15, -26)$.", "Section Formula", "Medium"
    ))
    items.append(subj_q(
        r"Determine the type of triangle formed by the points $A(1, -1)$, $B(-4, 6)$, and $C(-3, -5)$ by computing its side lengths, and check whether it is right-angled.",
        "Coordinate Geometry", r"Scalene triangle, not right-angled ($AB = \sqrt{74}, BC = \sqrt{122}, AC = \sqrt{32}$)",
        r"$AB^2 = (-4 - 1)^2 + (6 + 1)^2 = 25 + 49 = 74$. $BC^2 = (-3 + 4)^2 + (-5 - 6)^2 = 1 + 121 = 122$. $AC^2 = (-3 - 1)^2 + (-5 + 1)^2 = 16 + 16 = 32$. Since all three sides are unequal, it is scalene. Since $AB^2 + AC^2 = 74 + 32 = 106 \neq 122 = BC^2$, it is not right-angled.",
        "3M for side lengths; 2M for scalene & right-angle check.", "Distance Formula", "Easy"
    ))
    items.append(subj_q(
        r"The base $QR$ of an equilateral triangle $PQR$ lies along the $y$-axis such that the midpoint of $QR$ is at the origin. If $QR = 2a$ ($a > 0$), find the coordinates of all vertices of $\triangle PQR$ (both possible positions of $P$).",
        "Coordinate Geometry", r"$Q(0, a), R(0, -a), P(\pm\sqrt{3}a, 0)$",
        r"Since the midpoint of $QR$ is $(0, 0)$ and $QR = 2a$ along the $y$-axis, $Q = (0, a)$ and $R = (0, -a)$. By symmetry, $P$ lies on the perpendicular bisector of $QR$, which is the $x$-axis: $P = (x, 0)$. Since $PQ = 2a$, $x^2 + a^2 = 4a^2 \implies x^2 = 3a^2 \implies x = \pm\sqrt{3}a$. Thus $P = (\sqrt{3}a, 0)$ or $(-\sqrt{3}a, 0)$.",
        "2M for $Q, R$; 3M for both positions of $P$.", "Distance Formula", "Hard"
    ))

    return items

if __name__ == "__main__":
    las = get_las_part1()
    print("LAs Part 1 count:", len(las))
