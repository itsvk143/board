from math_bank.math_helpers import subj_q

def get_sas():
    items = []

    # 1. Real Numbers (15 SAs)
    items.append(subj_q(
        r"Prove that $\sqrt{5}$ is an irrational number.",
        "Real Numbers", r"Proof by contradiction.",
        r"Assume $\sqrt{5} = \frac{a}{b}$ where $a, b$ are coprime integers ($b \neq 0$). Squaring gives $5b^2 = a^2$, so $5$ divides $a^2$ and hence $5$ divides $a$. Let $a = 5c$. Then $5b^2 = 25c^2 \implies b^2 = 5c^2$, so $5$ divides $b$. Thus $a$ and $b$ have common factor $5$, contradicting coprimality. Hence $\sqrt{5}$ is irrational.",
        "1M for contradiction setup; 1M for showing 5 divides both a and b; 1M for conclusion.", "Irrational Numbers", "Medium"
    ))
    items.append(subj_q(
        r"Given that $\sqrt{2}$ is irrational, prove that $5 + 3\sqrt{2}$ is an irrational number.",
        "Real Numbers", r"Proof by contradiction.",
        r"Suppose $5 + 3\sqrt{2} = \frac{p}{q}$ with integers $p, q$ ($q \neq 0$). Rearranging gives $\sqrt{2} = \frac{p - 5q}{3q}$. Since $p, q$ are integers and $3q \neq 0$, $\frac{p - 5q}{3q}$ is rational, implying $\sqrt{2}$ is rational. This contradicts the given fact that $\sqrt{2}$ is irrational. Thus $5 + 3\sqrt{2}$ is irrational.",
        "1M for assumption; 1M for isolating $\sqrt{2}$; 1M for contradiction.", "Irrational Numbers", "Easy"
    ))
    items.append(subj_q(
        r"Find the HCF and LCM of $144$, $180$, and $192$ by the prime factorisation method.",
        "Real Numbers", r"$\text{HCF} = 12$, $\text{LCM} = 2880$",
        r"$144 = 2^4 \times 3^2$, $180 = 2^2 \times 3^2 \times 5$, $192 = 2^6 \times 3$. $\text{HCF} = 2^2 \times 3 = 12$. $\text{LCM} = 2^6 \times 3^2 \times 5 = 64 \times 9 \times 5 = 2880$.",
        "1M for prime factorisations; 1M for HCF = 12; 1M for LCM = 2880.", "Fundamental Theorem of Arithmetic", "Medium"
    ))
    items.append(subj_q(
        r"A sweet seller has $420$ kaju barfis and $130$ badam barfis. She wants to stack them in such a way that each stack has the same number, and they take up the least area of the tray. What is the maximum number of barfis that can be placed in each stack?",
        "Real Numbers", r"$10$ barfis per stack",
        r"To minimise tray area, each stack must have the maximum equal number of barfis, which is $\text{HCF}(420, 130)$. $420 = 2^2 \times 3 \times 5 \times 7$ and $130 = 2 \times 5 \times 13$. Hence $\text{HCF}(420, 130) = 2 \times 5 = 10$.",
        "1M for identifying HCF; 1M for prime factorisation; 1M for 10.", "HCF and LCM", "Easy"
    ))
    items.append(subj_q(
        r"On a morning walk, three persons step off together and their steps measure $40\text{ cm}$, $42\text{ cm}$, and $45\text{ cm}$ respectively. What is the minimum distance each should walk so that each can cover the same distance in complete steps?",
        "Real Numbers", r"$2520\text{ cm}$ ($25.2\text{ m}$)",
        r"The minimum distance is $\text{LCM}(40, 42, 45)$. $40 = 2^3 \times 5$, $42 = 2 \times 3 \times 7$, $45 = 3^2 \times 5$. $\text{LCM} = 2^3 \times 3^2 \times 5 \times 7 = 8 \times 9 \times 35 = 2520\text{ cm}$.",
        "1M for identifying LCM; 1M for prime factors; 1M for 2520 cm.", "HCF and LCM", "Medium"
    ))
    items.append(subj_q(
        r"Prove that $\sqrt{2} + \sqrt{3}$ is irrational.",
        "Real Numbers", r"Proof by contradiction.",
        r"Assume $\sqrt{2} + \sqrt{3} = r$ (rational). Squaring both sides: $2 + 3 + 2\sqrt{6} = r^2 \implies \sqrt{6} = \frac{r^2 - 5}{2}$. The RHS is rational since $r$ is rational, so $\sqrt{6}$ is rational, which is false (as $6$ is not a perfect square). Hence $\sqrt{2} + \sqrt{3}$ is irrational.",
        "1M for squaring assumption; 1M for isolating $\sqrt{6}$; 1M for contradiction.", "Irrational Numbers", "Hard"
    ))
    items.append(subj_q(
        r"Find the greatest $4$-digit number which is exactly divisible by $15$, $24$, and $36$.",
        "Real Numbers", r"$9720$",
        r"$15 = 3 \times 5$, $24 = 2^3 \times 3$, $36 = 2^2 \times 3^2$. $\text{LCM}(15, 24, 36) = 2^3 \times 3^2 \times 5 = 360$. Dividing $9999$ by $360$: $9999 = 360 \times 27 + 279$. Required number $= 9999 - 279 = 9720$.",
        "1M for LCM = 360; 1M for division of 9999; 1M for 9720.", "HCF and LCM", "Medium"
    ))
    items.append(subj_q(
        r"Check whether $15^n$ can end with the digit $0$ or $5$ for any natural number $n \ge 1$. Justify your answer.",
        "Real Numbers", r"Never ends with $0$; always ends with $5$.",
        r"$15^n = (3 \times 5)^n = 3^n \times 5^n$. Because the factor $2$ is absent from its prime factorisation, $15^n$ cannot end with $0$. However, $15^n$ is always an odd multiple of $5$, so its units digit is always $5$.",
        "1M for prime factorisation; 1M for ruling out 0; 1M for justifying digit 5.", "Fundamental Theorem of Arithmetic", "Medium"
    ))
    items.append(subj_q(
        r"The traffic lights at three different road crossings change after every $48$ seconds, $72$ seconds, and $108$ seconds respectively. If they change simultaneously at $7:00\text{ AM}$, at what time will they change simultaneously again?",
        "Real Numbers", r"$7:07:12\text{ AM}$",
        r"$48 = 2^4 \times 3$, $72 = 2^3 \times 3^2$, $108 = 2^2 \times 3^3$. $\text{LCM} = 2^4 \times 3^3 = 16 \times 27 = 432\text{ seconds} = 7\text{ minutes } 12\text{ seconds}$. Next simultaneous change is at $7:07:12\text{ AM}$.",
        "1M for LCM = 432 s; 1M for converting to min/sec; 1M for 7:07:12 AM.", "HCF and LCM", "Medium"
    ))
    items.append(subj_q(
        r"If $\text{HCF}(65, 117)$ is expressible in the form $65m - 117$, find the value of $m$ and also find $\text{LCM}(65, 117)$.",
        "Real Numbers", r"$m = 2$, $\text{LCM} = 585$",
        r"$65 = 5 \times 13$ and $117 = 3^2 \times 13$, so $\text{HCF} = 13$. Setting $65m - 117 = 13 \implies 65m = 130 \implies m = 2$. Also $\text{LCM} = \frac{65 \times 117}{13} = 585$.",
        "1M for HCF = 13; 1M for m = 2; 1M for LCM = 585.", "HCF and LCM", "Medium"
    ))
    items.append(subj_q(
        r"Prove that $\frac{1}{\sqrt{7}}$ is an irrational number, given that $\sqrt{7}$ is irrational.",
        "Real Numbers", r"Proof by contradiction.",
        r"Suppose $\frac{1}{\sqrt{7}} = \frac{a}{b}$ with integers $a, b \neq 0$. Then $\sqrt{7} = \frac{b}{a}$. Since $b, a$ are integers and $a \neq 0$, $\frac{b}{a}$ is rational, which contradicts the fact that $\sqrt{7}$ is irrational. Hence $\frac{1}{\sqrt{7}}$ is irrational.",
        "1M for assumption; 1M for $\sqrt{7} = b/a$; 1M for contradiction.", "Irrational Numbers", "Easy"
    ))
    items.append(subj_q(
        r"Find the largest positive integer that divides $398$, $436$, and $542$ leaving remainders $7$, $11$, and $15$ respectively.",
        "Real Numbers", r"$17$",
        r"The required integer divides $398 - 7 = 391$, $436 - 11 = 425$, and $542 - 15 = 527$ exactly. $391 = 17 \times 23$, $425 = 5^2 \times 17$, $527 = 17 \times 31$. Thus $\text{HCF}(391, 425, 527) = 17$.",
        "1M for subtracting remainders; 1M for prime factorisations; 1M for HCF = 17.", "HCF and LCM", "Hard"
    ))
    items.append(subj_q(
        r"A circular field has a circumference of $360\text{ km}$. Three cyclists start together and can cycle $48\text{ km}$, $60\text{ km}$, and $72\text{ km}$ a day, round the field. When will they meet again?",
        "Real Numbers", r"After $30$ days",
        r"Time taken for one round: $\frac{360}{48} = 7.5$ days ($15/2$), $\frac{360}{60} = 6$ days, $\frac{360}{72} = 5$ days. We need $\text{LCM}\left(\frac{15}{2}, 6, 5\right) = \frac{\text{LCM}(15, 6, 5)}{\text{HCF}(2, 1, 1)} = \frac{30}{1} = 30$ days.",
        "1M for round times; 1M for LCM method; 1M for 30 days.", "HCF and LCM", "Hard"
    ))
    items.append(subj_q(
        r"Show that $7 - 2\sqrt{5}$ is irrational, given that $\sqrt{5}$ is irrational.",
        "Real Numbers", r"Proof by contradiction.",
        r"Assume $7 - 2\sqrt{5} = r$ is rational. Then $2\sqrt{5} = 7 - r \implies \sqrt{5} = \frac{7 - r}{2}$, which is rational because $r$ is rational. This contradicts the irrationality of $\sqrt{5}$. Hence $7 - 2\sqrt{5}$ is irrational.",
        "1M for assumption; 1M for isolating $\sqrt{5}$; 1M for contradiction.", "Irrational Numbers", "Easy"
    ))
    items.append(subj_q(
        r"If $p$ and $q$ are two distinct prime numbers, find $\text{HCF}(p^3 q^2, p^2 q^4)$ and $\text{LCM}(p^3 q^2, p^2 q^4)$, and verify that $\text{HCF} \times \text{LCM} = \text{product of numbers}$.",
        "Real Numbers", r"$\text{HCF} = p^2q^2$, $\text{LCM} = p^3q^4$",
        r"$\text{HCF} = p^2q^2$, $\text{LCM} = p^3q^4$. $\text{HCF} \times \text{LCM} = p^{2+3} q^{2+4} = p^5 q^6$, which equals $(p^3 q^2)(p^2 q^4) = p^5 q^6$.",
        "1M for HCF; 1M for LCM; 1M for verification.", "HCF and LCM", "Easy"
    ))

    # 2. Polynomials (15 SAs)
    items.append(subj_q(
        r"Find the zeroes of the polynomial $4s^2 - 4s + 1$ and verify the relationship between the zeroes and the coefficients.",
        "Polynomials", r"Zeroes: $\frac{1}{2}, \frac{1}{2}$",
        r"$4s^2 - 4s + 1 = (2s - 1)^2 = 0 \implies s = \frac{1}{2}, \frac{1}{2}$. Sum $= \frac{1}{2} + \frac{1}{2} = 1 = -\frac{-4}{4}$; Product $= \frac{1}{2} \times \frac{1}{2} = \frac{1}{4} = \frac{1}{4}$.",
        "1M for factorisation; 1M for zeroes; 1M for verification.", "Relationship between Zeroes and Coefficients", "Easy"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of the quadratic polynomial $f(x) = x^2 - px + q$, prove that $\frac{\alpha^2}{\beta^2} + \frac{\beta^2}{\alpha^2} = \frac{p^4}{q^2} - \frac{4p^2}{q} + 2$.",
        "Polynomials", r"Identity proved.",
        r"$\alpha + \beta = p$, $\alpha\beta = q$. $\alpha^2 + \beta^2 = p^2 - 2q$. Now $\frac{\alpha^2}{\beta^2} + \frac{\beta^2}{\alpha^2} = \frac{\alpha^4 + \beta^4}{\alpha^2\beta^2} = \frac{(\alpha^2 + \beta^2)^2 - 2\alpha^2\beta^2}{q^2} = \frac{(p^2 - 2q)^2 - 2q^2}{q^2} = \frac{p^4 - 4p^2 q + 2q^2}{q^2} = \frac{p^4}{q^2} - \frac{4p^2}{q} + 2$.",
        "1M for $\alpha+\beta, \alpha\beta$; 1M for $\alpha^4+\beta^4$; 1M for simplification.", "Relationship between Zeroes and Coefficients", "Hard"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are zeroes of $2x^2 - 5x + 7$, find a quadratic polynomial whose zeroes are $2\alpha + 3\beta$ and $3\alpha + 2\beta$.",
        "Polynomials", r"$2x^2 - 25x + 82$ (or $k(x^2 - \frac{25}{2}x + 41)$)",
        r"$\alpha + \beta = \frac{5}{2}$, $\alpha\beta = \frac{7}{2}$. New sum $S = 5(\alpha + \beta) = \frac{25}{2}$. New product $P = (2\alpha + 3\beta)(3\alpha + 2\beta) = 6(\alpha^2 + \beta^2) + 13\alpha\beta = 6(\alpha+\beta)^2 + \alpha\beta = 6\left(\frac{25}{4}\right) + \frac{7}{2} = \frac{75 + 7}{2} = 41$. Polynomial: $2x^2 - 25x + 82$.",
        "1M for new sum; 1M for new product = 41; 1M for polynomial.", "Relationship between Zeroes and Coefficients", "Hard"
    ))
    items.append(subj_q(
        r"Find the zeroes of $x^2 - 2x - 8$ and verify the relationship between the zeroes and coefficients.",
        "Polynomials", r"Zeroes: $4, -2$",
        r"$x^2 - 2x - 8 = (x - 4)(x + 2) = 0 \implies x = 4, -2$. Sum $= 4 + (-2) = 2 = -\frac{-2}{1}$; Product $= 4(-2) = -8 = \frac{-8}{1}$.",
        "1M for zeroes; 1M for sum check; 1M for product check.", "Relationship between Zeroes and Coefficients", "Easy"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of $p(x) = 3x^2 - 6x + 4$, find the value of $\frac{\alpha}{\beta} + \frac{\beta}{\alpha} + 2\left(\frac{1}{\alpha} + \frac{1}{\beta}\right) + 3\alpha\beta$.",
        "Polynomials", r"$8$",
        r"$\alpha + \beta = 2$, $\alpha\beta = \frac{4}{3}$. $\frac{\alpha}{\beta} + \frac{\beta}{\alpha} = \frac{(\alpha+\beta)^2 - 2\alpha\beta}{\alpha\beta} = \frac{4 - 8/3}{4/3} = 1$. Also $2\left(\frac{\alpha+\beta}{\alpha\beta}\right) = 2\left(\frac{2}{4/3}\right) = 3$, and $3\alpha\beta = 4$. Total $= 1 + 3 + 4 = 8$.",
        "1M for $\alpha+\beta, \alpha\beta$; 1M for each term; 1M for sum = 8.", "Relationship between Zeroes and Coefficients", "Hard"
    ))
    items.append(subj_q(
        r"Find a quadratic polynomial whose zeroes are $\frac{1}{2}$ and $-\frac{3}{4}$, and verify the relationship between its zeroes and coefficients.",
        "Polynomials", r"$8x^2 + 2x - 3$",
        r"Sum $= \frac{1}{2} - \frac{3}{4} = -\frac{1}{4}$; Product $= -\frac{3}{8}$. Polynomial $= k\left(x^2 + \frac{1}{4}x - \frac{3}{8}\right)$. Taking $k = 8$ gives $8x^2 + 2x - 3$. Verification: $-\frac{b}{a} = -\frac{2}{8} = -\frac{1}{4}$, $\frac{c}{a} = -\frac{3}{8}$.",
        "1M for sum and product; 1M for polynomial; 1M for verification.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"If the squared difference of the zeroes of the quadratic polynomial $f(x) = x^2 + px + 45$ is equal to $144$, find the value of $p$.",
        "Polynomials", r"$p = \pm 18$",
        r"$\alpha + \beta = -p$, $\alpha\beta = 45$. $(\alpha - \beta)^2 = (\alpha + \beta)^2 - 4\alpha\beta = p^2 - 180 = 144 \implies p^2 = 324 \implies p = \pm 18$.",
        "1M for identity; 1M for $p^2 = 324$; 1M for $p = \pm 18$.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"Find the zeroes of $2\sqrt{3}x^2 - 5x + \sqrt{3}$ and verify the relationship between the zeroes and coefficients.",
        "Polynomials", r"Zeroes: $\frac{\sqrt{3}}{2}, \frac{1}{\sqrt{3}}$",
        r"$2\sqrt{3}x^2 - 3x - 2x + \sqrt{3} = \sqrt{3}x(2x - \sqrt{3}) - 1(2x - \sqrt{3}) = (2x - \sqrt{3})(\sqrt{3}x - 1) = 0 \implies x = \frac{\sqrt{3}}{2}, \frac{1}{\sqrt{3}}$. Sum $= \frac{3+2}{2\sqrt{3}} = \frac{5}{2\sqrt{3}} = -\frac{-5}{2\sqrt{3}}$; Product $= \frac{1}{2} = \frac{\sqrt{3}}{2\sqrt{3}}$.",
        "1M for factorisation; 1M for zeroes; 1M for verification.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of $x^2 - 6x + k$ such that $3\alpha + 2\beta = 20$, find the value of $k$.",
        "Polynomials", r"$k = -16$",
        r"$\alpha + \beta = 6$ and $3\alpha + 2\beta = 20$. Multiplying first by $2$: $2\alpha + 2\beta = 12$. Subtracting gives $\alpha = 8$, so $\beta = -2$. Then $k = \alpha\beta = 8(-2) = -16$.",
        "1M for $\alpha+\beta=6$; 1M for $\alpha=8, \beta=-2$; 1M for $k=-16$.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"If $\alpha$ and $\beta$ are the zeroes of $p(x) = 4x^2 - 5x - 1$, find the value of $\alpha^3 + \beta^3$.",
        "Polynomials", r"$\frac{185}{64}$",
        r"$\alpha + \beta = \frac{5}{4}$, $\alpha\beta = -\frac{1}{4}$. $\alpha^3 + \beta^3 = (\alpha + \beta)^3 - 3\alpha\beta(\alpha + \beta) = \left(\frac{5}{4}\right)^3 - 3\left(-\frac{1}{4}\right)\left(\frac{5}{4}\right) = \frac{125}{64} + \frac{15}{16} = \frac{125 + 60}{64} = \frac{185}{64}$.",
        "1M for sum/product; 1M for cubic identity; 1M for 185/64.", "Relationship between Zeroes and Coefficients", "Hard"
    ))
    items.append(subj_q(
        r"Find a quadratic polynomial whose zeroes are $\frac{1}{\alpha}$ and $\frac{1}{\beta}$, where $\alpha, \beta$ are the zeroes of $6x^2 - 5x + 1$.",
        "Polynomials", r"$x^2 - 5x + 6$",
        r"For $6x^2 - 5x + 1$, $\alpha + \beta = \frac{5}{6}$ and $\alpha\beta = \frac{1}{6}$. New sum $= \frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha+\beta}{\alpha\beta} = 5$. New product $= \frac{1}{\alpha\beta} = 6$. Polynomial: $x^2 - 5x + 6$.",
        "1M for $\alpha+\beta, \alpha\beta$; 1M for new sum and product; 1M for polynomial.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"Find the value of $k$ if the zeroes of $kx^2 + 4x + 4$ satisfy $\alpha^2 + \beta^2 = 24$.",
        "Polynomials", r"$k = -1$ or $k = \frac{2}{3}$",
        r"$\alpha + \beta = -\frac{4}{k}$, $\alpha\beta = \frac{4}{k}$. $\left(-\frac{4}{k}\right)^2 - 2\left(\frac{4}{k}\right) = 24 \implies \frac{16}{k^2} - \frac{8}{k} = 24 \implies 24k^2 + 8k - 16 = 0 \implies 3k^2 + k - 2 = 0 \implies (3k - 2)(k + 1) = 0 \implies k = \frac{2}{3}, -1$.",
        "1M for relation; 1M for quadratic in k; 1M for both values.", "Relationship between Zeroes and Coefficients", "Hard"
    ))
    items.append(subj_q(
        r"Find the zeroes of the quadratic polynomial $5x^2 - 4 - 8x$ and verify the relationship between zeroes and coefficients.",
        "Polynomials", r"Zeroes: $2, -\frac{2}{5}$",
        r"$5x^2 - 8x - 4 = 5x^2 - 10x + 2x - 4 = (5x + 2)(x - 2) = 0 \implies x = -\frac{2}{5}, 2$. Sum $= \frac{8}{5} = -\frac{-8}{5}$; Product $= -\frac{4}{5}$.",
        "1M for zeroes; 1M for sum check; 1M for product check.", "Relationship between Zeroes and Coefficients", "Easy"
    ))
    items.append(subj_q(
        r"If one zero of $3x^2 - 8x + 2k + 1$ is seven times the other, find the value of $k$.",
        "Polynomials", r"$k = \frac{2}{3}$",
        r"Let zeroes be $\alpha$ and $7\alpha$. Sum $= 8\alpha = \frac{8}{3} \implies \alpha = \frac{1}{3}$. Product $= 7\alpha^2 = \frac{2k + 1}{3} \implies 7\left(\frac{1}{9}\right) = \frac{2k + 1}{3} \implies \frac{7}{3} = 2k + 1 \implies 2k = \frac{4}{3} \implies k = \frac{2}{3}$.",
        "1M for $\alpha = 1/3$; 1M for product equation; 1M for $k = 2/3$.", "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(subj_q(
        r"For what value of $p$ is $(-4)$ a zero of the polynomial $x^2 - 2x - (7p + 3)$? Also find the other zero.",
        "Polynomials", r"$p = 3$; other zero $= 6$",
        r"Putting $x = -4$: $(-4)^2 - 2(-4) - (7p + 3) = 0 \implies 16 + 8 - 7p - 3 = 0 \implies 7p = 21 \implies p = 3$. Sum of zeroes $= 2 \implies -4 + \beta = 2 \implies \beta = 6$.",
        "1M for substituting $-4$; 1M for $p = 3$; 1M for other zero = 6.", "Zeroes of a Polynomial", "Easy"
    ))

    # 3. Pair of Linear Equations in Two Variables (15 SAs)
    items.append(subj_q(
        r"A fraction becomes $\frac{9}{11}$ if $2$ is added to both the numerator and the denominator. If $3$ is added to both the numerator and the denominator, it becomes $\frac{5}{6}$. Find the fraction.",
        "Pair of Linear Equations in Two Variables", r"$\frac{7}{9}$",
        r"Let fraction be $\frac{x}{y}$. $\frac{x+2}{y+2} = \frac{9}{11} \implies 11x - 9y = -4$, and $\frac{x+3}{y+3} = \frac{5}{6} \implies 6x - 5y = -3$. Solving gives $y = 9$ and $x = 7$. Fraction is $\frac{7}{9}$.",
        "1M for first equation; 1M for second equation; 1M for 7/9.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Five years hence, the age of Jacob will be three times that of his son. Five years ago, Jacob's age was seven times that of his son. What are their present ages?",
        "Pair of Linear Equations in Two Variables", r"Jacob: $40$ years, Son: $10$ years",
        r"Let Jacob's age $= x$, son's age $= y$. $x + 5 = 3(y + 5) \implies x - 3y = 10$; $x - 5 = 7(y - 5) \implies x - 7y = -30$. Subtracting gives $4y = 40 \implies y = 10$, and $x = 40$.",
        "1M for equations; 1M for solving $y = 10$; 1M for $x = 40$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"The sum of the digits of a two-digit number is $9$. Also, nine times this number is twice the number obtained by reversing the order of the digits. Find the number.",
        "Pair of Linear Equations in Two Variables", r"$18$",
        r"Let the number be $10x + y$. $x + y = 9$ and $9(10x + y) = 2(10y + x) \implies 88x - 11y = 0 \implies y = 8x$. Substituting gives $9x = 9 \implies x = 1, y = 8$. Number is $18$.",
        "1M for equations; 1M for $y = 8x$; 1M for $18$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Meena went to a bank to withdraw ₹$2000$. She asked the cashier to give her ₹$50$ and ₹$100$ notes only. Meena got $25$ notes in all. Find how many notes of ₹$50$ and ₹$100$ she received.",
        "Pair of Linear Equations in Two Variables", r"$10$ notes of ₹$50$ and $15$ notes of ₹$100$",
        r"Let ₹$50$ notes $= x$, ₹$100$ notes $= y$. $x + y = 25$ and $50x + 100y = 2000 \implies x + 2y = 40$. Subtracting gives $y = 15$, and $x = 10$.",
        "1M for equations; 1M for $y = 15$; 1M for $x = 10$.", "Word Problems", "Easy"
    ))
    items.append(subj_q(
        r"A lending library has a fixed charge for the first three days and an additional charge for each day thereafter. Saritha paid ₹$27$ for a book kept for seven days, while Susy paid ₹$21$ for the book she kept for five days. Find the fixed charge and the charge for each extra day.",
        "Pair of Linear Equations in Two Variables", r"Fixed charge $= ₹15$, Extra charge $= ₹3/\text{day}$",
        r"Let fixed charge $= x$, extra charge/day $= y$. $x + 4y = 27$ and $x + 2y = 21$. Subtracting gives $2y = 6 \implies y = 3$, and $x = 21 - 6 = 15$.",
        "1M for equations; 1M for $y = 3$; 1M for $x = 15$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Solve $2x + 3y = 11$ and $2x - 4y = -24$ and hence find the value of $m$ for which $y = mx + 3$.",
        "Pair of Linear Equations in Two Variables", r"$x = -2, y = 5, m = -1$",
        r"Subtracting the two equations: $7y = 35 \implies y = 5$. Then $2x + 15 = 11 \implies x = -2$. Substituting into $y = mx + 3$: $5 = -2m + 3 \implies 2m = -2 \implies m = -1$.",
        "1M for $y = 5$; 1M for $x = -2$; 1M for $m = -1$.", "Elimination Method", "Easy"
    ))
    items.append(subj_q(
        r"For which values of $a$ and $b$ does the pair of linear equations $2x + 3y = 7$ and $(a - b)x + (a + b)y = 3a + b - 2$ have an infinite number of solutions?",
        "Pair of Linear Equations in Two Variables", r"$a = 5, b = 1$",
        r"$\frac{2}{a - b} = \frac{3}{a + b} = \frac{7}{3a + b - 2}$. From first two: $2a + 2b = 3a - 3b \implies a = 5b$. From first and third: $6a + 2b - 4 = 7a - 7b \implies a - 9b = -4$. Putting $a = 5b$ gives $-4b = -4 \implies b = 1$, $a = 5$.",
        "1M for ratio conditions; 1M for $a = 5b$; 1M for $a=5, b=1$.", "Graphical Method and Consistency", "Hard"
    ))
    items.append(subj_q(
        r"The present age of a father is three years more than three times the age of his son. Three years hence, father's age will be $10$ years more than twice the age of the son. Determine their present ages.",
        "Pair of Linear Equations in Two Variables", r"Father: $33$ years, Son: $10$ years",
        r"Let son's age $= y$, father's age $= x$. $x = 3y + 3$ and $x + 3 = 2(y + 3) + 10 \implies x - 2y = 13$. Substituting $x = 3y + 3$ gives $y + 3 = 13 \implies y = 10$, and $x = 33$.",
        "1M for equations; 1M for $y = 10$; 1M for $x = 33$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"If $16$ is subtracted from twice the greater of two numbers, the result is half the other number. If $1$ is subtracted from half the greater number, the result is still half the other number. Find the two numbers.",
        "Pair of Linear Equations in Two Variables", r"$10$ and $8$",
        r"Let greater $= x$, smaller $= y$. $2x - 16 = \frac{y}{2}$ and $\frac{x}{2} - 1 = \frac{y}{2}$. Equating $\frac{y}{2}$: $2x - 16 = \frac{x}{2} - 1 \implies \frac{3x}{2} = 15 \implies x = 10$. Then $\frac{y}{2} = 5 - 1 = 4 \implies y = 8$.",
        "1M for equations; 1M for $x = 10$; 1M for $y = 8$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"The ratio of incomes of two persons is $9 : 7$ and the ratio of their expenditures is $4 : 3$. If each of them manages to save ₹$2000$ per month, find their monthly incomes.",
        "Pair of Linear Equations in Two Variables", r"₹$18000$ and ₹$14000$",
        r"Let incomes be $9x, 7x$ and expenditures $4y, 3y$. $9x - 4y = 2000$ and $7x - 3y = 2000$. Eliminating $y$: $27x - 12y = 6000$ and $28x - 12y = 8000 \implies x = 2000$. Incomes are ₹$18000$ and ₹$14000$.",
        "1M for equations; 1M for $x = 2000$; 1M for both incomes.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Solve graphically or algebraically and find the vertices of the triangle formed by the lines $2x - y = 2$, $4x + 3y = 24$, and the $x$-axis.",
        "Pair of Linear Equations in Two Variables", r"$(1, 0)$, $(6, 0)$, and $(3, 4)$",
        r"Line 1 meets $x$-axis ($y=0$) at $(1, 0)$. Line 2 meets $x$-axis at $(6, 0)$. Solving $2x - y = 2$ and $4x + 3y = 24$: multiply first by $3$ to get $6x - 3y = 6$; adding gives $10x = 30 \implies x = 3, y = 4$. Vertices are $(1, 0), (6, 0), (3, 4)$.",
        "1M for $x$-axis intercepts; 1M for intersection $(3,4)$; 1M for all three vertices.", "Graphical Method and Consistency", "Medium"
    ))
    items.append(subj_q(
        r"Two years ago, Salim was thrice as old as his daughter and six years later, he will be four years older than twice her age. How old are they now?",
        "Pair of Linear Equations in Two Variables", r"Salim: $38$ years, Daughter: $14$ years",
        r"Let Salim $= x$, daughter $= y$. $x - 2 = 3(y - 2) \implies x - 3y = -4$, and $x + 6 = 2(y + 6) + 4 \implies x - 2y = 10$. Subtracting gives $y = 14$, and $x = 38$.",
        "1M for equations; 1M for $y = 14$; 1M for $x = 38$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"A chemist has one solution containing $50\%$ acid and a second one containing $25\%$ acid. How much of each should be used to make $10$ litres of a $40\%$ acid solution?",
        "Pair of Linear Equations in Two Variables", r"$6$ litres of $50\%$ and $4$ litres of $25\%$ solution",
        r"$x + y = 10$ and $0.50x + 0.25y = 0.40(10) = 4 \implies 2x + y = 16$. Subtracting gives $x = 6$ litres and $y = 4$ litres.",
        "1M for equations; 1M for $x = 6$; 1M for $y = 4$.", "Word Problems", "Hard"
    ))
    items.append(subj_q(
        r"Solve the following pair of linear equations: $152x - 378y = -74$ and $-378x + 152y = -604$.",
        "Pair of Linear Equations in Two Variables", r"$x = 2, y = 1$",
        r"Adding: $-226(x + y) = -678 \implies x + y = 3$. Subtracting: $530(x - y) = 530 \implies x - y = 1$. Solving gives $2x = 4 \implies x = 2$ and $y = 1$.",
        "1M for $x+y=3$; 1M for $x-y=1$; 1M for $x=2, y=1$.", "Elimination Method", "Medium"
    ))
    items.append(subj_q(
        r"The cost of $2\text{ kg}$ of apples and $1\text{ kg}$ of grapes on a day was found to be ₹$160$. After a month, the cost of $4\text{ kg}$ of apples and $2\text{ kg}$ of grapes is ₹$300$. Represent this algebraically and check whether a unique price pair exists.",
        "Pair of Linear Equations in Two Variables", r"No unique solution (inconsistent/parallel lines)",
        r"Equations: $2x + y = 160$ and $4x + 2y = 300$. Here $\frac{2}{4} = \frac{1}{2} \neq \frac{160}{300}$. Since $\frac{a_1}{a_2} = \frac{b_1}{b_2} \neq \frac{c_1}{c_2}$, the lines are parallel and no solution exists.",
        "1M for equations; 1M for ratio comparison; 1M for conclusion.", "Graphical Method and Consistency", "Easy"
    ))

    # 4. Quadratic Equations (15 SAs)
    items.append(subj_q(
        r"Find two consecutive odd positive integers, sum of whose squares is $290$.",
        "Quadratic Equations", r"$11$ and $13$",
        r"Let integers be $x$ and $x+2$. $x^2 + (x+2)^2 = 290 \implies 2x^2 + 4x - 286 = 0 \implies x^2 + 2x - 143 = 0 \implies (x + 13)(x - 11) = 0$. Since $x > 0$, $x = 11$ and $x + 2 = 13$.",
        "1M for quadratic equation; 1M for factorisation; 1M for $11, 13$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"The altitude of a right triangle is $7\text{ cm}$ less than its base. If the hypotenuse is $13\text{ cm}$, find the other two sides.",
        "Quadratic Equations", r"Base $= 12\text{ cm}$, Altitude $= 5\text{ cm}$",
        r"Let base $= x\text{ cm}$, altitude $= (x - 7)\text{ cm}$. $x^2 + (x - 7)^2 = 13^2 \implies 2x^2 - 14x - 120 = 0 \implies x^2 - 7x - 60 = 0 \implies (x - 12)(x + 5) = 0$. Since $x > 0$, $x = 12\text{ cm}$, altitude $= 5\text{ cm}$.",
        "1M for Pythagoras equation; 1M for $x^2 - 7x - 60 = 0$; 1M for sides.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Find the roots of the equation $\frac{1}{x + 4} - \frac{1}{x - 7} = \frac{11}{30}$ ($x \neq -4, 7$).",
        "Quadratic Equations", r"$x = 1, 2$",
        r"$\frac{(x - 7) - (x + 4)}{(x + 4)(x - 7)} = \frac{11}{30} \implies \frac{-11}{x^2 - 3x - 28} = \frac{11}{30} \implies x^2 - 3x - 28 = -30 \implies x^2 - 3x + 2 = 0 \implies (x - 1)(x - 2) = 0 \implies x = 1, 2$.",
        "1M for simplifying LHS; 1M for $x^2 - 3x + 2 = 0$; 1M for $1, 2$.", "Quadratic Formula", "Medium"
    ))
    items.append(subj_q(
        r"The sum of the reciprocals of Rehman's ages (in years) $3$ years ago and $5$ years from now is $\frac{1}{3}$. Find his present age.",
        "Quadratic Equations", r"$7$ years",
        r"Let present age $= x$. $\frac{1}{x - 3} + \frac{1}{x + 5} = \frac{1}{3} \implies \frac{2x + 2}{x^2 + 2x - 15} = \frac{1}{3} \implies x^2 - 4x - 21 = 0 \implies (x - 7)(x + 3) = 0$. Since $x > 0$, $x = 7$ years.",
        "1M for equation; 1M for $x^2 - 4x - 21 = 0$; 1M for $7$ years.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"If the roots of the quadratic equation $(b - c)x^2 + (c - a)x + (a - b) = 0$ are equal, prove that $2b = a + c$.",
        "Quadratic Equations", r"Proof using discriminant $D = 0$.",
        r"For equal roots, $D = (c - a)^2 - 4(b - c)(a - b) = 0 \implies c^2 - 2ac + a^2 - 4(ab - b^2 - ac + bc) = 0 \implies a^2 + c^2 + 4b^2 + 2ac - 4ab - 4bc = 0 \implies (a + c - 2b)^2 = 0 \implies 2b = a + c$.",
        "1M for $D = 0$; 1M for expanding into perfect square; 1M for $2b = a + c$.", "Nature of Roots", "Hard"
    ))
    items.append(subj_q(
        r"A cottage industry produces a certain number of pottery articles in a day. It was observed that the cost of production of each article (in ₹) was $3$ more than twice the number of articles produced on that day. If the total cost of production on that day was ₹$90$, find the number of articles produced and the cost of each article.",
        "Quadratic Equations", r"$6$ articles, ₹$15$ each",
        r"Let articles $= x$, cost/article $= 2x + 3$. $x(2x + 3) = 90 \implies 2x^2 + 3x - 90 = 0 \implies (2x + 15)(x - 6) = 0$. Since $x > 0$, $x = 6$, cost $= 2(6) + 3 = ₹15$.",
        "1M for equation; 1M for $x = 6$; 1M for cost ₹15.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Solve for $x$: $9x^2 - 9(a + b)x + (2a^2 + 5ab + 2b^2) = 0$.",
        "Quadratic Equations", r"$x = \frac{2a + b}{3}, \frac{a + 2b}{3}$",
        r"$2a^2 + 5ab + 2b^2 = (2a + b)(a + 2b)$. Note $3(2a + b) + 3(a + 2b) = 9(a + b)$. So $[3x - (2a + b)][3x - (a + 2b)] = 0 \implies x = \frac{2a + b}{3}, \frac{a + 2b}{3}$.",
        "1M for factoring constant term; 1M for factorising quadratic; 1M for roots.", "Solution by Factorisation", "Hard"
    ))
    items.append(subj_q(
        r"Is it possible to design a rectangular park of perimeter $80\text{ m}$ and area $400\text{ m}^2$? If so, find its length and breadth.",
        "Quadratic Equations", r"Yes; Length $= 20\text{ m}$, Breadth $= 20\text{ m}$",
        r"$l + b = 40 \implies b = 40 - l$. Area $l(40 - l) = 400 \implies l^2 - 40l + 400 = 0 \implies (l - 20)^2 = 0$. Since $D = 0 \ge 0$, it is possible: $l = 20\text{ m}, b = 20\text{ m}$.",
        "1M for equation; 1M for $D \ge 0$ check; 1M for $20\text{ m} \times 20\text{ m}$.", "Nature of Roots", "Easy"
    ))
    items.append(subj_q(
        r"A train travels $360\text{ km}$ at a uniform speed. If the speed had been $5\text{ km/h}$ more, it would have taken $1$ hour less for the same journey. Find the speed of the train.",
        "Quadratic Equations", r"$40\text{ km/h}$",
        r"Let speed $= x\text{ km/h}$. $\frac{360}{x} - \frac{360}{x + 5} = 1 \implies 360(5) = x(x + 5) \implies x^2 + 5x - 1800 = 0 \implies (x + 45)(x - 40) = 0$. Since $x > 0$, $x = 40\text{ km/h}$.",
        "1M for time equation; 1M for $x^2 + 5x - 1800 = 0$; 1M for $40\text{ km/h}$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"Find the value of $k$ for which the quadratic equation $(k + 4)x^2 + (k + 1)x + 1 = 0$ has equal roots.",
        "Quadratic Equations", r"$k = 5$ or $k = -3$",
        r"$D = (k + 1)^2 - 4(k + 4)(1) = 0 \implies k^2 + 2k + 1 - 4k - 16 = 0 \implies k^2 - 2k - 15 = 0 \implies (k - 5)(k + 3) = 0 \implies k = 5$ or $-3$.",
        "1M for $D = 0$; 1M for $k^2 - 2k - 15 = 0$; 1M for $5, -3$.", "Nature of Roots", "Medium"
    ))
    items.append(subj_q(
        r"The difference of squares of two numbers is $180$. The square of the smaller number is $8$ times the larger number. Find the two numbers.",
        "Quadratic Equations", r"$18$ and $12$ (or $18$ and $-12$)",
        r"Let larger $= x$, smaller $= y$. $y^2 = 8x$ and $x^2 - y^2 = 180 \implies x^2 - 8x - 180 = 0 \implies (x - 18)(x + 10) = 0$. Since $y^2 = 8x \ge 0$, $x = 18$, so $y^2 = 144 \implies y = \pm 12$.",
        "1M for $x^2 - 8x - 180 = 0$; 1M for $x = 18$; 1M for $y = \pm 12$.", "Word Problems", "Medium"
    ))
    items.append(subj_q(
        r"If the equation $(1 + m^2)x^2 + 2mcx + c^2 - a^2 = 0$ has equal roots, show that $c^2 = a^2(1 + m^2)$.",
        "Quadratic Equations", r"Proof using $D = 0$.",
        r"$D = (2mc)^2 - 4(1 + m^2)(c^2 - a^2) = 0 \implies 4m^2c^2 - 4(c^2 - a^2 + m^2c^2 - m^2a^2) = 0 \implies -c^2 + a^2 + m^2a^2 = 0 \implies c^2 = a^2(1 + m^2)$.",
        "1M for $D = 0$; 1M for expansion/cancellation; 1M for result.", "Nature of Roots", "Hard"
    ))
    items.append(subj_q(
        r"Find the roots of $\frac{1}{2x - 3} + \frac{1}{x - 5} = 1$ ($x \neq \frac{3}{2}, 5$).",
        "Quadratic Equations", r"$x = \frac{8 \pm 3\sqrt{2}}{2}$",
        r"$\frac{(x - 5) + (2x - 3)}{(2x - 3)(x - 5)} = 1 \implies 3x - 8 = 2x^2 - 13x + 15 \implies 2x^2 - 16x + 23 = 0$. Using quadratic formula, $x = \frac{16 \pm \sqrt{256 - 184}}{4} = \frac{16 \pm \sqrt{72}}{4} = \frac{8 \pm 3\sqrt{2}}{2}$.",
        "1M for simplifying to $2x^2 - 16x + 23 = 0$; 1M for formula; 1M for roots.", "Quadratic Formula", "Hard"
    ))
    items.append(subj_q(
        r"A natural number, when increased by $12$, equals $160$ times its reciprocal. Find the number.",
        "Quadratic Equations", r"$8$",
        r"Let the natural number be $x$. $x + 12 = \frac{160}{x} \implies x^2 + 12x - 160 = 0 \implies (x + 20)(x - 8) = 0$. Since $x$ is a natural number, $x = 8$.",
        "1M for equation; 1M for factorisation; 1M for $8$.", "Word Problems", "Easy"
    ))
    items.append(subj_q(
        r"Solve for $x$: $4x^2 - 4a^2x + (a^4 - b^4) = 0$.",
        "Quadratic Equations", r"$x = \frac{a^2 + b^2}{2}, \frac{a^2 - b^2}{2}$",
        r"$a^4 - b^4 = (a^2 - b^2)(a^2 + b^2)$. Notice $2(a^2 - b^2) + 2(a^2 + b^2) = 4a^2$. Thus $[2x - (a^2 + b^2)][2x - (a^2 - b^2)] = 0 \implies x = \frac{a^2 + b^2}{2}, \frac{a^2 - b^2}{2}$.",
        "1M for factoring $a^4 - b^4$; 1M for factorising quadratic; 1M for roots.", "Solution by Factorisation", "Hard"
    ))

    # 5. Arithmetic Progressions (15 SAs)
    items.append(subj_q(
        r"How many terms of the AP $9, 17, 25, \dots$ must be taken to give a sum of $636$?",
        "Arithmetic Progressions", r"$12$ terms",
        r"$a = 9, d = 8$. $\frac{n}{2}[2(9) + (n - 1)8] = 636 \implies n(9 + 4n - 4) = 636 \implies 4n^2 + 5n - 636 = 0 \implies (4n + 53)(n - 12) = 0$. Since $n \in \mathbb{N}$, $n = 12$.",
        "1M for sum equation; 1M for quadratic $4n^2 + 5n - 636 = 0$; 1M for $n = 12$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"The first term of an AP is $5$, the last term is $45$, and the sum is $400$. Find the number of terms and the common difference.",
        "Arithmetic Progressions", r"$n = 16$, $d = \frac{8}{3}$",
        r"$S_n = \frac{n}{2}(a + l) \implies 400 = \frac{n}{2}(5 + 45) = 25n \implies n = 16$. Now $a_{16} = 5 + 15d = 45 \implies 15d = 40 \implies d = \frac{8}{3}$.",
        "1M for $n = 16$; 1M for $a_{16} = 45$; 1M for $d = 8/3$.", "Sum of First n Terms", "Easy"
    ))
    items.append(subj_q(
        r"Find the sum of all odd numbers between $0$ and $50$.",
        "Arithmetic Progressions", r"$625$",
        r"Odd numbers: $1, 3, 5, \dots, 49$. Here $a = 1, d = 2, l = 49$. $1 + (n - 1)2 = 49 \implies n = 25$. $S_{25} = \frac{25}{2}(1 + 49) = 25 \times 25 = 625$.",
        "1M for AP; 1M for $n = 25$; 1M for $625$.", "Sum of First n Terms", "Easy"
    ))
    items.append(subj_q(
        r"If the sum of the first $7$ terms of an AP is $49$ and that of $17$ terms is $289$, find the sum of the first $n$ terms.",
        "Arithmetic Progressions", r"$n^2$",
        r"$\frac{7}{2}(2a + 6d) = 49 \implies a + 3d = 7$. $\frac{17}{2}(2a + 16d) = 289 \implies a + 8d = 17$. Subtracting gives $5d = 10 \implies d = 2$ and $a = 1$. Thus $S_n = \frac{n}{2}[2(1) + (n - 1)2] = n^2$.",
        "1M for two linear equations; 1M for $a=1, d=2$; 1M for $S_n = n^2$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"Which term of the AP $121, 117, 113, \dots$ is its first negative term?",
        "Arithmetic Progressions", r"$32^{\text{nd}}$ term ($-3$)",
        r"$a = 121, d = -4$. Need $a_n < 0 \implies 121 + (n - 1)(-4) < 0 \implies 125 - 4n < 0 \implies n > 31.25$. Thus the $32^{\text{nd}}$ term is the first negative term.",
        "1M for inequality $a_n < 0$; 1M for $n > 31.25$; 1M for $32^{\text{nd}}$ term.", "nth Term of an AP", "Medium"
    ))
    items.append(subj_q(
        r"The sum of the $4^{\text{th}}$ and $8^{\text{th}}$ terms of an AP is $24$ and the sum of the $6^{\text{th}}$ and $10^{\text{th}}$ terms is $44$. Find the first three terms of the AP.",
        "Arithmetic Progressions", r"$-13, -8, -3$",
        r"$(a + 3d) + (a + 7d) = 24 \implies a + 5d = 12$. $(a + 5d) + (a + 9d) = 44 \implies a + 7d = 22$. Subtracting gives $2d = 10 \implies d = 5$, so $a = -13$. First three terms: $-13, -8, -3$.",
        "1M for equations; 1M for $a=-13, d=5$; 1M for first three terms.", "nth Term of an AP", "Medium"
    ))
    items.append(subj_q(
        r"A sum of ₹$700$ is to be used to give seven cash prizes to students of a school for their overall academic performance. If each prize is ₹$20$ less than its preceding prize, find the value of each of the prizes.",
        "Arithmetic Progressions", r"₹$160, 140, 120, 100, 80, 60, 40$",
        r"Here $n = 7, d = -20, S_7 = 700$. $\frac{7}{2}[2a + 6(-20)] = 700 \implies 2a - 120 = 200 \implies a = 160$. Prizes are ₹$160, ₹140, ₹120, ₹100, ₹80, ₹60, ₹40$.",
        "1M for $S_7 = 700$ equation; 1M for $a = 160$; 1M for all 7 prizes.", "Sum of First n Terms", "Easy"
    ))
    items.append(subj_q(
        r"Find the $20^{\text{th}}$ term from the last term of the AP $3, 8, 13, \dots, 253$, and also find the sum of all terms of this AP.",
        "Arithmetic Progressions", r"$20^{\text{th}}$ from end $= 158$, Sum $= 6528$",
        r"From end, $a' = 253, d' = -5$, so $a'_{20} = 253 + 19(-5) = 158$. Total terms: $3 + (n - 1)5 = 253 \implies n = 51$. Sum $= \frac{51}{2}(3 + 253) = 51 \times 128 = 6528$.",
        "1M for $158$; 1M for $n = 51$; 1M for sum $6528$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"How many multiples of $4$ lie between $10$ and $250$? Find their sum.",
        "Arithmetic Progressions", r"$60$ multiples; Sum $= 7800$",
        r"Multiples: $12, 16, 20, \dots, 248$. $12 + (n - 1)4 = 248 \implies 4(n - 1) = 236 \implies n = 60$. Sum $= \frac{60}{2}(12 + 248) = 30 \times 260 = 7800$.",
        "1M for AP; 1M for $n = 60$; 1M for sum $7800$.", "Sum of First n Terms", "Easy"
    ))
    items.append(subj_q(
        r"If $m$ times the $m^{\text{th}}$ term of an AP is equal to $n$ times its $n^{\text{th}}$ term ($m \neq n$), show that the $(m + n)^{\text{th}}$ term of the AP is zero.",
        "Arithmetic Progressions", r"$a_{m+n} = 0$",
        r"$m[a + (m - 1)d] = n[a + (n - 1)d] \implies a(m - n) + d[m^2 - n^2 - (m - n)] = 0$. Dividing by $(m - n) \neq 0$: $a + (m + n - 1)d = 0 \implies a_{m+n} = 0$.",
        "1M for setting up equation; 1M for factoring $(m-n)$; 1M for $a_{m+n} = 0$.", "nth Term of an AP", "Hard"
    ))
    items.append(subj_q(
        r"Find the sum of the first $25$ terms of an AP whose $n^{\text{th}}$ term is given by $a_n = 7 - 3n$.",
        "Arithmetic Progressions", r"$-800$",
        r"$a_1 = 7 - 3(1) = 4$, $a_{25} = 7 - 3(25) = -68$. $S_{25} = \frac{25}{2}(a_1 + a_{25}) = \frac{25}{2}(4 - 68) = 25(-32) = -800$.",
        "1M for $a_1, a_{25}$; 1M for $S_n$ formula; 1M for $-800$.", "Sum of First n Terms", "Easy"
    ))
    items.append(subj_q(
        r"The ratio of the $11^{\text{th}}$ term to the $18^{\text{th}}$ term of an AP is $2 : 3$. Find the ratio of the $5^{\text{th}}$ term to the $21^{\text{st}}$ term.",
        "Arithmetic Progressions", r"$1 : 3$",
        r"$\frac{a + 10d}{a + 17d} = \frac{2}{3} \implies 3a + 30d = 2a + 34d \implies a = 4d$. Then $\frac{a_5}{a_{21}} = \frac{a + 4d}{a + 20d} = \frac{8d}{24d} = \frac{1}{3}$.",
        "1M for $a = 4d$; 1M for substituting into $a_5 / a_{21}$; 1M for $1 : 3$.", "nth Term of an AP", "Medium"
    ))
    items.append(subj_q(
        r"Find the sum of all three-digit natural numbers which are divisible by $7$.",
        "Arithmetic Progressions", r"$70336$",
        r"Smallest is $105$, largest is $994$. $105 + (n - 1)7 = 994 \implies 7(n - 1) = 889 \implies n - 1 = 127 \implies n = 128$. Sum $= \frac{128}{2}(105 + 994) = 64 \times 1099 = 70336$.",
        "1M for AP $105, \dots, 994$; 1M for $n = 128$; 1M for $70336$.", "Sum of First n Terms", "Medium"
    ))
    items.append(subj_q(
        r"If the $p^{\text{th}}$ term of an AP is $\frac{1}{q}$ and the $q^{\text{th}}$ term is $\frac{1}{p}$ ($p \neq q$), prove that the sum of its first $pq$ terms is $\frac{1}{2}(pq + 1)$.",
        "Arithmetic Progressions", r"$S_{pq} = \frac{1}{2}(pq + 1)$",
        r"$a + (p - 1)d = \frac{1}{q}$ and $a + (q - 1)d = \frac{1}{p}$. Subtracting gives $(p - q)d = \frac{p - q}{pq} \implies d = \frac{1}{pq}$, and $a = \frac{1}{pq}$. Thus $S_{pq} = \frac{pq}{2}\left[\frac{2}{pq} + (pq - 1)\frac{1}{pq}\right] = \frac{1}{2}(pq + 1)$.",
        "1M for $d = 1/pq$; 1M for $a = 1/pq$; 1M for $S_{pq}$.", "Sum of First n Terms", "Hard"
    ))
    items.append(subj_q(
        r"The angles of a quadrilateral are in AP whose common difference is $10^\circ$. Find the angles.",
        "Arithmetic Progressions", r"$75^\circ, 85^\circ, 95^\circ, 105^\circ$",
        r"Let angles be $a, a+10, a+20, a+30$. Sum $= 4a + 60 = 360 \implies 4a = 300 \implies a = 75^\circ$. Angles are $75^\circ, 85^\circ, 95^\circ, 105^\circ$.",
        "1M for angle sum $= 360^\circ$; 1M for $a = 75^\circ$; 1M for all 4 angles.", "Introduction to AP", "Easy"
    ))

    # 6. Triangles (15 SAs)
    items.append(subj_q(
        r"$ABCD$ is a trapezium in which $AB \parallel DC$ and its diagonals intersect each other at the point $O$. Show that $\frac{AO}{BO} = \frac{CO}{DO}$.",
        "Triangles", r"Proof using BPT or AA similarity.",
        r"Draw $EO \parallel AB \parallel DC$ meeting $AD$ at $E$. In $\triangle DAB$, $EO \parallel AB \implies \frac{AE}{ED} = \frac{BO}{OD}$. In $\triangle ADC$, $EO \parallel DC \implies \frac{AE}{ED} = \frac{AO}{OC}$. Hence $\frac{AO}{OC} = \frac{BO}{OD} \implies \frac{AO}{BO} = \frac{CO}{DO}$.",
        "1M for construction $EO \parallel AB$; 1M for two BPT equations; 1M for result.", "Basic Proportionality Theorem", "Medium"
    ))
    items.append(subj_q(
        r"The diagonals of a quadrilateral $ABCD$ intersect each other at $O$ such that $\frac{AO}{BO} = \frac{CO}{DO}$. Show that $ABCD$ is a trapezium.",
        "Triangles", r"Proof using converse of BPT.",
        r"Draw $EO \parallel AB$ meeting $AD$ at $E$. By BPT in $\triangle DAB$, $\frac{AE}{ED} = \frac{BO}{OD}$. Given $\frac{AO}{CO} = \frac{BO}{DO}$, so $\frac{AE}{ED} = \frac{AO}{CO}$. By converse of BPT in $\triangle ADC$, $EO \parallel DC$. Since $EO \parallel AB$, $AB \parallel DC$, so $ABCD$ is a trapezium.",
        "1M for construction; 1M for equating ratios; 1M for converse of BPT.", "Basic Proportionality Theorem", "Medium"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $E$ is a point on side $CB$ produced of an isosceles triangle $ABC$ with $AB = AC$. If $AD \perp BC$ and $EF \perp AC$, prove that $\triangle ABD \sim \triangle ECF$.",
        "Triangles", r"Proof by AA similarity.",
        r"Since $AB = AC$, $\angle B = \angle C$ (i.e., $\angle ABD = \angle ECF$). Also $\angle ADB = \angle EFC = 90^\circ$. By AA similarity criterion, $\triangle ABD \sim \triangle ECF$.",
        "1M for $\angle B = \angle C$; 1M for right angles; 1M for AA similarity.", "Criteria for Similarity", "Easy"
    ))
    items.append(subj_q(
        r"Sides $AB$ and $BC$ and median $AD$ of a triangle $ABC$ are respectively proportional to sides $PQ$ and $QR$ and median $PM$ of $\triangle PQR$. Show that $\triangle ABC \sim \triangle PQR$.",
        "Triangles", r"Proof by SSS then SAS similarity.",
        r"Since $AD$ and $PM$ are medians, $BC = 2BD$ and $QR = 2QM$. Given $\frac{AB}{PQ} = \frac{BC}{QR} = \frac{AD}{PM} \implies \frac{AB}{PQ} = \frac{BD}{QM} = \frac{AD}{PM}$. By SSS similarity, $\triangle ABD \sim \triangle PQM$, so $\angle B = \angle Q$. Now in $\triangle ABC$ and $\triangle PQR$, $\frac{AB}{PQ} = \frac{BC}{QR}$ and $\angle B = \angle Q$. By SAS similarity, $\triangle ABC \sim \triangle PQR$.",
        "1M for $\triangle ABD \sim \triangle PQM$; 1M for $\angle B = \angle Q$; 1M for SAS similarity.", "Criteria for Similarity", "Medium"
    ))
    items.append(subj_q(
        r"A girl of height $90\text{ cm}$ is walking away from the base of a lamp-post at a speed of $1.2\text{ m/s}$. If the lamp is $3.6\text{ m}$ above the ground, find the length of her shadow after $4$ seconds.",
        "Triangles", r"$1.6\text{ m}$",
        r"Distance walked in $4\text{ s} = 1.2 \times 4 = 4.8\text{ m}$. Girl's height $= 0.9\text{ m}$. Let shadow $= x\text{ m}$. By AA similarity of triangles, $\frac{3.6}{0.9} = \frac{4.8 + x}{x} \implies 4x = 4.8 + x \implies 3x = 4.8 \implies x = 1.6\text{ m}$.",
        "1M for distance = 4.8 m; 1M for similarity proportion; 1M for $1.6\text{ m}$.", "Similarity of Triangles", "Medium"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $D, E, F$ are the midpoints of sides $BC, CA, AB$ respectively. Prove that $\triangle DEF \sim \triangle ABC$.",
        "Triangles", r"Proof by SSS similarity using Midpoint Theorem.",
        r"By the Midpoint Theorem, $DE = \frac{1}{2}AB$, $EF = \frac{1}{2}BC$, and $FD = \frac{1}{2}CA$. Hence $\frac{DE}{AB} = \frac{EF}{BC} = \frac{FD}{CA} = \frac{1}{2}$. By SSS similarity criterion, $\triangle DEF \sim \triangle ABC$.",
        "1M for Midpoint Theorem; 1M for equal ratios $1/2$; 1M for SSS similarity.", "Criteria for Similarity", "Easy"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $DE \parallel AC$ and $DF \parallel AE$ where $D$ is on $AB$, $F$ is on $BC$, and $E$ is on $BC$ (with $BF, FE, EC$ along $BC$). Prove that $\frac{BF}{FE} = \frac{BE}{EC}$.",
        "Triangles", r"Proof using BPT twice.",
        r"In $\triangle ABC$, $DE \parallel AC \implies \frac{BD}{DA} = \frac{BE}{EC}$. In $\triangle ABE$, $DF \parallel AE \implies \frac{BD}{DA} = \frac{BF}{FE}$. Equating both gives $\frac{BF}{FE} = \frac{BE}{EC}$.",
        "1M for first BPT; 1M for second BPT; 1M for equating.", "Basic Proportionality Theorem", "Medium"
    ))
    items.append(subj_q(
        r"$S$ and $T$ are points on sides $PR$ and $QR$ of $\triangle PQR$ such that $\angle P = \angle RTS$. If $PQ = 10\text{ cm}$, $PR = 8\text{ cm}$, $QR = 12\text{ cm}$, and $ST = 5\text{ cm}$, find $RT$ and $RS$.",
        "Triangles", r"$RT = 4\text{ cm}$, $RS = 6\text{ cm}$",
        r"In $\triangle RPQ$ and $\triangle RTS$, $\angle R$ is common and $\angle P = \angle RTS$, so $\triangle RPQ \sim \triangle RTS$ (AA). Thus $\frac{RP}{RT} = \frac{PQ}{TS} = \frac{RQ}{RS} \implies \frac{8}{RT} = \frac{10}{5} = \frac{12}{RS}$. Hence $RT = 4\text{ cm}$ and $RS = 6\text{ cm}$.",
        "1M for AA similarity; 1M for proportion; 1M for $RT, RS$.", "Criteria for Similarity", "Medium"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $P$ and $Q$ are points on $AB$ and $AC$ respectively such that $AP = 3\text{ cm}$, $PB = 6\text{ cm}$, $AQ = 5\text{ cm}$, and $QC = 10\text{ cm}$. Show that $BC = 3PQ$.",
        "Triangles", r"$BC = 3PQ$ proved.",
        r"$\frac{AP}{PB} = \frac{3}{6} = \frac{1}{2}$ and $\frac{AQ}{QC} = \frac{5}{10} = \frac{1}{2}$. By converse of BPT, $PQ \parallel BC$. Now in $\triangle APQ$ and $\triangle ABC$, $\angle A$ is common and $\angle APQ = \angle ABC$, so $\triangle APQ \sim \triangle ABC$ (AA). Thus $\frac{PQ}{BC} = \frac{AP}{AB} = \frac{3}{9} = \frac{1}{3} \implies BC = 3PQ$.",
        "1M for $PQ \parallel BC$; 1M for $\triangle APQ \sim \triangle ABC$; 1M for $BC = 3PQ$.", "Basic Proportionality Theorem", "Medium"
    ))
    items.append(subj_q(
        r"In the figure, $PA, QB, RC$ are each perpendicular to $AC$ such that $PA = x$, $RC = y$, $QB = z$, $AB = a$, and $BC = b$. Prove that $\frac{1}{x} + \frac{1}{y} = \frac{1}{z}$.",
        "Triangles", r"Proof using AA similarity.",
        r"$\triangle QBC \sim \triangle PAC$ (AA) $\implies \frac{z}{x} = \frac{b}{a + b}$. Also $\triangle QBA \sim \triangle RCA$ (AA) $\implies \frac{z}{y} = \frac{a}{a + b}$. Adding both: $\frac{z}{x} + \frac{z}{y} = \frac{b + a}{a + b} = 1$. Dividing by $z$ gives $\frac{1}{x} + \frac{1}{y} = \frac{1}{z}$.",
        "1M for each similarity pair; 1M for adding and dividing by $z$.", "Criteria for Similarity", "Hard"
    ))
    items.append(subj_q(
        r"Two poles of heights $a$ metres and $b$ metres are $p$ metres apart. Prove that the height of the point of intersection of the lines joining the top of each pole to the foot of the opposite pole is $\frac{ab}{a + b}$ metres.",
        "Triangles", r"Height $= \frac{ab}{a + b}\text{ m}$",
        r"Let $h$ be the height of intersection $P$ above the ground, dividing $p$ into $x$ and $p - x$. By AA similarity, $\frac{h}{a} = \frac{p - x}{p}$ and $\frac{h}{b} = \frac{x}{p}$. Adding gives $\frac{h}{a} + \frac{h}{b} = 1 \implies h\left(\frac{a + b}{ab}\right) = 1 \implies h = \frac{ab}{a + b}$.",
        "1M for two similarity relations; 1M for adding; 1M for $h$.", "Criteria for Similarity", "Hard"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $\angle A = 90^\circ$ and $AD \perp BC$. If $BD = 4\text{ cm}$ and $CD = 9\text{ cm}$, find $AD$ and $AB$.",
        "Triangles", r"$AD = 6\text{ cm}$, $AB = 2\sqrt{13}\text{ cm}$",
        r"$\triangle BDA \sim \triangle ADC$ (AA), so $\frac{BD}{AD} = \frac{AD}{CD} \implies AD^2 = 4 \times 9 = 36 \implies AD = 6\text{ cm}$. Also $AB = \sqrt{BD^2 + AD^2} = \sqrt{16 + 36} = \sqrt{52} = 2\sqrt{13}\text{ cm}$.",
        "1M for $\triangle BDA \sim \triangle ADC$; 1M for $AD = 6\text{ cm}$; 1M for $AB = 2\sqrt{13}\text{ cm}$.", "Criteria for Similarity", "Medium"
    ))
    items.append(subj_q(
        r"Through the midpoint $M$ of side $CD$ of a parallelogram $ABCD$, the line $BM$ is drawn intersecting $AC$ at $L$ and $AD$ produced at $E$. Prove that $EL = 2BL$.",
        "Triangles", r"Proof using $\triangle BMC \cong \triangle EMD$ and $\triangle ALE \sim \triangle CLB$.",
        r"In $\triangle BMC$ and $\triangle EMD$, $MC = MD$, $\angle BMC = \angle EMD$, $\angle BCM = \angle EDM$, so $\triangle BMC \cong \triangle EMD$ (ASA), giving $DE = BC = AD$, hence $AE = 2BC$. Now $\triangle ALE \sim \triangle CLB$ (AA), so $\frac{EL}{BL} = \frac{AE}{BC} = 2 \implies EL = 2BL$.",
        "1M for congruence $DE = BC$; 1M for $AE = 2BC$; 1M for similarity and $EL = 2BL$.", "Criteria for Similarity", "Hard"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $D$ is on $AB$ and $E$ is on $AC$ such that $\angle ADE = \angle B$. If $AD = 3.8\text{ cm}$, $AE = 3.6\text{ cm}$, $BE$... wait: $EC = 2.4\text{ cm}$? Wait: if $AE = 3.6$, $AC = 6$? Let $AD = 3\text{ cm}$, $DB = 5\text{ cm}$, $DE = 6\text{ cm}$, find $BC$ if $\angle ADE = \angle B$.",
        "Triangles", r"$BC = 16\text{ cm}$",
        r"Since $\angle ADE = \angle B$ and $\angle A$ is common, $\triangle ADE \sim \triangle ABC$ (AA). Thus $\frac{AD}{AB} = \frac{DE}{BC} \implies \frac{3}{3 + 5} = \frac{6}{BC} \implies \frac{3}{8} = \frac{6}{BC} \implies BC = 16\text{ cm}$.",
        "1M for AA similarity; 1M for ratio; 1M for $BC = 16\text{ cm}$.", "Criteria for Similarity", "Easy"
    ))
    items.append(subj_q(
        r"In $\triangle ABC$, $AD$ and $CE$ are altitudes intersecting at $P$. Show that (i) $\triangle AEP \sim \triangle CDP$ and (ii) $\triangle ABD \sim \triangle CBE$.",
        "Triangles", r"Proof by AA similarity.",
        r"(i) In $\triangle AEP$ and $\triangle CDP$, $\angle AEP = \angle CDP = 90^\circ$ and $\angle APE = \angle CPD$ (vertically opposite), so $\triangle AEP \sim \triangle CDP$ (AA). (ii) In $\triangle ABD$ and $\triangle CBE$, $\angle ADB = \angle CEB = 90^\circ$ and $\angle B$ is common, so $\triangle ABD \sim \triangle CBE$ (AA).",
        "1.5M for part (i); 1.5M for part (ii).", "Criteria for Similarity", "Easy"
    ))

    # 7. Coordinate Geometry (15 SAs)
    items.append(subj_q(
        r"Find the coordinates of the points of trisection of the line segment joining $A(4, -1)$ and $B(-2, -3)$.",
        "Coordinate Geometry", r"$\left(2, -\frac{5}{3}\right)$ and $\left(0, -\frac{7}{3}\right)$",
        r"Point $P$ divides $AB$ in ratio $1 : 2$: $P = \left(\frac{1(-2) + 2(4)}{3}, \frac{1(-3) + 2(-1)}{3}\right) = \left(2, -\frac{5}{3}\right)$. Point $Q$ divides $AB$ in ratio $2 : 1$: $Q = \left(\frac{2(-2) + 1(4)}{3}, \frac{2(-3) + 1(-1)}{3}\right) = \left(0, -\frac{7}{3}\right)$.",
        "1.5M for each trisection point.", "Section Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find the ratio in which the line segment joining $A(1, -5)$ and $B(-4, 5)$ is divided by the $x$-axis. Also find the coordinates of the point of division.",
        "Coordinate Geometry", r"Ratio $1 : 1$; Point $\left(-\frac{3}{2}, 0\right)$",
        r"On the $x$-axis, $y = 0$. Let ratio be $k : 1$. Then $\frac{5k - 5}{k + 1} = 0 \implies k = 1$, so ratio is $1 : 1$. $x = \frac{1(-4) + 1(1)}{2} = -\frac{3}{2}$. Point is $\left(-\frac{3}{2}, 0\right)$.",
        "1M for $k : 1$ setup; 1M for ratio $1:1$; 1M for point.", "Section Formula", "Easy"
    ))
    items.append(subj_q(
        r"Find the area of a rhombus whose vertices are $(3, 0)$, $(4, 5)$, $(-1, 4)$, and $(-2, -1)$ taken in order.",
        "Coordinate Geometry", r"$24\text{ sq. units}$",
        r"Diagonals: $AC = \sqrt{(-1 - 3)^2 + (4 - 0)^2} = \sqrt{16 + 16} = 4\sqrt{2}$; $BD = \sqrt{(-2 - 4)^2 + (-1 - 5)^2} = \sqrt{36 + 36} = 6\sqrt{2}$. Area $= \frac{1}{2} \times AC \times BD = \frac{1}{2} \times 4\sqrt{2} \times 6\sqrt{2} = 24\text{ sq. units}$.",
        "1M for $AC = 4\sqrt{2}$; 1M for $BD = 6\sqrt{2}$; 1M for area $= 24$.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"If $Q(0, 1)$ is equidistant from $P(5, -3)$ and $R(x, 6)$, find the values of $x$. Also find the distances $QR$ and $PR$.",
        "Coordinate Geometry", r"$x = \pm 4$; $QR = \sqrt{41}$; $PR = \sqrt{82}$ or $9\sqrt{2}$",
        r"$PQ^2 = QR^2 \implies 5^2 + (-4)^2 = x^2 + 5^2 \implies x^2 = 16 \implies x = \pm 4$. $QR = \sqrt{16 + 25} = \sqrt{41}$. For $x = 4$, $PR = \sqrt{1^2 + 9^2} = \sqrt{82}$; for $x = -4$, $PR = \sqrt{(-9)^2 + 9^2} = 9\sqrt{2}$.",
        "1M for $x = \pm 4$; 1M for $QR$; 1M for $PR$.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"Show that the points $(1, 7)$, $(4, 2)$, $(-1, -1)$, and $(-4, 4)$ are the vertices of a square.",
        "Coordinate Geometry", r"All sides $= \sqrt{34}$ and diagonals $= \sqrt{68}$, hence a square.",
        r"Side lengths: $AB = \sqrt{9 + 25} = \sqrt{34}$, $BC = \sqrt{25 + 9} = \sqrt{34}$, $CD = \sqrt{9 + 25} = \sqrt{34}$, $DA = \sqrt{25 + 9} = \sqrt{34}$. Diagonals: $AC = \sqrt{4 + 64} = \sqrt{68}$, $BD = \sqrt{64 + 4} = \sqrt{68}$. Equal sides and equal diagonals prove it is a square.",
        "1.5M for 4 equal sides; 1.5M for 2 equal diagonals.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"If $(1, 2)$, $(4, y)$, $(x, 6)$, and $(3, 5)$ are the vertices of a parallelogram taken in order, find $x$ and $y$.",
        "Coordinate Geometry", r"$x = 6, y = 3$",
        r"Midpoints of diagonals $AC$ and $BD$ coincide: $\left(\frac{1 + x}{2}, \frac{2 + 6}{2}\right) = \left(\frac{4 + 3}{2}, \frac{y + 5}{2}\right)$. Hence $1 + x = 7 \implies x = 6$, and $y + 5 = 8 \implies y = 3$.",
        "1M for midpoint property; 1M for $x = 6$; 1M for $y = 3$.", "Section Formula", "Easy"
    ))
    items.append(subj_q(
        r"Find the coordinates of the points which divide the line segment joining $A(-2, 2)$ and $B(2, 8)$ into four equal parts.",
        "Coordinate Geometry", r"$(-1, 3.5)$, $(0, 5)$, $(1, 6.5)$",
        r"Midpoint $Q$ of $AB = \left(\frac{-2+2}{2}, \frac{2+8}{2}\right) = (0, 5)$. Midpoint $P$ of $AQ = (-1, 3.5)$. Midpoint $R$ of $QB = (1, 6.5)$.",
        "1M for each of the 3 points.", "Section Formula", "Easy"
    ))
    items.append(subj_q(
        r"If $A(-2, -2)$ and $B(2, -4)$ are two points, find the coordinates of $P$ such that $AP = \frac{3}{7}AB$ and $P$ lies on the line segment $AB$.",
        "Coordinate Geometry", r"$\left(-\frac{2}{7}, -\frac{20}{7}\right)$",
        r"$AP = \frac{3}{7}AB \implies PB = \frac{4}{7}AB$, so $AP : PB = 3 : 4$. $P = \left(\frac{3(2) + 4(-2)}{7}, \frac{3(-4) + 4(-2)}{7}\right) = \left(-\frac{2}{7}, -\frac{20}{7}\right)$.",
        "1M for ratio $3:4$; 1M for $x$-coordinate; 1M for $y$-coordinate.", "Section Formula", "Medium"
    ))
    items.append(subj_q(
        r"Find the ratio in which the line $2x + y - 4 = 0$ divides the line segment joining $A(2, -2)$ and $B(3, 7)$.",
        "Coordinate Geometry", r"$2 : 9$",
        r"Let ratio be $k : 1$. Point $P = \left(\frac{3k + 2}{k + 1}, \frac{7k - 2}{k + 1}\right)$ lies on $2x + y - 4 = 0$: $2\left(\frac{3k + 2}{k + 1}\right) + \frac{7k - 2}{k + 1} - 4 = 0 \implies 6k + 4 + 7k - 2 - 4k - 4 = 0 \implies 9k = 2 \implies k = \frac{2}{9}$. Ratio is $2 : 9$.",
        "1M for point $P$ in terms of $k$; 1M for substituting into line; 1M for $2 : 9$.", "Section Formula", "Hard"
    ))
    items.append(subj_q(
        r"Find the centre of a circle passing through the points $(6, -6)$, $(3, -7)$, and $(3, 3)$.",
        "Coordinate Geometry", r"$(3, -2)$",
        r"Let centre be $O(x, y)$. $OB^2 = OC^2 \implies (x - 3)^2 + (y + 7)^2 = (x - 3)^2 + (y - 3)^2 \implies 14y + 49 = -6y + 9 \implies 20y = -40 \implies y = -2$. Also $OA^2 = OC^2 \implies (x - 6)^2 + (-2 + 6)^2 = (x - 3)^2 + (-2 - 3)^2 \implies x^2 - 12x + 52 = x^2 - 6x + 34 \implies 6x = 18 \implies x = 3$. Centre is $(3, -2)$.",
        "1M for $OB^2 = OC^2 \implies y = -2$; 1M for $OA^2 = OC^2$; 1M for $(3, -2)$.", "Distance Formula", "Hard"
    ))
    items.append(subj_q(
        r"The two opposite vertices of a square are $(-1, 2)$ and $(3, 2)$. Find the coordinates of the other two vertices.",
        "Coordinate Geometry", r"$(1, 0)$ and $(1, 4)$",
        r"Let $A(-1, 2)$ and $C(3, 2)$, and let $B(x, y)$. $AB = BC \implies (x + 1)^2 + (y - 2)^2 = (x - 3)^2 + (y - 2)^2 \implies 2x + 1 = -6x + 9 \implies x = 1$. Also $AB^2 + BC^2 = AC^2 \implies 2[(1 + 1)^2 + (y - 2)^2] = 4^2 \implies 4 + (y - 2)^2 = 8 \implies (y - 2)^2 = 4 \implies y = 4$ or $0$. Vertices are $(1, 0)$ and $(1, 4)$.",
        "1M for $x = 1$; 1M for Pythagoras equation; 1M for both vertices.", "Distance Formula", "Hard"
    ))
    items.append(subj_q(
        r"Find a point on the $y$-axis which is equidistant from $A(6, 5)$ and $B(-4, 3)$.",
        "Coordinate Geometry", r"$(0, 9)$",
        r"Let point be $P(0, y)$. $(0 - 6)^2 + (y - 5)^2 = (0 + 4)^2 + (y - 3)^2 \implies 36 + y^2 - 10y + 25 = 16 + y^2 - 6y + 9 \implies 4y = 36 \implies y = 9$. Point is $(0, 9)$.",
        "1M for equating distances; 1M for linear equation; 1M for $(0, 9)$.", "Distance Formula", "Easy"
    ))
    items.append(subj_q(
        r"Show that the points $A(a, a)$, $B(-a, -a)$, and $C(-\sqrt{3}a, \sqrt{3}a)$ form an equilateral triangle ($a \neq 0$).",
        "Coordinate Geometry", r"All three sides equal $2\sqrt{2}|a|$.",
        r"$AB = \sqrt{(-2a)^2 + (-2a)^2} = \sqrt{8a^2} = 2\sqrt{2}|a|$. $BC = \sqrt{(1-\sqrt{3})^2 a^2 + (-1-\sqrt{3})^2 a^2} = \sqrt{(4 - 2\sqrt{3} + 4 + 2\sqrt{3})a^2} = 2\sqrt{2}|a|$. $AC = \sqrt{(1+\sqrt{3})^2 a^2 + (1-\sqrt{3})^2 a^2} = 2\sqrt{2}|a|$. Hence $\triangle ABC$ is equilateral.",
        "1M for each side length.", "Distance Formula", "Medium"
    ))
    items.append(subj_q(
        r"If the midpoint of the line segment joining $A(3, 4)$ and $B(k, 6)$ is $P(x, y)$ and $x + y - 10 = 0$, find the value of $k$.",
        "Coordinate Geometry", r"$k = 7$",
        r"$x = \frac{3 + k}{2}$, $y = \frac{4 + 6}{2} = 5$. Substituting into $x + y - 10 = 0$: $\frac{3 + k}{2} + 5 - 10 = 0 \implies \frac{3 + k}{2} = 5 \implies k = 7$.",
        "1M for midpoint; 1M for substituting into line; 1M for $k = 7$.", "Section Formula", "Easy"
    ))
    items.append(subj_q(
        r"If $P(9a - 2, -b)$ divides the line segment joining $A(3a + 1, -3)$ and $B(8a, 5)$ in the ratio $3 : 1$, find the values of $a$ and $b$.",
        "Coordinate Geometry", r"$a = 1, b = -3$",
        r"$9a - 2 = \frac{3(8a) + 1(3a + 1)}{4} = \frac{27a + 1}{4} \implies 36a - 8 = 27a + 1 \implies 9a = 9 \implies a = 1$. Also $-b = \frac{3(5) + 1(-3)}{4} = \frac{12}{4} = 3 \implies b = -3$.",
        "1M for section formula; 1M for $a = 1$; 1M for $b = -3$.", "Section Formula", "Medium"
    ))

    # 8. Introduction to Trigonometry (15 SAs)
    items.append(subj_q(
        r"Prove that $(\csc\theta - \cot\theta)^2 = \frac{1 - \cos\theta}{1 + \cos\theta}$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \left(\frac{1}{\sin\theta} - \frac{\cos\theta}{\sin\theta}\right)^2 = \frac{(1 - \cos\theta)^2}{\sin^2\theta} = \frac{(1 - \cos\theta)^2}{1 - \cos^2\theta} = \frac{(1 - \cos\theta)^2}{(1 - \cos\theta)(1 + \cos\theta)} = \frac{1 - \cos\theta}{1 + \cos\theta} = \text{RHS}$.",
        "1M for converting to $\sin, \cos$; 1M for $\sin^2\theta = 1-\cos^2\theta$; 1M for cancelling.", "Trigonometric Identities", "Easy"
    ))
    items.append(subj_q(
        r"Prove that $\frac{\cos A}{1 + \sin A} + \frac{1 + \sin A}{\cos A} = 2\sec A$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \frac{\cos^2 A + (1 + \sin A)^2}{\cos A(1 + \sin A)} = \frac{\cos^2 A + 1 + 2\sin A + \sin^2 A}{\cos A(1 + \sin A)} = \frac{2 + 2\sin A}{\cos A(1 + \sin A)} = \frac{2(1 + \sin A)}{\cos A(1 + \sin A)} = \frac{2}{\cos A} = 2\sec A$.",
        "1M for common denominator; 1M for $\sin^2 A + \cos^2 A = 1$; 1M for $2\sec A$.", "Trigonometric Identities", "Easy"
    ))
    items.append(subj_q(
        r"Prove that $(1 + \cot A - \csc A)(1 + \tan A + \sec A) = 2$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \left(1 + \frac{\cos A}{\sin A} - \frac{1}{\sin A}\right)\left(1 + \frac{\sin A}{\cos A} + \frac{1}{\cos A}\right) = \frac{(\sin A + \cos A - 1)(\sin A + \cos A + 1)}{\sin A \cos A} = \frac{(\sin A + \cos A)^2 - 1}{\sin A \cos A} = \frac{2\sin A\cos A}{\sin A\cos A} = 2$.",
        "1M for converting to $\sin, \cos$; 1M for $(x-1)(x+1)$ identity; 1M for 2.", "Trigonometric Identities", "Medium"
    ))
    items.append(subj_q(
        r"Prove that $\frac{\sin\theta - 2\sin^3\theta}{2\cos^3\theta - \cos\theta} = \tan\theta$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \frac{\sin\theta(1 - 2\sin^2\theta)}{\cos\theta(2\cos^2\theta - 1)}$. Since $1 - 2\sin^2\theta = (\sin^2\theta + \cos^2\theta) - 2\sin^2\theta = \cos^2\theta - \sin^2\theta$, and $2\cos^2\theta - 1 = 2\cos^2\theta - (\sin^2\theta + \cos^2\theta) = \cos^2\theta - \sin^2\theta$, the factors cancel leaving $\frac{\sin\theta}{\cos\theta} = \tan\theta$.",
        "1M for factoring $\sin\theta, \cos\theta$; 1M for simplifying both brackets; 1M for $\tan\theta$.", "Trigonometric Identities", "Medium"
    ))
    items.append(subj_q(
        r"Prove that $(\sin A + \csc A)^2 + (\cos A + \sec A)^2 = 7 + \tan^2 A + \cot^2 A$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \sin^2 A + \csc^2 A + 2 + \cos^2 A + \sec^2 A + 2 = (\sin^2 A + \cos^2 A) + 4 + (1 + \cot^2 A) + (1 + \tan^2 A) = 1 + 4 + 2 + \tan^2 A + \cot^2 A = 7 + \tan^2 A + \cot^2 A$.",
        "1M for expanding squares; 1M for identities; 1M for RHS.", "Trigonometric Identities", "Medium"
    ))
    items.append(subj_q(
        r"If $\cos\theta + \sin\theta = \sqrt{2}\cos\theta$, show that $\cos\theta - \sin\theta = \sqrt{2}\sin\theta$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\sin\theta = (\sqrt{2} - 1)\cos\theta$. Multiplying both sides by $(\sqrt{2} + 1)$: $(\sqrt{2} + 1)\sin\theta = (2 - 1)\cos\theta = \cos\theta \implies \sqrt{2}\sin\theta + \sin\theta = \cos\theta \implies \cos\theta - \sin\theta = \sqrt{2}\sin\theta$.",
        "1M for isolating $\sin\theta$; 1M for multiplying by $\sqrt{2}+1$; 1M for result.", "Trigonometric Identities", "Hard"
    ))
    items.append(subj_q(
        r"If $x = a\sec\theta + b\tan\theta$ and $y = a\tan\theta + b\sec\theta$, prove that $x^2 - y^2 = a^2 - b^2$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$x^2 - y^2 = (a\sec\theta + b\tan\theta)^2 - (a\tan\theta + b\sec\theta)^2 = a^2(\sec^2\theta - \tan^2\theta) - b^2(\sec^2\theta - \tan^2\theta) = a^2(1) - b^2(1) = a^2 - b^2$.",
        "1M for expanding squares; 1M for grouping $a^2, b^2$; 1M for $\sec^2\theta - \tan^2\theta = 1$.", "Trigonometric Identities", "Medium"
    ))
    items.append(subj_q(
        r"Prove that $\frac{\tan\theta}{1 - \cot\theta} + \frac{\cot\theta}{1 - \tan\theta} = 1 + \sec\theta\csc\theta$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"Convert to $\sin\theta, \cos\theta$: $\frac{\sin^2\theta}{\cos\theta(\sin\theta - \cos\theta)} - \frac{\cos^2\theta}{\sin\theta(\sin\theta - \cos\theta)} = \frac{\sin^3\theta - \cos^3\theta}{\sin\theta\cos\theta(\sin\theta - \cos\theta)} = \frac{\sin^2\theta + \sin\theta\cos\theta + \cos^2\theta}{\sin\theta\cos\theta} = \frac{1 + \sin\theta\cos\theta}{\sin\theta\cos\theta} = \sec\theta\csc\theta + 1$.",
        "1M for converting to $\sin, \cos$; 1M for $a^3 - b^3$ factorisation; 1M for RHS.", "Trigonometric Identities", "Hard"
    ))
    items.append(subj_q(
        r"If $\tan\theta + \sin\theta = m$ and $\tan\theta - \sin\theta = n$, show that $m^2 - n^2 = 4\sqrt{mn}$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$m^2 - n^2 = (\tan\theta + \sin\theta)^2 - (\tan\theta - \sin\theta)^2 = 4\tan\theta\sin\theta$. Also $mn = \tan^2\theta - \sin^2\theta = \sin^2\theta\left(\frac{1}{\cos^2\theta} - 1\right) = \sin^2\theta\tan^2\theta \implies \sqrt{mn} = \tan\theta\sin\theta$. Hence $m^2 - n^2 = 4\sqrt{mn}$.",
        "1M for $m^2 - n^2$; 1M for $mn = \sin^2\theta\tan^2\theta$; 1M for equating.", "Trigonometric Identities", "Hard"
    ))
    items.append(subj_q(
        r"Evaluate: $\frac{\sin 30^\circ + \tan 45^\circ - \csc 60^\circ}{\sec 30^\circ + \cos 60^\circ + \cot 45^\circ}$.",
        "Introduction to Trigonometry", r"$\frac{43 - 24\sqrt{3}}{11}$",
        r"Numerator $= \frac{1}{2} + 1 - \frac{2}{\sqrt{3}} = \frac{3\sqrt{3} - 4}{2\sqrt{3}}$. Denominator $= \frac{2}{\sqrt{3}} + \frac{1}{2} + 1 = \frac{3\sqrt{3} + 4}{2\sqrt{3}}$. Ratio $= \frac{3\sqrt{3} - 4}{3\sqrt{3} + 4} = \frac{(3\sqrt{3} - 4)^2}{27 - 16} = \frac{43 - 24\sqrt{3}}{11}$.",
        "1M for exact values; 1M for simplifying ratio; 1M for rationalising.", "Trigonometric Ratios of Specific Angles", "Medium"
    ))
    items.append(subj_q(
        r"In $\triangle OPQ$, right-angled at $P$, $OP = 7\text{ cm}$ and $OQ - PQ = 1\text{ cm}$. Determine the values of $\sin Q$ and $\cos Q$.",
        "Introduction to Trigonometry", r"$\sin Q = \frac{7}{25}$, $\cos Q = \frac{24}{25}$",
        r"$OQ^2 = OP^2 + PQ^2 \implies (1 + PQ)^2 = 49 + PQ^2 \implies 1 + 2PQ = 49 \implies PQ = 24\text{ cm}$, and $OQ = 25\text{ cm}$. Thus $\sin Q = \frac{7}{25}$ and $\cos Q = \frac{24}{25}$.",
        "1M for $PQ = 24, OQ = 25$; 1M for $\sin Q$; 1M for $\cos Q$.", "Trigonometric Ratios", "Medium"
    ))
    items.append(subj_q(
        r"If $\sqrt{3}\sin\theta - \cos\theta = 0$ and $0^\circ < \theta < 90^\circ$, find the value of $\theta$ and verify that $\sin^2\theta + \cos^2\theta = 1$.",
        "Introduction to Trigonometry", r"$\theta = 30^\circ$",
        r"$\sqrt{3}\sin\theta = \cos\theta \implies \tan\theta = \frac{1}{\sqrt{3}} \implies \theta = 30^\circ$. Verification: $\sin^2 30^\circ + \cos^2 30^\circ = \left(\frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2 = \frac{1}{4} + \frac{3}{4} = 1$.",
        "1M for $\tan\theta = 1/\sqrt{3}$; 1M for $\theta = 30^\circ$; 1M for verification.", "Trigonometric Ratios of Specific Angles", "Easy"
    ))
    items.append(subj_q(
        r"Prove that $\frac{1 + \sec A}{\sec A} = \frac{\sin^2 A}{1 - \cos A}$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \frac{1 + \frac{1}{\cos A}}{\frac{1}{\cos A}} = \cos A + 1$. $\text{RHS} = \frac{1 - \cos^2 A}{1 - \cos A} = \frac{(1 - \cos A)(1 + \cos A)}{1 - \cos A} = 1 + \cos A = \text{LHS}$.",
        "1M for simplifying LHS; 1M for simplifying RHS; 1M for equating.", "Trigonometric Identities", "Easy"
    ))
    items.append(subj_q(
        r"If $\sin\theta = \frac{12}{13}$ ($0^\circ < \theta < 90^\circ$), find the value of $\frac{\sin^2\theta - \cos^2\theta}{2\sin\theta\cos\theta} \times \frac{1}{\tan^2\theta}$.",
        "Introduction to Trigonometry", r"$\frac{595}{3456}$",
        r"$\cos\theta = \frac{5}{13}$, $\tan\theta = \frac{12}{5}$. Expression $= \frac{\frac{144}{169} - \frac{25}{169}}{2 \cdot \frac{12}{13} \cdot \frac{5}{13}} \times \frac{25}{144} = \frac{119}{120} \times \frac{25}{144} = \frac{119 \times 5}{24 \times 144} = \frac{595}{3456}$.",
        "1M for $\cos\theta, \tan\theta$; 1M for substitution; 1M for $595/3456$.", "Trigonometric Ratios", "Medium"
    ))
    items.append(subj_q(
        r"Prove that $\frac{\cot A - \cos A}{\cot A + \cos A} = \frac{\csc A - 1}{\csc A + 1}$.",
        "Introduction to Trigonometry", r"Identity proved.",
        r"$\text{LHS} = \frac{\frac{\cos A}{\sin A} - \cos A}{\frac{\cos A}{\sin A} + \cos A} = \frac{\cos A\left(\frac{1}{\sin A} - 1\right)}{\cos A\left(\frac{1}{\sin A} + 1\right)} = \frac{\csc A - 1}{\csc A + 1} = \text{RHS}$.",
        "1M for $\cot A = \cos A/\sin A$; 1M for factoring $\cos A$; 1M for RHS.", "Trigonometric Identities", "Easy"
    ))

    # 9. Some Applications of Trigonometry (15 SAs)
    items.append(subj_q(
        r"The angle of elevation of the top of a building from the foot of a tower is $30^\circ$ and the angle of elevation of the top of the tower from the foot of the building is $60^\circ$. If the tower is $50\text{ m}$ high, find the height of the building.",
        "Some Applications of Trigonometry", r"$16\frac{2}{3}\text{ m}$ (or $\frac{50}{3}\text{ m}$)",
        r"Let distance between feet be $d$. $\tan 60^\circ = \frac{50}{d} \implies d = \frac{50}{\sqrt{3}}\text{ m}$. For building of height $h$, $\tan 30^\circ = \frac{h}{d} \implies h = \frac{d}{\sqrt{3}} = \frac{50}{3}\text{ m} = 16\frac{2}{3}\text{ m}$.",
        "1M for $d = 50/\sqrt{3}$; 1M for $h$ equation; 1M for $50/3\text{ m}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"Two poles of equal heights are standing opposite each other on either side of the road, which is $80\text{ m}$ wide. From a point between them on the road, the angles of elevation of the top of the poles are $60^\circ$ and $30^\circ$ respectively. Find the height of the poles and the distances of the point from the poles.",
        "Some Applications of Trigonometry", r"Height $= 20\sqrt{3}\text{ m}$; distances $= 20\text{ m}, 60\text{ m}$",
        r"Let point be at distance $x$ from one pole, so $80 - x$ from the other. $h = x\tan 60^\circ = \sqrt{3}x$ and $h = (80 - x)\tan 30^\circ = \frac{80 - x}{\sqrt{3}}$. Equating gives $3x = 80 - x \implies x = 20\text{ m}$, $80 - x = 60\text{ m}$, and $h = 20\sqrt{3}\text{ m}$.",
        "1M for two equations; 1M for $x = 20, 60$; 1M for $h = 20\sqrt{3}\text{ m}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"A statue, $1.6\text{ m}$ tall, stands on the top of a pedestal. From a point on the ground, the angle of elevation of the top of the statue is $60^\circ$ and from the same point the angle of elevation of the top of the pedestal is $45^\circ$. Find the height of the pedestal.",
        "Some Applications of Trigonometry", r"$0.8(\sqrt{3} + 1)\text{ m}$",
        r"Let pedestal height $= h$ and ground distance $= d$. $\tan 45^\circ = \frac{h}{d} \implies d = h$. $\tan 60^\circ = \frac{h + 1.6}{h} = \sqrt{3} \implies h(\sqrt{3} - 1) = 1.6 \implies h = \frac{1.6}{\sqrt{3} - 1} = 0.8(\sqrt{3} + 1)\text{ m}$.",
        "1M for $d = h$; 1M for $\tan 60^\circ$ equation; 1M for rationalised height.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"From a point $P$ on the ground, the angle of elevation of the top of a $10\text{ m}$ tall building is $30^\circ$. A flag is hoisted at the top of the building and the angle of elevation of the top of the flagstaff from $P$ is $45^\circ$. Find the length of the flagstaff and the distance of the building from $P$. (Take $\sqrt{3} = 1.732$)",
        "Some Applications of Trigonometry", r"Flagstaff $= 7.32\text{ m}$, Distance $= 17.32\text{ m}$",
        r"Distance $d = 10\cot 30^\circ = 10\sqrt{3} = 17.32\text{ m}$. Since $\tan 45^\circ = \frac{10 + f}{d} = 1$, $10 + f = 17.32 \implies f = 7.32\text{ m}$.",
        "1M for $d = 17.32\text{ m}$; 1M for $\tan 45^\circ$ equation; 1M for $f = 7.32\text{ m}$.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"The shadow of a tower standing on a level ground is found to be $40\text{ m}$ longer when the Sun's altitude is $30^\circ$ than when it is $60^\circ$. Find the height of the tower.",
        "Some Applications of Trigonometry", r"$20\sqrt{3}\text{ m}$",
        r"Let height $= h$, shorter shadow $= x$. $x = \frac{h}{\sqrt{3}}$ and $x + 40 = h\sqrt{3}$. Subtracting: $40 = h\left(\sqrt{3} - \frac{1}{\sqrt{3}}\right) = \frac{2h}{\sqrt{3}} \implies h = 20\sqrt{3}\text{ m}$.",
        "1M for two equations; 1M for eliminating $x$; 1M for $20\sqrt{3}\text{ m}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"A $1.2\text{ m}$ tall girl spots a balloon moving with the wind in a horizontal line at a height of $88.2\text{ m}$ from the ground. The angle of elevation of the balloon from her eyes at any instant is $60^\circ$. After some time, the angle of elevation reduces to $30^\circ$. Find the distance travelled by the balloon during the interval.",
        "Some Applications of Trigonometry", r"$58\sqrt{3}\text{ m}$",
        r"Height above eye level $= 88.2 - 1.2 = 87\text{ m}$. Initial horizontal distance $= \frac{87}{\sqrt{3}} = 29\sqrt{3}\text{ m}$. Final horizontal distance $= 87\sqrt{3}\text{ m}$. Distance travelled $= 87\sqrt{3} - 29\sqrt{3} = 58\sqrt{3}\text{ m}$.",
        "1M for height $87\text{ m}$; 1M for both distances; 1M for $58\sqrt{3}\text{ m}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"As observed from the top of a $75\text{ m}$ high lighthouse from the sea-level, the angles of depression of two ships are $30^\circ$ and $45^\circ$. If one ship is exactly behind the other on the same side of the lighthouse, find the distance between the two ships.",
        "Some Applications of Trigonometry", r"$75(\sqrt{3} - 1)\text{ m}$",
        r"Distance of nearer ship $= 75\cot 45^\circ = 75\text{ m}$. Distance of farther ship $= 75\cot 30^\circ = 75\sqrt{3}\text{ m}$. Distance between ships $= 75(\sqrt{3} - 1)\text{ m}$.",
        "1M for $75\text{ m}$; 1M for $75\sqrt{3}\text{ m}$; 1M for difference.", "Heights and Distances", "Easy"
    ))
    items.append(subj_q(
        r"A TV tower stands vertically on a bank of a canal. From a point on the other bank directly opposite the tower, the angle of elevation of the top of the tower is $60^\circ$. From another point $20\text{ m}$ away from this point on the line joining this point to the foot of the tower, the angle of elevation is $30^\circ$. Find the height of the tower and the width of the canal.",
        "Some Applications of Trigonometry", r"Height $= 10\sqrt{3}\text{ m}$, Width $= 10\text{ m}$",
        r"Let width $= x$, height $= h$. $h = x\sqrt{3}$ and $h = \frac{x + 20}{\sqrt{3}}$. Thus $3x = x + 20 \implies x = 10\text{ m}$, and $h = 10\sqrt{3}\text{ m}$.",
        "1M for equations; 1M for $x = 10\text{ m}$; 1M for $h = 10\sqrt{3}\text{ m}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"From the top of a $7\text{ m}$ high building, the angle of elevation of the top of a cable tower is $60^\circ$ and the angle of depression of its foot is $45^\circ$. Determine the height of the tower.",
        "Some Applications of Trigonometry", r"$7(\sqrt{3} + 1)\text{ m}$",
        r"Horizontal distance $d = 7\cot 45^\circ = 7\text{ m}$. Height above building $= 7\tan 60^\circ = 7\sqrt{3}\text{ m}$. Total height of tower $= 7 + 7\sqrt{3} = 7(\sqrt{3} + 1)\text{ m}$.",
        "1M for $d = 7\text{ m}$; 1M for $7\sqrt{3}\text{ m}$; 1M for total height.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"An aeroplane flying horizontally $1\text{ km}$ above the ground is observed at an elevation of $60^\circ$. After $10$ seconds, its elevation is observed to be $30^\circ$. Find the speed of the aeroplane in $\text{km/h}$.",
        "Some Applications of Trigonometry", r"$240\sqrt{3}\text{ km/h}$",
        r"Initial distance $= \frac{1}{\sqrt{3}}\text{ km}$; final distance $= \sqrt{3}\text{ km}$. Distance flown in $10\text{ s} = \sqrt{3} - \frac{1}{\sqrt{3}} = \frac{2}{\sqrt{3}}\text{ km}$. Speed $= \frac{2/\sqrt{3}}{10/3600} = \frac{720}{\sqrt{3}} = 240\sqrt{3}\text{ km/h}$.",
        "1M for both distances; 1M for distance flown; 1M for speed in km/h.", "Heights and Distances", "Hard"
    ))
    items.append(subj_q(
        r"The angles of depression of the top and the bottom of an $8\text{ m}$ tall building from the top of a multi-storeyed building are $30^\circ$ and $45^\circ$ respectively. Find the height of the multi-storeyed building and the distance between the two buildings.",
        "Some Applications of Trigonometry", r"Height $= 4(3 + \sqrt{3})\text{ m}$, Distance $= 4(3 + \sqrt{3})\text{ m}$",
        r"Let height $= H$, distance $= d$. $\tan 45^\circ = \frac{H}{d} \implies d = H$. $\tan 30^\circ = \frac{H - 8}{H} = \frac{1}{\sqrt{3}} \implies H(\sqrt{3} - 1) = 8\sqrt{3} \implies H = \frac{8\sqrt{3}(\sqrt{3} + 1)}{2} = 4(3 + \sqrt{3})\text{ m}$.",
        "1M for $d = H$; 1M for $\tan 30^\circ$ equation; 1M for $4(3+\sqrt{3})\text{ m}$.", "Heights and Distances", "Hard"
    ))
    items.append(subj_q(
        r"A straight highway leads to the foot of a tower. A man standing at the top of the tower observes a car at an angle of depression of $30^\circ$, which is approaching the foot of the tower with a uniform speed. Six seconds later, the angle of depression of the car is found to be $60^\circ$. Find the time taken by the car to reach the foot of the tower from this point.",
        "Some Applications of Trigonometry", r"$3$ seconds",
        r"Let height $= h$, distances at $30^\circ$ and $60^\circ$ be $h\sqrt{3}$ and $\frac{h}{\sqrt{3}}$. Distance covered in $6\text{ s} = h\sqrt{3} - \frac{h}{\sqrt{3}} = \frac{2h}{\sqrt{3}}$. Remaining distance $= \frac{h}{\sqrt{3}}$, which is half of $\frac{2h}{\sqrt{3}}$. At uniform speed, remaining time $= \frac{6}{2} = 3$ seconds.",
        "1M for distances; 1M for distance covered in 6 s; 1M for 3 s.", "Heights and Distances", "Hard"
    ))
    items.append(subj_q(
        r"A man on the deck of a ship, $10\text{ m}$ above water level, observes that the angle of elevation of the top of a cliff is $60^\circ$ and the angle of depression of the base of the cliff is $30^\circ$. Find the distance of the cliff from the ship and the height of the cliff.",
        "Some Applications of Trigonometry", r"Distance $= 10\sqrt{3}\text{ m}$, Height $= 40\text{ m}$",
        r"Distance $d = 10\cot 30^\circ = 10\sqrt{3}\text{ m}$. Height above deck $= d\tan 60^\circ = 10\sqrt{3}(\sqrt{3}) = 30\text{ m}$. Total height of cliff $= 10 + 30 = 40\text{ m}$.",
        "1M for $d = 10\sqrt{3}\text{ m}$; 1M for $30\text{ m}$; 1M for $40\text{ m}$.", "Heights and Distances", "Medium"
    ))
    items.append(subj_q(
        r"The angle of elevation of a cloud from a point $60\text{ m}$ above a lake is $30^\circ$ and the angle of depression of the reflection of the cloud in the lake is $60^\circ$. Find the height of the cloud from the surface of the lake.",
        "Some Applications of Trigonometry", r"$120\text{ m}$",
        r"Let cloud height above lake $= H$, horizontal distance $= d$. $\tan 30^\circ = \frac{H - 60}{d}$ and $\tan 60^\circ = \frac{H + 60}{d}$. Dividing gives $\frac{H + 60}{H - 60} = 3 \implies H + 60 = 3H - 180 \implies 2H = 240 \implies H = 120\text{ m}$.",
        "1M for two equations using reflection; 1M for eliminating $d$; 1M for $120\text{ m}$.", "Heights and Distances", "Hard"
    ))
    items.append(subj_q(
        r"Two men on either side of a $75\text{ m}$ high building and in line with its base observe the angles of elevation of the top of the building as $30^\circ$ and $60^\circ$. Find the distance between the two men.",
        "Some Applications of Trigonometry", r"$100\sqrt{3}\text{ m}$",
        r"Distances from base: $d_1 = 75\cot 30^\circ = 75\sqrt{3}\text{ m}$ and $d_2 = 75\cot 60^\circ = \frac{75}{\sqrt{3}} = 25\sqrt{3}\text{ m}$. Total distance $= 75\sqrt{3} + 25\sqrt{3} = 100\sqrt{3}\text{ m}$.",
        "1M for $d_1$; 1M for $d_2$; 1M for $100\sqrt{3}\text{ m}$.", "Heights and Distances", "Easy"
    ))

    # 10. Circles (15 SAs)
    items.append(subj_q(
        r"Prove that the parallelogram circumscribing a circle is a rhombus.",
        "Circles", r"Proof using $AB + CD = AD + BC$ and opposite sides of parallelogram.",
        r"Let parallelogram $ABCD$ circumscribe a circle. Using equal tangents from vertices, $AB + CD = AD + BC$. Since opposite sides of a parallelogram are equal, $AB = CD$ and $AD = BC$, so $2AB = 2AD \implies AB = AD$. Thus all four sides are equal, making $ABCD$ a rhombus.",
        "1M for $AB+CD = AD+BC$; 1M for opposite sides equal; 1M for rhombus.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"Two tangents $TP$ and $TQ$ are drawn to a circle with centre $O$ from an external point $T$. Prove that $\angle PTQ = 2\angle OPQ$.",
        "Circles", r"Proof using $\triangle TPQ$ isosceles.",
        r"Let $\angle PTQ = \theta$. Since $TP = TQ$, $\triangle TPQ$ is isosceles, so $\angle TPQ = \angle TQP = \frac{180^\circ - \theta}{2} = 90^\circ - \frac{\theta}{2}$. Since $OP \perp TP$, $\angle OPT = 90^\circ$, so $\angle OPQ = 90^\circ - \left(90^\circ - \frac{\theta}{2}\right) = \frac{\theta}{2}$. Thus $\angle PTQ = 2\angle OPQ$.",
        "1M for $\angle TPQ = 90^\circ - \theta/2$; 1M for $\angle OPT = 90^\circ$; 1M for result.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"$PQ$ is a chord of length $8\text{ cm}$ of a circle of radius $5\text{ cm}$. The tangents at $P$ and $Q$ intersect at a point $T$. Find the length $TP$.",
        "Circles", r"$\frac{20}{3}\text{ cm}$",
        r"Let $OT$ intersect $PQ$ at $R$. $OT \perp PQ$ and bisects it, so $PR = 4\text{ cm}$. In right $\triangle ORP$, $OR = \sqrt{5^2 - 4^2} = 3\text{ cm}$. Since $\triangle TRP \sim \triangle PRO$ (AA), $\frac{TP}{PO} = \frac{RP}{RO} \implies \frac{TP}{5} = \frac{4}{3} \implies TP = \frac{20}{3}\text{ cm}$.",
        "1M for $OR = 3\text{ cm}$; 1M for similarity; 1M for $20/3\text{ cm}$.", "Number of Tangents from a Point", "Hard"
    ))
    items.append(subj_q(
        r"In the figure, $XY$ and $X'Y'$ are two parallel tangents to a circle with centre $O$ and another tangent $AB$ with point of contact $C$ intersects $XY$ at $A$ and $X'Y'$ at $B$. Prove that $\angle AOB = 90^\circ$.",
        "Circles", r"Proof using congruence and co-interior angles.",
        r"Join $OC$. $\triangle OAP \cong \triangle OAC$ (SSS) $\implies \angle AOP = \angle AOC$. Similarly, $\triangle OBQ \cong \triangle OBC \implies \angle BOQ = \angle BOC$. Since $PQ$ is a diameter, $\angle AOP + \angle AOC + \angle BOC + \angle BOQ = 180^\circ \implies 2(\angle AOC + \angle BOC) = 180^\circ \implies \angle AOB = 90^\circ$.",
        "1M for congruence of triangles; 1M for angle sum on diameter; 1M for $90^\circ$.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"Prove that opposite sides of a quadrilateral circumscribing a circle subtend supplementary angles at the centre of the circle.",
        "Circles", r"Proof using congruence of 8 triangles around the centre.",
        r"Join $O$ to vertices $A, B, C, D$ and points of contact $P, Q, R, S$. By SSS congruence, the two triangles at each vertex are congruent, giving pairs of equal angles around $O$: $2(\angle 1 + \angle 2 + \angle 5 + \angle 6) = 360^\circ$, where $\angle AOB = \angle 1 + \angle 2$ and $\angle COD = \angle 5 + \angle 6$. Hence $\angle AOB + \angle COD = 180^\circ$.",
        "1M for diagram/congruence; 1M for $360^\circ$ sum; 1M for $180^\circ$ result.", "Number of Tangents from a Point", "Hard"
    ))
    items.append(subj_q(
        r"A circle is inscribed in $\triangle ABC$ having sides $BC = 8\text{ cm}$, $AC = 10\text{ cm}$, and $AB = 12\text{ cm}$, touching them at $D, E, F$ respectively. Find $AD$, $BE$, and $CF$.",
        "Circles", r"$AD = 7\text{ cm}$, $BE = 5\text{ cm}$, $CF = 3\text{ cm}$",
        r"Let $AD = AF = x$, $BD = BE = y$, $CE = CF = z$. Then $x + y = 12$, $y + z = 8$, $z + x = 10$. Adding all three: $2(x + y + z) = 30 \implies x + y + z = 15$. Thus $x = 15 - 8 = 7\text{ cm}$, $y = 15 - 10 = 5\text{ cm}$, $z = 15 - 12 = 3\text{ cm}$.",
        "1M for tangent equations; 1M for $x+y+z=15$; 1M for $7, 5, 3$.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"From an external point $P$, two tangents $PA$ and $PB$ are drawn to a circle with centre $O$. At a point $E$ on the circle, a tangent is drawn intersecting $PA$ and $PB$ at $C$ and $D$ respectively. If $PA = 10\text{ cm}$, find the perimeter of $\triangle PCD$.",
        "Circles", r"$20\text{ cm}$",
        r"$CA = CE$ and $DB = DE$ (tangents from $C$ and $D$). Perimeter of $\triangle PCD = PC + CD + PD = PC + CE + ED + PD = (PC + CA) + (PD + DB) = PA + PB = 10 + 10 = 20\text{ cm}$.",
        "1M for $CA = CE, DB = DE$; 1M for perimeter $= PA + PB$; 1M for $20\text{ cm}$.", "Number of Tangents from a Point", "Easy"
    ))
    items.append(subj_q(
        r"In two concentric circles, a chord of length $24\text{ cm}$ of the larger circle becomes a tangent to the smaller circle whose radius is $5\text{ cm}$. Find the radius of the larger circle.",
        "Circles", r"$13\text{ cm}$",
        r"The radius $5\text{ cm}$ to the point of contact is perpendicular to the chord and bisects it into $12\text{ cm}$ each. By Pythagoras theorem, radius of larger circle $R = \sqrt{5^2 + 12^2} = \sqrt{25 + 144} = 13\text{ cm}$.",
        "1M for perpendicular bisection; 1M for Pythagoras; 1M for $13\text{ cm}$.", "Tangent to a Circle", "Easy"
    ))
    items.append(subj_q(
        r"In a right triangle $ABC$ with $\angle B = 90^\circ$, $AB = 6\text{ cm}$ and $BC = 8\text{ cm}$. Find the radius of the circle inscribed in $\triangle ABC$.",
        "Circles", r"$2\text{ cm}$",
        r"Hypotenuse $AC = \sqrt{6^2 + 8^2} = 10\text{ cm}$. Area of $\triangle ABC = \frac{1}{2} \times 6 \times 8 = 24\text{ cm}^2$. Also Area $= \frac{1}{2}r(AB + BC + CA) = \frac{1}{2}r(6 + 8 + 10) = 12r$. Equating gives $12r = 24 \implies r = 2\text{ cm}$.",
        "1M for $AC = 10\text{ cm}$; 1M for area relation; 1M for $r = 2\text{ cm}$.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"A chord $AB$ of a circle of radius $10\text{ cm}$ subtends a right angle at the centre $O$. Tangents at $A$ and $B$ meet at $P$. Find $PA$ and $OP$.",
        "Circles", r"$PA = 10\text{ cm}$, $OP = 10\sqrt{2}\text{ cm}$",
        r"In quadrilateral $OAPB$, $\angle OAP = \angle OBP = \angle AOB = 90^\circ$, so $OAPB$ is a rectangle with $OA = OB = 10\text{ cm}$, hence a square. Thus $PA = 10\text{ cm}$ and $OP = \sqrt{10^2 + 10^2} = 10\sqrt{2}\text{ cm}$.",
        "1M for showing $OAPB$ is a square; 1M for $PA = 10\text{ cm}$; 1M for $OP = 10\sqrt{2}\text{ cm}$.", "Number of Tangents from a Point", "Easy"
    ))
    items.append(subj_q(
        r"Two circles touch externally at a point $P$. From a point $T$ on the common tangent at $P$, tangents $TQ$ and $TR$ are drawn to the two circles. Prove that $TQ = TR$.",
        "Circles", r"Proof using Theorem 10.2.",
        r"Since $TP$ and $TQ$ are tangents from $T$ to the first circle, $TQ = TP$. Similarly, $TP$ and $TR$ are tangents from $T$ to the second circle, so $TR = TP$. Therefore $TQ = TR$.",
        "1M for $TQ = TP$; 1M for $TR = TP$; 1M for $TQ = TR$.", "Number of Tangents from a Point", "Easy"
    ))
    items.append(subj_q(
        r"In the figure, $AB$ is a diameter of a circle with centre $O$ and $AT$ is a tangent. If $\angle AOQ = 58^\circ$, find $\angle ATQ$ (where $Q$ lies on the circle and $BQ$ produced meets $AT$ at $T$).",
        "Circles", r"$61^\circ$",
        r"Angle subtended by arc $AQ$ at the circumference is $\angle ABQ = \frac{1}{2}\angle AOQ = 29^\circ$. Since $AT$ is tangent at $A$, $\angle BAT = 90^\circ$. In $\triangle ABT$, $\angle ATQ = 180^\circ - 90^\circ - 29^\circ = 61^\circ$.",
        "1M for $\angle ABQ = 29^\circ$; 1M for $\angle BAT = 90^\circ$; 1M for $61^\circ$.", "Tangent to a Circle", "Medium"
    ))
    items.append(subj_q(
        r"If $PA$ and $PB$ are tangents from an external point $P$ to a circle with centre $O$ and radius $r$ such that $OP = 2r$, show that $\triangle PAB$ is an equilateral triangle.",
        "Circles", r"Proof using $\angle APO = 30^\circ$.",
        r"In right $\triangle OAP$, $\sin(\angle APO) = \frac{OA}{OP} = \frac{r}{2r} = \frac{1}{2} \implies \angle APO = 30^\circ$. Similarly $\angle BPO = 30^\circ$, so $\angle APB = 60^\circ$. Since $PA = PB$, $\angle PAB = \angle PBA = \frac{180^\circ - 60^\circ}{2} = 60^\circ$. Thus $\triangle PAB$ is equilateral.",
        "1M for $\angle APO = 30^\circ$; 1M for $\angle APB = 60^\circ$; 1M for equilateral.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"A circle touches the side $BC$ of $\triangle ABC$ at $P$ and touches $AB$ and $AC$ produced at $Q$ and $R$ respectively. Prove that $AQ = \frac{1}{2}(\text{Perimeter of } \triangle ABC)$.",
        "Circles", r"Proof using equal tangents.",
        r"$AQ = AR$, $BQ = BP$, and $CR = CP$. Perimeter of $\triangle ABC = AB + BP + PC + AC = (AB + BQ) + (AC + CR) = AQ + AR = 2AQ$. Hence $AQ = \frac{1}{2}(\text{Perimeter of } \triangle ABC)$.",
        "1M for equal tangents; 1M for perimeter expansion; 1M for result.", "Number of Tangents from a Point", "Medium"
    ))
    items.append(subj_q(
        r"A tangent $PQ$ at a point $P$ of a circle of radius $r$ meets a line through centre $O$ at $Q$. If $OQ = 13\text{ cm}$ and $PQ = 12\text{ cm}$, find the radius $r$ and the area of $\triangle OPQ$.",
        "Circles", r"$r = 5\text{ cm}$, Area $= 30\text{ cm}^2$",
        r"$r = \sqrt{13^2 - 12^2} = 5\text{ cm}$. Since $\angle OPQ = 90^\circ$, Area $= \frac{1}{2} \times 5 \times 12 = 30\text{ cm}^2$.",
        "1M for $r = 5\text{ cm}$; 1M for right angle; 1M for area $= 30\text{ cm}^2$.", "Tangent to a Circle", "Easy"
    ))

    # 11. Areas Related to Circles (15 SAs)
    items.append(subj_q(
        r"In a circle of radius $21\text{ cm}$, an arc subtends an angle of $60^\circ$ at the centre. Find: (i) the length of the arc, (ii) area of the sector formed by the arc, (iii) area of the segment formed by the corresponding chord. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"(i) $22\text{ cm}$, (ii) $231\text{ cm}^2$, (iii) $\left(231 - \frac{441\sqrt{3}}{4}\right)\text{ cm}^2$",
        r"(i) $l = \frac{60}{360} \times 2 \times \frac{22}{7} \times 21 = 22\text{ cm}$. (ii) Area of sector $= \frac{1}{6} \times \frac{22}{7} \times 441 = 231\text{ cm}^2$. (iii) Area of equilateral $\triangle = \frac{\sqrt{3}}{4}(21)^2 = \frac{441\sqrt{3}}{4}\text{ cm}^2$. Segment area $= \left(231 - \frac{441\sqrt{3}}{4}\right)\text{ cm}^2$.",
        "1M for each of the 3 parts.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"A chord of a circle of radius $15\text{ cm}$ subtends an angle of $60^\circ$ at the centre. Find the areas of the corresponding minor and major segments of the circle. (Use $\pi = 3.14$ and $\sqrt{3} = 1.73$)",
        "Areas Related to Circles", r"Minor $= 20.4375\text{ cm}^2$, Major $= 686.0625\text{ cm}^2$",
        r"Sector area $= \frac{60}{360} \times 3.14 \times 225 = 117.75\text{ cm}^2$. Triangle area $= \frac{\sqrt{3}}{4}(225) = \frac{1.73 \times 225}{4} = 97.3125\text{ cm}^2$. Minor segment $= 117.75 - 97.3125 = 20.4375\text{ cm}^2$. Circle area $= 3.14 \times 225 = 706.5\text{ cm}^2$. Major segment $= 706.5 - 20.4375 = 686.0625\text{ cm}^2$.",
        "1M for sector and triangle areas; 1M for minor segment; 1M for major segment.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"A chord of a circle of radius $12\text{ cm}$ subtends an angle of $120^\circ$ at the centre. Find the area of the corresponding segment of the circle. (Use $\pi = 3.14$ and $\sqrt{3} = 1.73$)",
        "Areas Related to Circles", r"$88.44\text{ cm}^2$",
        r"Sector area $= \frac{120}{360} \times 3.14 \times 144 = 150.72\text{ cm}^2$. For $\triangle OAB$ with $OA = OB = 12$ and $\angle AOB = 120^\circ$, drop $OM \perp AB$: $OM = 12\cos 60^\circ = 6\text{ cm}$, $AB = 2(12\sin 60^\circ) = 12\sqrt{3}\text{ cm}$. Triangle area $= \frac{1}{2} \times 12\sqrt{3} \times 6 = 36 \times 1.73 = 62.28\text{ cm}^2$. Segment $= 150.72 - 62.28 = 88.44\text{ cm}^2$.",
        "1M for sector area; 1M for triangle area; 1M for segment area.", "Areas of Sector and Segment", "Hard"
    ))
    items.append(subj_q(
        r"An umbrella has $8$ ribs which are equally spaced. Assuming the umbrella to be a flat circle of radius $45\text{ cm}$, find the area between the two consecutive ribs of the umbrella. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"$\frac{22275}{28}\text{ cm}^2$ (or $795.54\text{ cm}^2$)",
        r"Angle between consecutive ribs $= \frac{360^\circ}{8} = 45^\circ$. Area $= \frac{1}{8} \times \frac{22}{7} \times 45 \times 45 = \frac{11 \times 2025}{28} = \frac{22275}{28}\text{ cm}^2$.",
        "1M for angle $45^\circ$; 1M for formula; 1M for $\frac{22275}{28}\text{ cm}^2$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"A car has two wipers which do not overlap. Each wiper has a blade of length $25\text{ cm}$ sweeping through an angle of $115^\circ$. Find the total area cleaned at each sweep of the blades. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"$\frac{158125}{126}\text{ cm}^2$ (or $1254.96\text{ cm}^2$)",
        r"Total area for $2$ wipers $= 2 \times \frac{115}{360} \times \frac{22}{7} \times 25 \times 25 = 2 \times \frac{23}{72} \times \frac{22}{7} \times 625 = \frac{23 \times 11 \times 625}{18 \times 7} = \frac{158125}{126}\text{ cm}^2$.",
        "1M for 2 sectors setup; 1M for substitution; 1M for simplified fraction.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"To warn ships for underwater rocks, a lighthouse spreads a red coloured light over a sector of angle $80^\circ$ to a distance of $16.5\text{ km}$. Find the area of the sea over which the ships are warned. (Use $\pi = 3.14$)",
        "Areas Related to Circles", r"$189.97\text{ km}^2$",
        r"Area $= \frac{80}{360} \times 3.14 \times 16.5 \times 16.5 = \frac{2}{9} \times 3.14 \times 272.25 = 2 \times 3.14 \times 30.25 = 189.97\text{ km}^2$.",
        "1M for formula; 1M for substitution; 1M for $189.97\text{ km}^2$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"A round table cover has six equal designs around its circular edge. If the radius of the cover is $28\text{ cm}$, find the cost of making the designs at the rate of ₹$0.35\text{ per cm}^2$. (Use $\sqrt{3} = 1.7$, $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"₹$162.68$",
        r"Each design is a segment with $\theta = \frac{360^\circ}{6} = 60^\circ$. Area of $6$ sectors $= \pi r^2 = \frac{22}{7} \times 28 \times 28 = 2464\text{ cm}^2$. Area of $6$ equilateral triangles $= 6 \times \frac{\sqrt{3}}{4} \times 28^2 = 6 \times 1.7 \times 196 = 1999.2\text{ cm}^2$. Design area $= 2464 - 1999.2 = 464.8\text{ cm}^2$. Cost $= 464.8 \times 0.35 = ₹162.68$.",
        "1M for circle area; 1M for hexagon area; 1M for cost ₹162.68.", "Areas of Sector and Segment", "Hard"
    ))
    items.append(subj_q(
        r"The wheels of a car are of diameter $80\text{ cm}$ each. How many complete revolutions does each wheel make in $10$ minutes when the car is travelling at a speed of $66\text{ km/h}$?",
        "Areas Related to Circles", r"$4375$ revolutions",
        r"Radius $r = 40\text{ cm} = 0.4\text{ m}$. Circumference $= 2 \times \frac{22}{7} \times 0.4 = \frac{17.6}{7}\text{ m}$. Distance in $10$ min $= 66000 \times \frac{10}{60} = 11000\text{ m}$. Revolutions $= \frac{11000}{17.6 / 7} = \frac{77000}{17.6} = 4375$.",
        "1M for circumference; 1M for distance in 10 min; 1M for 4375.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"A horse is tied to a peg at one corner of a square-shaped grass field of side $15\text{ m}$ by means of a $5\text{ m}$ long rope. Find (i) the area of that part of the field in which the horse can graze, (ii) the increase in the grazing area if the rope were $10\text{ m}$ long instead of $5\text{ m}$. (Use $\pi = 3.14$)",
        "Areas Related to Circles", r"(i) $19.625\text{ m}^2$, (ii) $58.875\text{ m}^2$",
        r"(i) Area $= \frac{1}{4}(3.14)(5^2) = 19.625\text{ m}^2$. (ii) New area $= \frac{1}{4}(3.14)(10^2) = 78.5\text{ m}^2$. Increase $= 78.5 - 19.625 = 58.875\text{ m}^2$.",
        "1M for part (i); 1M for new area; 1M for increase.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"The length of the minute hand of a clock is $14\text{ cm}$. Find the area swept by the minute hand from $9:00\text{ AM}$ to $9:35\text{ AM}$. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"$359.33\text{ cm}^2$ (or $\frac{1078}{3}\text{ cm}^2$)",
        r"In $35$ minutes, angle $\theta = 35 \times 6^\circ = 210^\circ$. Area $= \frac{210}{360} \times \frac{22}{7} \times 14 \times 14 = \frac{7}{12} \times 616 = \frac{1078}{3}\text{ cm}^2$.",
        "1M for $\theta = 210^\circ$; 1M for formula; 1M for $\frac{1078}{3}\text{ cm}^2$.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"Find the area of the sector of a circle of radius $4\text{ cm}$ and of angle $30^\circ$. Also, find the area of the corresponding major sector. (Use $\pi = 3.14$)",
        "Areas Related to Circles", r"Minor $= 4.19\text{ cm}^2$, Major $= 46.05\text{ cm}^2$",
        r"Minor sector $= \frac{30}{360} \times 3.14 \times 16 = \frac{12.56}{3} \approx 4.19\text{ cm}^2$. Major sector $= \frac{330}{360} \times 3.14 \times 16 = \frac{11}{12} \times 50.24 \approx 46.05\text{ cm}^2$.",
        "1.5M for minor sector; 1.5M for major sector.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"A pendulum swings through an angle of $30^\circ$ and describes an arc $8.8\text{ cm}$ in length. Find the length of the pendulum and the area swept by it in one swing. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"Length $= 16.8\text{ cm}$, Area $= 73.92\text{ cm}^2$",
        r"$\frac{30}{360} \times 2 \times \frac{22}{7} \times r = 8.8 \implies \frac{11}{21}r = 8.8 \implies r = 16.8\text{ cm}$. Area $= \frac{1}{2}lr = \frac{1}{2} \times 8.8 \times 16.8 = 73.92\text{ cm}^2$.",
        "1M for arc equation; 1M for $r = 16.8\text{ cm}$; 1M for area.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"The difference between the circumference and the radius of a circle is $37\text{ cm}$. Using $\pi = \frac{22}{7}$, find the area of a quadrant of this circle.",
        "Areas Related to Circles", r"$38.5\text{ cm}^2$",
        r"$2\pi r - r = 37 \implies r\left(\frac{44}{7} - 1\right) = 37 \implies \frac{37}{7}r = 37 \implies r = 7\text{ cm}$. Quadrant area $= \frac{1}{4} \times \frac{22}{7} \times 7^2 = 38.5\text{ cm}^2$.",
        "1M for $r = 7\text{ cm}$; 1M for quadrant formula; 1M for $38.5\text{ cm}^2$.", "Areas of Sector and Segment", "Medium"
    ))
    items.append(subj_q(
        r"A chord of a circle of radius $14\text{ cm}$ subtends an angle of $90^\circ$ at the centre. Find the area of the minor segment and the major segment. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"Minor $= 56\text{ cm}^2$, Major $= 560\text{ cm}^2$",
        r"Sector $= \frac{1}{4} \times \frac{22}{7} \times 14^2 = 154\text{ cm}^2$. Triangle $= \frac{1}{2} \times 14 \times 14 = 98\text{ cm}^2$. Minor segment $= 154 - 98 = 56\text{ cm}^2$. Circle area $= 616\text{ cm}^2$, so major segment $= 616 - 56 = 560\text{ cm}^2$.",
        "1M for sector & triangle; 1M for minor segment; 1M for major segment.", "Areas of Sector and Segment", "Easy"
    ))
    items.append(subj_q(
        r"In a circle of radius $7\text{ cm}$, a sector has perimeter $25\text{ cm}$. Find the central angle of the sector and its area. (Use $\pi = \frac{22}{7}$)",
        "Areas Related to Circles", r"$\theta = 90^\circ$, Area $= 38.5\text{ cm}^2$",
        r"Perimeter $= 2r + l = 25 \implies 14 + l = 25 \implies l = 11\text{ cm}$. $\frac{\theta}{360} \times 2 \times \frac{22}{7} \times 7 = 11 \implies \theta = 90^\circ$. Area $= \frac{1}{2}lr = \frac{1}{2} \times 11 \times 7 = 38.5\text{ cm}^2$.",
        "1M for $l = 11\text{ cm}$; 1M for $\theta = 90^\circ$; 1M for $38.5\text{ cm}^2$.", "Areas of Sector and Segment", "Medium"
    ))

    # 12. Surface Areas and Volumes (15 SAs)
    items.append(subj_q(
        r"A medicine capsule is in the shape of a cylinder with two hemispheres stuck to each of its ends. The length of the entire capsule is $14\text{ mm}$ and the diameter of the capsule is $5\text{ mm}$. Find its surface area. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"$220\text{ mm}^2$",
        r"Radius $r = 2.5\text{ mm}$. Length of cylindrical part $h = 14 - 2(2.5) = 9\text{ mm}$. Total surface area $= 2\pi r h + 2(2\pi r^2) = 2\pi r(h + 2r) = 2 \times \frac{22}{7} \times 2.5 \times (9 + 5) = 2 \times \frac{22}{7} \times 2.5 \times 14 = 220\text{ mm}^2$.",
        "1M for $r = 2.5, h = 9$; 1M for formula; 1M for $220\text{ mm}^2$.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A tent is in the shape of a cylinder surmounted by a conical top. If the height and diameter of the cylindrical part are $2.1\text{ m}$ and $4\text{ m}$ respectively, and the slant height of the top is $2.8\text{ m}$, find the area of the canvas used for making the tent and the cost of canvas at ₹$500\text{ per m}^2$.",
        "Surface Areas and Volumes", r"Area $= 44\text{ m}^2$, Cost $= ₹22000$",
        r"Radius $r = 2\text{ m}$. Area of canvas $= 2\pi r h + \pi r l = \pi r(2h + l) = \frac{22}{7} \times 2 \times (4.2 + 2.8) = \frac{44}{7} \times 7 = 44\text{ m}^2$. Cost $= 44 \times 500 = ₹22000$.",
        "1M for formula; 1M for $44\text{ m}^2$; 1M for ₹22000.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"From a solid cylinder whose height is $2.4\text{ cm}$ and diameter $1.4\text{ cm}$, a conical cavity of the same height and same diameter is hollowed out. Find the total surface area of the remaining solid to the nearest $\text{cm}^2$.",
        "Surface Areas and Volumes", r"$18\text{ cm}^2$",
        r"$r = 0.7\text{ cm}$, $h = 2.4\text{ cm}$, $l = \sqrt{0.7^2 + 2.4^2} = 2.5\text{ cm}$. TSA $= 2\pi r h + \pi r^2 + \pi r l = \pi r(2h + r + l) = \frac{22}{7} \times 0.7 \times (4.8 + 0.7 + 2.5) = 2.2 \times 8 = 17.6\text{ cm}^2 \approx 18\text{ cm}^2$.",
        "1M for $l = 2.5\text{ cm}$; 1M for TSA formula; 1M for $18\text{ cm}^2$.", "Surface Area of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A hemispherical depression is cut out from one face of a cubical wooden block such that the diameter $l$ of the hemisphere is equal to the edge of the cube. Determine the surface area of the remaining solid.",
        "Surface Areas and Volumes", r"$\frac{l^2}{4}(\pi + 24)$",
        r"Remaining surface area $= 6l^2 - \pi\left(\frac{l}{2}\right)^2 + 2\pi\left(\frac{l}{2}\right)^2 = 6l^2 + \frac{\pi l^2}{4} = \frac{l^2}{4}(\pi + 24)$.",
        "1M for identifying exposed/removed faces; 1M for substitution; 1M for simplified form.", "Surface Area of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A gulab jamun contains sugar syrup up to about $30\%$ of its volume. Find approximately how much syrup would be found in $45$ gulab jamuns, each shaped like a cylinder with two hemispherical ends with length $5\text{ cm}$ and diameter $2.8\text{ cm}$.",
        "Surface Areas and Volumes", r"$338\text{ cm}^3$ (approx.)",
        r"$r = 1.4\text{ cm}$, $h = 5 - 2.8 = 2.2\text{ cm}$. Volume of $1$ gulab jamun $= \pi r^2 h + \frac{4}{3}\pi r^3 = \frac{22}{7}(1.4)^2\left(2.2 + \frac{4}{3}(1.4)\right) = 6.16 \times \frac{12.2}{3} = 25.05\text{ cm}^3$. Volume of $45 = 1127.28\text{ cm}^3$. Syrup $= 30\% \times 1127.28 \approx 338\text{ cm}^3$.",
        "1M for volume of 1 gulab jamun; 1M for 45 gulab jamuns; 1M for 30% syrup.", "Volume of Combination of Solids", "Hard"
    ))
    items.append(subj_q(
        r"A pen stand made of wood is in the shape of a cuboid with four conical depressions to hold pens. The dimensions of the cuboid are $15\text{ cm} \times 10\text{ cm} \times 3.5\text{ cm}$. The radius of each of the depressions is $0.5\text{ cm}$ and the depth is $1.4\text{ cm}$. Find the volume of wood in the entire stand.",
        "Surface Areas and Volumes", r"$523.53\text{ cm}^3$",
        r"Volume of cuboid $= 15 \times 10 \times 3.5 = 525\text{ cm}^3$. Volume of $4$ cones $= 4 \times \frac{1}{3} \times \frac{22}{7} \times (0.5)^2 \times 1.4 = 4 \times \frac{1}{3} \times 1.1 = 1.47\text{ cm}^3$. Wood volume $= 525 - 1.47 = 523.53\text{ cm}^3$.",
        "1M for cuboid volume; 1M for 4 cones volume; 1M for $523.53\text{ cm}^3$.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A solid iron pole consists of a cylinder of height $220\text{ cm}$ and base diameter $24\text{ cm}$, which is surmounted by another cylinder of height $60\text{ cm}$ and radius $8\text{ cm}$. Find the mass of the pole, given that $1\text{ cm}^3$ of iron has approximately $8\text{ g}$ mass. (Use $\pi = 3.14$)",
        "Surface Areas and Volumes", r"$892.26\text{ kg}$",
        r"Volume $= \pi(12^2)(220) + \pi(8^2)(60) = 3.14(31680 + 3840) = 3.14 \times 35520 = 111532.8\text{ cm}^3$. Mass $= 111532.8 \times 8\text{ g} = 892262.4\text{ g} \approx 892.26\text{ kg}$.",
        "1M for sum of volumes; 1M for $111532.8\text{ cm}^3$; 1M for $892.26\text{ kg}$.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A solid consisting of a right circular cone of height $120\text{ cm}$ and radius $60\text{ cm}$ standing on a hemisphere of radius $60\text{ cm}$ is placed upright in a right circular cylinder full of water such that it touches the bottom. Find the volume of water left in the cylinder, if the radius of the cylinder is $60\text{ cm}$ and its height is $180\text{ cm}$.",
        "Surface Areas and Volumes", r"$1.131\text{ m}^3$ (or $1131428.57\text{ cm}^3$)",
        r"Cylinder volume $= \pi(60^2)(180) = 648000\pi\text{ cm}^3$. Solid volume $= \frac{1}{3}\pi(60^2)(120) + \frac{2}{3}\pi(60^3) = 144000\pi + 144000\pi = 288000\pi\text{ cm}^3$. Water left $= 360000\pi = 360000 \times \frac{22}{7} \approx 1131428.57\text{ cm}^3 \approx 1.131\text{ m}^3$.",
        "1M for cylinder volume; 1M for solid volume; 1M for water left.", "Volume of Combination of Solids", "Hard"
    ))
    items.append(subj_q(
        r"A spherical glass vessel has a cylindrical neck $8\text{ cm}$ long, $2\text{ cm}$ in diameter; the diameter of the spherical part is $8.5\text{ cm}$. Find the amount of water it holds. (Use $\pi = 3.14$)",
        "Surface Areas and Volumes", r"$346.51\text{ cm}^3$",
        r"Volume $= \pi(1^2)(8) + \frac{4}{3}\pi(4.25)^3 = 3.14(8 + 102.354) = 3.14 \times 110.354 \approx 346.51\text{ cm}^3$.",
        "1M for cylinder + sphere formula; 1M for substitution; 1M for $346.51\text{ cm}^3$.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A vessel is in the form of an inverted cone. Its height is $8\text{ cm}$ and the radius of its top, which is open, is $5\text{ cm}$. It is filled with water up to the brim. When lead shots, each of which is a sphere of radius $0.5\text{ cm}$, are dropped into the vessel, one-fourth of the water flows out. Find the number of lead shots dropped in the vessel.",
        "Surface Areas and Volumes", r"$100$ lead shots",
        r"Volume of water displaced $= \frac{1}{4} \times \frac{1}{3}\pi(5^2)(8) = \frac{50}{3}\pi\text{ cm}^3$. Volume of $1$ shot $= \frac{4}{3}\pi(0.5)^3 = \frac{\pi}{6}\text{ cm}^3$. Number of shots $= \frac{50\pi/3}{\pi/6} = 100$.",
        "1M for displaced volume; 1M for 1 shot volume; 1M for 100.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A toy is in the form of a cone of radius $3.5\text{ cm}$ mounted on a hemisphere of same radius. The total height of the toy is $15.5\text{ cm}$. Find the total surface area of the toy. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"$214.5\text{ cm}^2$",
        r"Cone height $h = 15.5 - 3.5 = 12\text{ cm}$. Slant height $l = \sqrt{3.5^2 + 12^2} = 12.5\text{ cm}$. TSA $= \pi r l + 2\pi r^2 = \frac{22}{7} \times 3.5 \times (12.5 + 7) = 11 \times 19.5 = 214.5\text{ cm}^2$.",
        "1M for $l = 12.5\text{ cm}$; 1M for TSA formula; 1M for $214.5\text{ cm}^2$.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A juice seller serves his customers using glasses of inner diameter $5\text{ cm}$ and height $10\text{ cm}$, having a hemispherical raised portion at the bottom which reduces the capacity. Find the apparent capacity and actual capacity of the glass. (Use $\pi = 3.14$)",
        "Surface Areas and Volumes", r"Apparent $= 196.25\text{ cm}^3$, Actual $= 163.54\text{ cm}^3$",
        r"$r = 2.5\text{ cm}$. Apparent capacity $= \pi r^2 h = 3.14 \times 6.25 \times 10 = 196.25\text{ cm}^3$. Hemisphere volume $= \frac{2}{3} \times 3.14 \times (2.5)^3 = 32.71\text{ cm}^3$. Actual capacity $= 196.25 - 32.71 = 163.54\text{ cm}^3$.",
        "1M for apparent capacity; 1M for hemisphere volume; 1M for actual capacity.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"The decorative block is made of two solids—a cube of edge $5\text{ cm}$ and a hemisphere fixed on the top with diameter $4.2\text{ cm}$. Find the total surface area of the block. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"$163.86\text{ cm}^2$",
        r"Cube TSA $= 6(5^2) = 150\text{ cm}^2$. Add hemisphere CSA minus circular base: $+\pi r^2 = \frac{22}{7} \times (2.1)^2 = 13.86\text{ cm}^2$. Total surface area $= 150 + 13.86 = 163.86\text{ cm}^2$.",
        "1M for cube TSA; 1M for $+\pi r^2$; 1M for $163.86\text{ cm}^2$.", "Surface Area of Combination of Solids", "Easy"
    ))
    items.append(subj_q(
        r"A rocket is in the form of a right circular cylinder closed at the lower end and surmounted by a cone with the same radius as that of the cylinder. The diameter and height of the cylinder are $6\text{ cm}$ and $12\text{ cm}$, and the slant height of the conical part is $5\text{ cm}$. Find the total surface area and volume of the rocket. (Use $\pi = 3.14$)",
        "Surface Areas and Volumes", r"TSA $= 301.44\text{ cm}^2$, Volume $= 376.8\text{ cm}^3$",
        r"$r = 3\text{ cm}$, cone height $h_c = \sqrt{5^2 - 3^2} = 4\text{ cm}$. TSA $= 2\pi r h + \pi r^2 + \pi r l = 3.14 \times 3 \times (24 + 3 + 5) = 9.42 \times 32 = 301.44\text{ cm}^2$. Volume $= \pi r^2 h + \frac{1}{3}\pi r^2 h_c = 3.14 \times 9 \times \left(12 + \frac{4}{3}\right) = 376.8\text{ cm}^3$.",
        "1M for $h_c = 4\text{ cm}$; 1M for TSA; 1M for Volume.", "Volume of Combination of Solids", "Medium"
    ))
    items.append(subj_q(
        r"A solid wooden toy is in the form of a hemisphere surmounted by a cone of same radius. The radius of hemisphere is $3.5\text{ cm}$ and the total wood used in making the toy is $166\frac{5}{6}\text{ cm}^3$. Find the height of the toy. (Use $\pi = \frac{22}{7}$)",
        "Surface Areas and Volumes", r"$9.5\text{ cm}$",
        r"Volume $= \frac{2}{3}\pi r^3 + \frac{1}{3}\pi r^2 h = \frac{1}{3}\pi r^2(2r + h) = \frac{1001}{6}$. Substituting $r = 3.5 = \frac{7}{2}$: $\frac{1}{3} \times \frac{22}{7} \times \frac{49}{4}(7 + h) = \frac{1001}{6} \implies \frac{77}{6}(7 + h) = \frac{1001}{6} \implies 7 + h = 13 \implies h = 6\text{ cm}$. Total height $= 6 + 3.5 = 9.5\text{ cm}$.",
        "1M for volume equation; 1M for $h = 6\text{ cm}$; 1M for total height $9.5\text{ cm}$.", "Volume of Combination of Solids", "Hard"
    ))

    # 13. Statistics (16 SAs)
    items.append(subj_q(
        r"Find the mean of the following distribution by the assumed mean method: Class $10\text{--}25: 2$, $25\text{--}40: 3$, $40\text{--}55: 7$, $55\text{--}70: 6$, $70\text{--}85: 6$, $85\text{--}100: 6$.",
        "Statistics", r"$62$",
        r"Class marks $x_i$: $17.5, 32.5, 47.5, 62.5, 77.5, 92.5$. Take $a = 47.5$. Deviations $d_i$: $-30, -15, 0, 15, 30, 45$. $\sum f_i d_i = -60 - 45 + 0 + 90 + 180 + 270 = 435$. $\sum f_i = 30$. Mean $= 47.5 + \frac{435}{30} = 47.5 + 14.5 = 62$.",
        "1M for table of $x_i, d_i$; 1M for $\sum f_i d_i = 435$; 1M for Mean = 62.", "Mean of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"The following distribution shows the daily pocket allowance of children of a locality. The mean pocket allowance is ₹$18$. Find the missing frequency $f$: $11\text{--}13: 7$, $13\text{--}15: 6$, $15\text{--}17: 9$, $17\text{--}19: 13$, $19\text{--}21: f$, $21\text{--}23: 5$, $23\text{--}25: 4$.",
        "Statistics", r"$f = 20$",
        r"$x_i$: $12, 14, 16, 18, 20, 22, 24$. Using $a = 18$, $d_i$: $-6, -4, -2, 0, 2, 4, 6$. $\sum f_i d_i = -42 - 24 - 18 + 0 + 2f + 20 + 24 = 2f - 40$. Since Mean $= 18 = a$, $\sum f_i d_i = 0 \implies 2f - 40 = 0 \implies f = 20$.",
        "1M for table; 1M for $\sum f_i d_i = 2f - 40$; 1M for $f = 20$.", "Mean of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"Find the mode of the following frequency distribution: $0\text{--}20: 10$, $20\text{--}40: 35$, $40\text{--}60: 52$, $60\text{--}80: 61$, $80\text{--}100: 38$, $100\text{--}120: 29$.",
        "Statistics", r"$65.625$",
        r"Modal class is $60\text{--}80$ ($l = 60, h = 20, f_1 = 61, f_0 = 52, f_2 = 38$). $\text{Mode} = 60 + \frac{61 - 52}{122 - 52 - 38} \times 20 = 60 + \frac{9}{32} \times 20 = 60 + 5.625 = 65.625$.",
        "1M for modal class; 1M for formula; 1M for $65.625$.", "Mode of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"Find the median of the following data: $65\text{--}85: 4$, $85\text{--}105: 5$, $105\text{--}125: 13$, $125\text{--}145: 20$, $145\text{--}165: 14$, $165\text{--}185: 8$, $185\text{--}205: 4$.",
        "Statistics", r"$137$",
        r"$N = 68 \implies \frac{N}{2} = 34$. Cumulative frequencies: $4, 9, 22, 42, 56, 64, 68$. Median class is $125\text{--}145$ ($l = 125, cf = 22, f = 20, h = 20$). $\text{Median} = 125 + \frac{34 - 22}{20} \times 20 = 125 + 12 = 137$.",
        "1M for cf table & median class; 1M for formula; 1M for $137$.", "Median of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"If the mode of the following distribution is $55$, find the missing frequency $x$: $0\text{--}15: 10$, $15\text{--}30: 7$, $30\text{--}45: x$, $45\text{--}60: 15$, $60\text{--}75: 10$, $75\text{--}90: 12$.",
        "Statistics", r"$x = 5$",
        r"Since Mode $= 55$, modal class is $45\text{--}60$ ($l = 45, f_1 = 15, f_0 = x, f_2 = 10, h = 15$). $55 = 45 + \frac{15 - x}{30 - x - 10} \times 15 \implies 10 = \frac{15(15 - x)}{20 - x} \implies 200 - 10x = 225 - 15x \implies 5x = 25 \implies x = 5$.",
        "1M for modal class; 1M for mode equation; 1M for $x = 5$.", "Mode of Grouped Data", "Hard"
    ))
    items.append(subj_q(
        r"Find the mean of the following distribution: $0\text{--}10: 7$, $10\text{--}20: 10$, $20\text{--}30: 15$, $30\text{--}40: 8$, $40\text{--}50: 10$.",
        "Statistics", r"$25.8$",
        r"Class marks $x_i$: $5, 15, 25, 35, 45$. $\sum f_i x_i = 35 + 150 + 375 + 280 + 450 = 1290$. $\sum f_i = 50$. Mean $= \frac{1290}{50} = 25.8$.",
        "1M for $x_i$ and $f_i x_i$; 1M for sums; 1M for $25.8$.", "Mean of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"Calculate the median for the following inclusive distribution: $118\text{--}126: 3$, $127\text{--}135: 5$, $136\text{--}144: 9$, $145\text{--}153: 12$, $154\text{--}162: 5$, $163\text{--}171: 4$, $172\text{--}180: 2$.",
        "Statistics", r"$146.75$",
        r"Convert to continuous classes: $144.5\text{--}153.5$ has $cf$ jumping from $17$ to $29$. Here $N = 40, N/2 = 20, l = 144.5, cf = 17, f = 12, h = 9$. $\text{Median} = 144.5 + \frac{20 - 17}{12} \times 9 = 144.5 + 2.25 = 146.75$.",
        "1M for continuous boundaries; 1M for cf & median class; 1M for $146.75$.", "Median of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"The mean of the following frequency distribution is $50$, and the sum of all frequencies is $120$. Find the missing frequencies $f_1$ and $f_2$: $0\text{--}20: 17$, $20\text{--}40: f_1$, $40\text{--}60: 32$, $60\text{--}80: f_2$, $80\text{--}100: 19$.",
        "Statistics", r"$f_1 = 28, f_2 = 24$",
        r"$17 + f_1 + 32 + f_2 + 19 = 120 \implies f_1 + f_2 = 52$. Using $a = 50, h = 20$: $\sum f_i u_i = 17(-2) + f_1(-1) + 0 + f_2(1) + 19(2) = 4 - f_1 + f_2$. Since Mean $= 50 = a$, $4 - f_1 + f_2 = 0 \implies f_1 - f_2 = 4$. Solving gives $f_1 = 28, f_2 = 24$.",
        "1M for $f_1 + f_2 = 52$; 1M for $f_1 - f_2 = 4$; 1M for $f_1=28, f_2=24$.", "Mean of Grouped Data", "Hard"
    ))
    items.append(subj_q(
        r"Find the mode and median of the data: $10\text{--}20: 4$, $20\text{--}30: 8$, $30\text{--}40: 10$, $40\text{--}50: 12$, $50\text{--}60: 10$, $60\text{--}70: 4$, $70\text{--}80: 2$.",
        "Statistics", r"Mode $= 45$, Median $= 42.5$",
        r"Modal class $40\text{--}50$: $\text{Mode} = 40 + \frac{12 - 10}{24 - 10 - 10} \times 10 = 45$. $N = 50, N/2 = 25$, cf before $40\text{--}50$ is $22$: $\text{Median} = 40 + \frac{25 - 22}{12} \times 10 = 42.5$.",
        "1.5M for Mode = 45; 1.5M for Median = 42.5.", "Mode and Median of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"Find the mean marks from the following cumulative frequency table: Marks below $10: 5$, below $20: 12$, below $30: 22$, below $40: 35$, below $50: 40$.",
        "Statistics", r"$26.5$",
        r"Class frequencies: $0\text{--}10: 5$, $10\text{--}20: 7$, $20\text{--}30: 10$, $30\text{--}40: 13$, $40\text{--}50: 5$. $\sum f_i x_i = 5(5) + 7(15) + 10(25) + 13(35) + 5(45) = 25 + 105 + 250 + 455 + 225 = 1060$. Mean $= \frac{1060}{40} = 26.5$.",
        "1M for simple frequencies; 1M for $\sum f_i x_i = 1060$; 1M for Mean = 26.5.", "Mean of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"If the median of the distribution given below is $28.5$, find the values of $x$ and $y$ given total frequency $N = 60$: $0\text{--}10: 5$, $10\text{--}20: x$, $20\text{--}30: 20$, $30\text{--}40: 15$, $40\text{--}50: y$, $50\text{--}60: 5$.",
        "Statistics", r"$x = 8, y = 7$",
        r"$45 + x + y = 60 \implies x + y = 15$. Median class is $20\text{--}30$ ($l = 20, cf = 5 + x, f = 20, h = 10$). $28.5 = 20 + \frac{30 - (5 + x)}{20} \times 10 \implies 8.5 = \frac{25 - x}{2} \implies 25 - x = 17 \implies x = 8$, so $y = 7$.",
        "1M for $x + y = 15$; 1M for median equation; 1M for $x=8, y=7$.", "Median of Grouped Data", "Hard"
    ))
    items.append(subj_q(
        r"Find the mean of the following distribution by step-deviation method: $100\text{--}150: 4$, $150\text{--}200: 5$, $200\text{--}250: 12$, $250\text{--}300: 2$, $300\text{--}350: 2$.",
        "Statistics", r"$211$",
        r"$x_i$: $125, 175, 225, 275, 325$. Take $a = 225, h = 50$. $u_i$: $-2, -1, 0, 1, 2$. $\sum f_i u_i = -8 - 5 + 0 + 2 + 4 = -7$. $\sum f_i = 25$. Mean $= 225 + 50\left(\frac{-7}{25}\right) = 225 - 14 = 211$.",
        "1M for $u_i$ table; 1M for $\sum f_i u_i = -7$; 1M for $211$.", "Mean of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"Find the mode of the following data: $1\text{--}3: 7$, $3\text{--}5: 8$, $5\text{--}7: 2$, $7\text{--}9: 2$, $9\text{--}11: 1$.",
        "Statistics", r"$3.286$ (or $\frac{23}{7}$)",
        r"Modal class is $3\text{--}5$ ($l = 3, f_1 = 8, f_0 = 7, f_2 = 2, h = 2$). $\text{Mode} = 3 + \frac{8 - 7}{16 - 7 - 2} \times 2 = 3 + \frac{2}{7} \approx 3.286$.",
        "1M for modal class; 1M for formula; 1M for $3.286$.", "Mode of Grouped Data", "Easy"
    ))
    items.append(subj_q(
        r"Compute the median from the following data: $0\text{--}100: 2$, $100\text{--}200: 5$, $200\text{--}300: 9$, $300\text{--}400: 12$, $400\text{--}500: 17$, $500\text{--}600: 20$, $600\text{--}700: 15$, $700\text{--}800: 9$, $800\text{--}900: 7$, $900\text{--}1000: 4$.",
        "Statistics", r"$525$",
        r"$N = 100 \implies N/2 = 50$. Cumulative frequencies up to $400\text{--}500$: $2+5+9+12+17 = 45$, and up to $500\text{--}600$: $65$. Median class $500\text{--}600$: $\text{Median} = 500 + \frac{50 - 45}{20} \times 100 = 500 + 25 = 525$.",
        "1M for cf = 45; 1M for median class $500\text{--}600$; 1M for $525$.", "Median of Grouped Data", "Medium"
    ))
    items.append(subj_q(
        r"The mean and median of a distribution are $24$ and $26$ respectively. Find the mode using the empirical formula, and if every observation in the data is increased by $5$, state the new mean, median, and mode.",
        "Statistics", r"Mode $= 30$; New Mean $= 29$, Median $= 31$, Mode $= 35$",
        r"$\text{Mode} = 3(26) - 2(24) = 78 - 48 = 30$. Adding $5$ to every observation shifts all three measures of central tendency by $+5$: New Mean $= 29$, New Median $= 31$, New Mode $= 35$.",
        "1.5M for Mode = 30; 1.5M for new values.", "Empirical Relationship", "Medium"
    ))
    items.append(subj_q(
        r"Find the mean of the following frequency distribution: $50\text{--}52: 15$, $53\text{--}55: 110$, $56\text{--}58: 135$, $59\text{--}61: 115$, $62\text{--}64: 25$.",
        "Statistics", r"$57.1875$",
        r"Class marks $x_i$: $51, 54, 57, 60, 63$. Take $a = 57, h = 3$: $u_i = -2, -1, 0, 1, 2$. $\sum f_i u_i = -30 - 110 + 0 + 115 + 50 = 25$. $\sum f_i = 400$. Mean $= 57 + 3\left(\frac{25}{400}\right) = 57 + \frac{3}{16} = 57.1875$.",
        "1M for $x_i, u_i$; 1M for $\sum f_i u_i = 25$; 1M for $57.1875$.", "Mean of Grouped Data", "Medium"
    ))

    # 14. Probability (15 SAs)
    items.append(subj_q(
        r"A piggy bank contains hundred $50\text{ p}$ coins, fifty ₹$1$ coins, twenty ₹$2$ coins, and ten ₹$5$ coins. If it is equally likely that one of the coins will fall out when the bank is turned upside down, what is the probability that the coin (i) will be a $50\text{ p}$ coin, (ii) will not be a ₹$5$ coin, (iii) will be a coin of value at least ₹$2$?",
        "Probability", r"(i) $\frac{5}{9}$, (ii) $\frac{17}{18}$, (iii) $\frac{1}{6}$",
        r"Total coins $= 100 + 50 + 20 + 10 = 180$. (i) $P(50\text{ p}) = \frac{100}{180} = \frac{5}{9}$. (ii) $P(\text{not ₹5}) = \frac{170}{180} = \frac{17}{18}$. (iii) Coins $\ge ₹2$ are $20 + 10 = 30$, so $P = \frac{30}{180} = \frac{1}{6}$.",
        "1M for each part.", "Theoretical Probability", "Easy"
    ))
    items.append(subj_q(
        r"One card is drawn from a well-shuffled deck of $52$ cards. Find the probability of getting (i) a king of black colour, (ii) a red face card, (iii) the queen of diamonds.",
        "Probability", r"(i) $\frac{1}{26}$, (ii) $\frac{3}{26}$, (iii) $\frac{1}{52}$",
        r"(i) $2$ black kings $\implies \frac{2}{52} = \frac{1}{26}$. (ii) $6$ red face cards $\implies \frac{6}{52} = \frac{3}{26}$. (iii) $1$ queen of diamonds $\implies \frac{1}{52}$.",
        "1M for each part.", "Playing Cards", "Easy"
    ))
    items.append(subj_q(
        r"Five cards—the ten, jack, queen, king, and ace of diamonds—are well-shuffled with their face downwards. One card is then picked up at random. (i) What is the probability that the card is the queen? (ii) If the queen is drawn and put aside, what is the probability that the second card picked up is (a) an ace? (b) a queen?",
        "Probability", r"(i) $\frac{1}{5}$, (ii)(a) $\frac{1}{4}$, (ii)(b) $0$",
        r"(i) $1$ queen out of $5$ cards $\implies \frac{1}{5}$. (ii) Now $4$ cards remain without the queen: (a) $P(\text{ace}) = \frac{1}{4}$, (b) $P(\text{queen}) = 0$.",
        "1M for each part.", "Playing Cards", "Easy"
    ))
    items.append(subj_q(
        r"A lot of $20$ bulbs contains $4$ defective ones. One bulb is drawn at random from the lot. (i) What is the probability that this bulb is defective? (ii) Suppose the bulb drawn in (i) is not defective and is not replaced. Now one bulb is drawn at random from the rest. What is the probability that this bulb is not defective?",
        "Probability", r"(i) $\frac{1}{5}$, (ii) $\frac{15}{19}$",
        r"(i) $P(\text{defective}) = \frac{4}{20} = \frac{1}{5}$. (ii) Remaining bulbs $= 19$, of which $16 - 1 = 15$ are not defective, so $P(\text{not defective}) = \frac{15}{19}$.",
        "1.5M for each part.", "Theoretical Probability", "Easy"
    ))
    items.append(subj_q(
        r"Two dice, one blue and one grey, are thrown at the same time. Find the probability that the sum of the two numbers appearing on the top of the dice is (i) $8$, (ii) $13$, (iii) less than or equal to $12$.",
        "Probability", r"(i) $\frac{5}{36}$, (ii) $0$, (iii) $1$",
        r"Total outcomes $= 36$. (i) Sum $8$: $(2,6),(3,5),(4,4),(5,3),(6,2) \implies \frac{5}{36}$. (ii) Max sum is $12$, so sum $13$ is impossible ($0$). (iii) Every sum is $\le 12$, so $P = 1$.",
        "1M for each part.", "Dice Problems", "Easy"
    ))
    items.append(subj_q(
        r"A game consists of tossing a one-rupee coin $3$ times and noting its outcome each time. Hanif wins if all the tosses give the same result (i.e., three heads or three tails), and loses otherwise. Calculate the probability that Hanif will lose the game.",
        "Probability", r"$\frac{3}{4}$",
        r"Sample space has $8$ outcomes: $\{HHH, HHT, HTH, THH, HTT, THT, TTH, TTT\}$. Winning outcomes: $\{HHH, TTT\}$ ($2$). Losing outcomes $= 6$. $P(\text{lose}) = \frac{6}{8} = \frac{3}{4}$.",
        "1M for sample space; 1M for winning/losing outcomes; 1M for $3/4$.", "Coin Problems", "Medium"
    ))
    items.append(subj_q(
        r"Two customers Shyam and Ekta are visiting a particular shop in the same week (Tuesday to Saturday). Each is equally likely to visit the shop on any day as on another day. What is the probability that both will visit the shop on (i) the same day? (ii) consecutive days? (iii) different days?",
        "Probability", r"(i) $\frac{1}{5}$, (ii) $\frac{8}{25}$, (iii) $\frac{4}{5}$",
        r"Total pairs $= 5 \times 5 = 25$. (i) Same day: $5$ pairs $\implies \frac{5}{25} = \frac{1}{5}$. (ii) Consecutive days: $(T,W),(W,T),(W,Th),(Th,W),(Th,F),(F,Th),(F,S),(S,F) = 8$ pairs $\implies \frac{8}{25}$. (iii) Different days: $1 - \frac{1}{5} = \frac{4}{5}$.",
        "1M for each part.", "Theoretical Probability", "Hard"
    ))
    items.append(subj_q(
        r"A bag contains $15$ white and some black balls. If the probability of drawing a black ball from the bag is thrice that of drawing a white ball, find the number of black balls in the bag.",
        "Probability", r"$45$ black balls",
        r"Let black balls $= x$. Total $= 15 + x$. $P(\text{black}) = 3 P(\text{white}) \implies \frac{x}{15 + x} = 3 \cdot \frac{15}{15 + x} \implies x = 45$.",
        "1M for probabilities; 1M for equation; 1M for $45$.", "Theoretical Probability", "Medium"
    ))
    items.append(subj_q(
        r"Cards marked with numbers $3, 4, 5, \dots, 50$ are placed in a box and mixed thoroughly. A card is drawn at random. Find the probability that the selected card bears (i) a perfect square number, (ii) a number divisible by $7$, (iii) a prime number less than $20$.",
        "Probability", r"(i) $\frac{1}{8}$, (ii) $\frac{7}{48}$, (iii) $\frac{7}{48}$",
        r"Total cards $= 50 - 3 + 1 = 48$. (i) Perfect squares: $4, 9, 16, 25, 36, 49$ ($6$) $\implies \frac{6}{48} = \frac{1}{8}$. (ii) Multiples of $7$: $7, 14, 21, 28, 35, 42, 49$ ($7$) $\implies \frac{7}{48}$. (iii) Primes $< 20$ starting from $3$: $3, 5, 7, 11, 13, 17, 19$ ($7$) $\implies \frac{7}{48}$.",
        "1M for each part.", "Theoretical Probability", "Medium"
    ))
    items.append(subj_q(
        r"Two dice are thrown at the same time. Find the probability of getting (i) the same number on both dice, (ii) a product of numbers equal to $12$, (iii) a sum greater than $9$.",
        "Probability", r"(i) $\frac{1}{6}$, (ii) $\frac{1}{9}$, (iii) $\frac{1}{6}$",
        r"(i) Doublets: $6$ outcomes $\implies \frac{6}{36} = \frac{1}{6}$. (ii) Product $12$: $(2,6),(3,4),(4,3),(6,2) \implies \frac{4}{36} = \frac{1}{9}$. (iii) Sum $> 9$ ($10, 11, 12$): $(4,6),(5,5),(6,4),(5,6),(6,5),(6,6) \implies \frac{6}{36} = \frac{1}{6}$.",
        "1M for each part.", "Dice Problems", "Medium"
    ))
    items.append(subj_q(
        r"The king, queen, and jack of clubs are removed from a deck of $52$ playing cards and then well shuffled. Now one card is drawn at random from the remaining cards. Determine the probability that the card is (i) a heart, (ii) a king, (iii) a club.",
        "Probability", r"(i) $\frac{13}{49}$, (ii) $\frac{3}{49}$, (iii) $\frac{10}{49}$",
        r"Remaining cards $= 52 - 3 = 49$. (i) $13$ hearts $\implies \frac{13}{49}$. (ii) $3$ kings $\implies \frac{3}{49}$. (iii) $13 - 3 = 10$ clubs $\implies \frac{10}{49}$.",
        "1M for each part.", "Playing Cards", "Medium"
    ))
    items.append(subj_q(
        r"A jar contains $54$ marbles, each of which is blue, green, or white. The probability of selecting a blue marble at random is $\frac{1}{3}$ and the probability of selecting a green marble is $\frac{4}{9}$. How many white marbles does the jar contain?",
        "Probability", r"$12$ white marbles",
        r"$P(\text{white}) = 1 - \left(\frac{1}{3} + \frac{4}{9}\right) = 1 - \frac{7}{9} = \frac{2}{9}$. Number of white marbles $= \frac{2}{9} \times 54 = 12$.",
        "1M for $P(\text{white}) = 2/9$; 1M for multiplying by 54; 1M for $12$.", "Theoretical Probability", "Easy"
    ))
    items.append(subj_q(
        r"Find the probability that a leap year selected at random will contain (i) $53$ Sundays, (ii) $53$ Sundays and $53$ Mondays.",
        "Probability", r"(i) $\frac{2}{7}$, (ii) $\frac{1}{7}$",
        r"A leap year has $366$ days $= 52$ weeks $+ 2$ extra days. The $7$ possible pairs of extra days are (Sun,Mon), (Mon,Tue), (Tue,Wed), (Wed,Thu), (Thu,Fri), (Fri,Sat), (Sat,Sun). (i) Sunday appears in $2$ pairs $\implies \frac{2}{7}$. (ii) Both Sunday and Monday appear in $1$ pair (Sun,Mon) $\implies \frac{1}{7}$.",
        "1M for 7 pairs; 1M for part (i); 1M for part (ii).", "Calendar Problems", "Medium"
    ))
    items.append(subj_q(
        r"Three unbiased coins are tossed together. Find the probability of getting (i) at least two heads, (ii) at most two tails, (iii) exactly one tail.",
        "Probability", r"(i) $\frac{1}{2}$, (ii) $\frac{7}{8}$, (iii) $\frac{3}{8}$",
        r"Total outcomes $= 8$. (i) At least $2$ heads: $\{HHH, HHT, HTH, THH\} \implies \frac{4}{8} = \frac{1}{2}$. (ii) At most $2$ tails: all except $TTT \implies \frac{7}{8}$. (iii) Exactly $1$ tail: $\{HHT, HTH, THH\} \implies \frac{3}{8}$.",
        "1M for each part.", "Coin Problems", "Easy"
    ))
    items.append(subj_q(
        r"A number $x$ is chosen at random from the numbers $-3, -2, -1, 0, 1, 2, 3$. What is the probability that $|x| < 2$? Also find the probability that $x^2 \le 4$.",
        "Probability", r"$P(|x| < 2) = \frac{3}{7}$, $P(x^2 \le 4) = \frac{5}{7}$",
        r"Total numbers $= 7$. Numbers with $|x| < 2$ are $\{-1, 0, 1\}$ ($3$) $\implies P = \frac{3}{7}$. Numbers with $x^2 \le 4$ are $\{-2, -1, 0, 1, 2\}$ ($5$) $\implies P = \frac{5}{7}$.",
        "1.5M for each part.", "Theoretical Probability", "Medium"
    ))

    return items

if __name__ == "__main__":
    sas = get_sas()
    print(f"SAs count: {len(sas)}")
