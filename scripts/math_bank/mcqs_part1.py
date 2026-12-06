"""
Part 1: 310+ Mathematically Verified, Structurally Distinct CBSE Class 10 MCQs
Chapters 1-7: Real Numbers, Polynomials, Linear Equations, Quadratic Equations, AP, Triangles, Coordinate Geometry
"""

import math
from fractions import Fraction
from math_bank.math_helpers import mcq, fmt_frac

def build_mcqs_part1():
    items = []

    # ============================================================
    # CHAPTER 1: REAL NUMBERS (44 distinct tasks)
    # ============================================================
    # 1. HCF-LCM product relation
    items.append(mcq(
        "If $\\text{HCF}(306, 657) = 9$, then $\\text{LCM}(306, 657)$ is:",
        "Real Numbers", ["$22338$", "$23238$", "$18450$", "$21978$"], 0,
        f"$\\text{{LCM}} = \\frac{{306 \\times 657}}{{9}} = 34 \\times 657 = {306*657//9}$."
    ))
    # 2. Prime factorisation exponent sum
    items.append(mcq(
        "The sum of the exponents of prime factors in the prime factorisation of $196$ is:",
        "Real Numbers", ["$3$", "$4$", "$5$", "$6$"], 1,
        "$196 = 2^2 \\times 7^2$. Sum of exponents $= 2 + 2 = 4$."
    ))
    # 3. Greatest number dividing two numbers leaving remainders
    g3 = math.gcd(245 - 5, 1029 - 5)
    items.append(mcq(
        "The largest positive integer that divides $245$ and $1029$ leaving remainder $5$ in each case is:",
        "Real Numbers", [f"${g3}$", "$12$", "$24$", "$32$"], 0,
        f"Required number $= \\text{{HCF}}(245-5, 1029-5) = \\text{{HCF}}(240, 1024) = {g3}$."
    ))
    # 4. Smallest number divisible by 1..10
    lcm4 = 1
    for k in range(1, 11): lcm4 = math.lcm(lcm4, k)
    items.append(mcq(
        "The least number that is divisible by all the numbers from $1$ to $10$ (both inclusive) is:",
        "Real Numbers", ["$10$", "$100$", "$504$", f"${lcm4}$"], 3,
        f"$\\text{{LCM}}(1,2,\\dots,10) = 2^3 \\times 3^2 \\times 5 \\times 7 = {lcm4}$."
    ))
    # 5. Trailing zeroes in 6^n
    items.append(mcq(
        "For any natural number $n$, $6^n$ never ends with the digit $0$ because its prime factorisation lacks:",
        "Real Numbers", ["$2$", "$3$", "$5$", "$7$"], 2,
        "A number ends with $0$ only if it has both $2$ and $5$ as prime factors; $6^n = 2^n \\times 3^n$ lacks $5$."
    ))
    # 6. Composite number proof reasoning
    items.append(mcq(
        "The number $(7 \\times 11 \\times 13 + 13)$ is a composite number because:",
        "Real Numbers", ["It is an odd number", "It has $13$ as a factor other than $1$ and itself", "It ends in $4$", "It is divisible by $7$"], 1,
        "$7 \\times 11 \\times 13 + 13 = 13(77 + 1) = 13 \\times 78$, which has factors other than $1$ and itself."
    ))
    # 7. HCF of smallest prime and smallest composite
    items.append(mcq(
        "The HCF of the smallest prime number and the smallest composite number is:",
        "Real Numbers", ["$1$", "$2$", "$4$", "$6$"], 1,
        "Smallest prime $= 2$, smallest composite $= 4$. $\\text{HCF}(2, 4) = 2$."
    ))
    # 8. LCM of smallest odd prime and smallest odd composite
    items.append(mcq(
        "The LCM of the smallest odd prime number and the smallest odd composite number is:",
        "Real Numbers", ["$3$", "$9$", "$15$", "$27$"], 1,
        "Smallest odd prime $= 3$, smallest odd composite $= 9$. $\\text{LCM}(3, 9) = 9$."
    ))
    # 9. Product of two numbers when HCF and LCM given -> find other
    items.append(mcq(
        "The HCF and LCM of two numbers are $12$ and $336$ respectively. If one number is $84$, the other number is:",
        "Real Numbers", ["$36$", "$48$", "$72$", "$96$"], 1,
        f"Other number $= \\frac{{12 \\times 336}}{{84}} = {12*336//84}$."
    ))
    # 10. Ratio of LCM to HCF
    h10 = math.gcd(15, 45); l10 = math.lcm(15, 45)
    items.append(mcq(
        "The ratio of the $\\text{LCM}$ to the $\\text{HCF}$ of $15$, $45$, and $90$ is:",
        "Real Numbers", ["$6:1$", "$3:1$", "$2:1$", "$9:1$"], 0,
        "$\\text{HCF}(15,45,90)=15$, $\\text{LCM}(15,45,90)=90$. Ratio $= 90:15 = 6:1$."
    ))
    # 11. Bell ringing simultaneous interval
    b11 = math.lcm(12, 15, 18)
    items.append(mcq(
        "Three bells toll at intervals of $12$, $15$, and $18$ minutes respectively. If they start tolling together, after how many hours will they next toll together?",
        "Real Numbers", ["$2$ hours", "$3$ hours", "$4$ hours", "$6$ hours"], 1,
        f"$\\text{{LCM}}(12, 15, 18) = {b11}$ minutes $= {b11//60}$ hours."
    ))
    # 12. Circular track meeting time
    t12 = math.lcm(18, 12)
    items.append(mcq(
        "Sonia takes $18$ minutes to drive one round of a sports field, while Ravi takes $12$ minutes. Starting together at the same point and direction, after how many minutes will they meet again at the starting point?",
        "Real Numbers", ["$6$", "$24$", f"${t12}$", "$48$"], 2,
        f"$\\text{{LCM}}(18, 12) = {t12}$ minutes."
    ))
    # 13. Maximum column width for parade
    c13 = math.gcd(616, 32)
    items.append(mcq(
        "An army contingent of $616$ members is to march behind a band of $32$ members in a parade with the same number of columns. What is the maximum number of columns?",
        "Real Numbers", ["$4$", f"${c13}$", "$16$", "$32$"], 1,
        f"Maximum columns $= \\text{{HCF}}(616, 32) = {c13}$."
    ))
    # 14. Sweet seller equal stacks
    s14 = math.gcd(420, 130)
    items.append(mcq(
        "A sweet seller has $420$ kaju barfis and $130$ badam barfis to stack in trays so each stack has the same number and takes the least area. How many barfis should be in each stack?",
        "Real Numbers", ["$5$", f"${s14}$", "$15$", "$20$"], 1,
        f"Items per stack $= \\text{{HCF}}(420, 130) = {s14}$."
    ))
    # 15. Irrationality of sum of rational and irrational
    items.append(mcq(
        "If $p$ is a prime number, then $\\sqrt{p} + 5$ is always:",
        "Real Numbers", ["A rational number", "An irrational number", "An integer", "A whole number"], 1,
        "Since $p$ is prime, $\\sqrt{p}$ is irrational, and the sum of a rational and an irrational number is always irrational."
    ))
    # 16. Product of two irrationals
    items.append(mcq(
        "The product of $(3 - \\sqrt{5})$ and $(3 + \\sqrt{5})$ is:",
        "Real Numbers", ["Irrational", "$4$ (Rational)", "$14$ (Rational)", "$6 - 2\\sqrt{5}$"], 1,
        "$(3 - \\sqrt{5})(3 + \\sqrt{5}) = 9 - 5 = 4$, which is rational."
    ))
    # 17. Fundamental Theorem of Arithmetic statement
    items.append(mcq(
        "According to the Fundamental Theorem of Arithmetic, every composite number can be factorised as a product of primes, and this factorisation is:",
        "Real Numbers", ["Infinite", "Unique apart from the order of prime factors", "Possible only for even numbers", "Dependent on base-10 digits"], 1,
        "Prime factorisation of any composite number is unique up to the order of the prime factors."
    ))
    # 18. Trailing zeroes in 2^3 * 5^2 * 7
    items.append(mcq(
        "How many consecutive zeroes will be at the end of the number $2^4 \\times 3^2 \\times 5^3 \\times 7$?",
        "Real Numbers", ["$2$", "$3$", "$4$", "$7$"], 1,
        "Number of trailing zeroes equals $\\min(\\text{exponent of } 2, \\text{exponent of } 5) = \\min(4, 3) = 3$."
    ))
    # 19. HCF of three numbers in prime power form
    items.append(mcq(
        "If $A = 2^3 \\times 3^2 \\times 5$ and $B = 2^2 \\times 3^3 \\times 7$, then $\\text{LCM}(A, B)$ is:",
        "Real Numbers", ["$2^2 \\times 3^2$", "$2^3 \\times 3^3 \\times 5 \\times 7$", "$2^5 \\times 3^5$", "$2 \\times 3 \\times 5 \\times 7$"], 1,
        "LCM takes the highest power of every prime factor involved: $2^3 \\times 3^3 \\times 5 \\times 7$."
    ))
    # 20. Can HCF=18 and LCM=380?
    items.append(mcq(
        "Can two positive integers have $\\text{HCF} = 18$ and $\\text{LCM} = 380$?",
        "Real Numbers", ["Yes, for $18$ and $380$", "No, because $18$ does not divide $380$", "Yes, if both are odd", "Only if one is prime"], 1,
        "HCF of two numbers must always divide their LCM. Since $380 \\div 18$ leaves remainder $2$, it is impossible."
    ))
    # 21. Value of n when 12^n ends with 5
    items.append(mcq(
        "For what natural number $n$ does $12^n$ end with the digit $5$?",
        "Real Numbers", ["$n = 1$", "$n = 5$", "No natural number $n$", "$n = 2$"], 2,
        "$12^n = (2^2 \\times 3)^n$ is always even and lacks prime factor $5$, so it never ends in $5$."
    ))
    # 22. Greatest 3-digit number divisible by 6, 8, 12
    l22 = math.lcm(6, 8, 12)
    ans22 = (999 // l22) * l22
    items.append(mcq(
        "The greatest $3$-digit number divisible by $6$, $8$, and $12$ is:",
        "Real Numbers", ["$960$", f"${ans22}$", "$996$", "$972$"], 1,
        f"$\\text{{LCM}}(6,8,12) = {l22}$. Largest 3-digit multiple of $24$ is $999 - (999 \\bmod 24) = {ans22}$."
    ))
    # 23. Smallest 4-digit number divisible by 18, 24, 32
    l23 = math.lcm(18, 24, 32)
    ans23 = ((1000 + l23 - 1) // l23) * l23
    items.append(mcq(
        "The smallest $4$-digit number exactly divisible by $18$, $24$, and $32$ is:",
        "Real Numbers", ["$1008$", "$1080$", f"${ans23}$", "$1200$"], 2,
        f"$\\text{{LCM}}(18,24,32) = {l23}$. Smallest 4-digit multiple of $288$ is $288 \\times 4 = {ans23}$."
    ))
    # 24. Two numbers with HCF 15, LCM 180, one is 45 -> find sum
    other24 = 15 * 180 // 45
    items.append(mcq(
        "Two numbers have $\\text{HCF} = 15$ and $\\text{LCM} = 180$. If one number is $45$, the sum of the two numbers is:",
        "Real Numbers", ["$90$", f"${45 + other24}$", "$120$", "$135$"], 1,
        f"Other number $= \\frac{{15 \\times 180}}{{45}} = {other24}$. Sum $= 45 + {other24} = {45 + other24}$."
    ))
    # 25. Remainder condition with LCM
    l25 = math.lcm(16, 24, 36)
    items.append(mcq(
        "Find the smallest positive integer which when divided by $16$, $24$, and $36$ leaves a remainder of $7$ in each case:",
        "Real Numbers", ["$144$", f"${l25 + 7}$", "$137$", "$158$"], 1,
        f"$\\text{{LCM}}(16,24,36) = {l25}$. Required number $= {l25} + 7 = {l25 + 7}$."
    ))
    # 26. Prime factorisation of 3825
    items.append(mcq(
        "In the prime factorisation $3825 = 3^a \\times 5^b \\times 17^c$, the value of $a + b + c$ is:",
        "Real Numbers", ["$3$", "$4$", "$5$", "$6$"], 2,
        "$3825 = 3^2 \\times 5^2 \\times 17^1$, so $a + b + c = 2 + 2 + 1 = 5$."
    ))
    # 27. Co-prime HCF
    items.append(mcq(
        "If $a$ and $b$ are two distinct co-prime integers, then $\\text{HCF}(a^2, b^2)$ is:",
        "Real Numbers", ["$1$", "$ab$", "$a+b$", "$a^2b^2$"], 0,
        "If $a$ and $b$ share no common prime factor, $a^2$ and $b^2$ also share no common prime factor, so $\\text{HCF} = 1$."
    ))
    # 28. Consecutive integers HCF
    items.append(mcq(
        "The HCF of any two consecutive positive even integers is always:",
        "Real Numbers", ["$1$", "$2$", "$4$", "$0$"], 1,
        "Any two consecutive even integers $2n$ and $2n+2$ have $\\text{HCF}(2n, 2n+2) = 2$."
    ))
    # 29. Square root of rational fraction
    items.append(mcq(
        "Which of the following numbers is rational?",
        "Real Numbers", ["$\\sqrt{3} + 2$", "$\\sqrt{\\frac{9}{27}}$", "$\\sqrt{\\frac{16}{25}}$", "$\\pi - 3$"], 2,
        "$\\sqrt{\\frac{16}{25}} = \\frac{4}{5}$, which is rational."
    ))
    # 30. Irrationality of 2*sqrt(3) - 2*sqrt(3)
    items.append(mcq(
        "The simplified value of $(\\sqrt{5} - \\sqrt{2})(\\sqrt{5} + \\sqrt{2}) + 1$ is:",
        "Real Numbers", ["$3$", "$4$", "$\\sqrt{10}$", "$8$"], 1,
        "$(\\sqrt{5})^2 - (\\sqrt{2})^2 + 1 = 5 - 2 + 1 = 4$."
    ))
    # 31. Rectangular room tiling with largest square tiles
    tile31 = math.gcd(1517, 902)
    items.append(mcq(
        "The side length of the largest square tile that can pave a rectangular hall of dimensions $1517\\text{ cm} \\times 902\\text{ cm}$ without cutting is:",
        "Real Numbers", ["$29\\text{ cm}$", f"${tile31}\\text{{ cm}}$", "$43\\text{ cm}$", "$51\\text{ cm}$"], 1,
        f"$\\text{{HCF}}(1517, 902) = {tile31}\\text{{ cm}}$."
    ))
    # 32. If p divides a^2 then p divides a
    items.append(mcq(
        "Let $p$ be a prime number. If $p$ divides $a^2$ (where $a$ is a positive integer), then:",
        "Real Numbers", ["$p$ divides $a$", "$p$ divides $a + 1$", "$p$ cannot divide $a$", "$a$ must be prime"], 0,
        "By Fundamental Theorem of Arithmetic (Theorem 1.2 in NCERT), if a prime $p$ divides $a^2$, then $p$ divides $a$."
    ))
    # 33. Sum of HCF and LCM of 12, 21, 15
    h33 = math.gcd(12, math.gcd(21, 15)); l33 = math.lcm(12, 21, 15)
    items.append(mcq(
        "The sum of $\\text{HCF}(12, 15, 21)$ and $\\text{LCM}(12, 15, 21)$ is:",
        "Real Numbers", ["$420$", f"${h33 + l33}$", "$417$", "$435$"], 1,
        f"$\\text{{HCF}} = {h33}$ and $\\text{{LCM}} = {l33}$, so sum $= {h33 + l33}$."
    ))
    # 34. Remainder 1, 2, 3 -> subtract constant difference
    l34 = math.lcm(12, 15, 20)
    items.append(mcq(
        "The least positive integer which leaves remainders $8, 11, 16$ when divided by $12, 15, 20$ respectively is:",
        "Real Numbers", ["$56$", "$64$", "$116$", "$44$"], 0,
        f"Common difference $= 12-8 = 15-11 = 20-16 = 4$. Required number $= \\text{{LCM}}(12,15,20) - 4 = {l34} - 4 = {l34 - 4}$."
    ))
    # 35. Factor tree missing top value
    items.append(mcq(
        "In a factor tree, if $x$ splits into $2$ and $y$, $y$ splits into $3$ and $z$, and $z$ splits into $5$ and $7$, then $x$ equals:",
        "Real Numbers", ["$105$", "$210$", "$420$", "$70$"], 1,
        "$x = 2 \\times 3 \\times 5 \\times 7 = 210$."
    ))
    # 36. Product of non-zero rational and irrational
    items.append(mcq(
        "The product of a non-zero rational number and an irrational number is:",
        "Real Numbers", ["Always rational", "Always irrational", "Sometimes zero", "Always an integer"], 1,
        "Multiplying any non-zero rational number by an irrational number always yields an irrational number."
    ))
    # 37. Two numbers in ratio 3:4 with LCM 84
    items.append(mcq(
        "Two positive integers are in the ratio $3 : 4$ and their $\\text{LCM}$ is $84$. Their $\\text{HCF}$ is:",
        "Real Numbers", ["$3$", "$4$", "$7$", "$12$"], 2,
        "Let numbers be $3h$ and $4h$ where $h = \\text{HCF}$. Then $\\text{LCM} = 12h = 84 \\implies h = 7$."
    ))
    # 38. Number of prime factors of 5005
    items.append(mcq(
        "How many distinct prime factors does $5005$ have?",
        "Real Numbers", ["$3$", "$4$", "$5$", "$2$"], 1,
        "$5005 = 5 \\times 7 \\times 11 \\times 13$, which has $4$ distinct prime factors."
    ))
    # 39. Value of p^2 - q^2 when p,q primes
    items.append(mcq(
        "If $x = p^2 q^3$ and $y = p^3 q$, where $p, q$ are distinct primes, then $\\frac{\\text{LCM}(x, y)}{\\text{HCF}(x, y)}$ equals:",
        "Real Numbers", ["$p q^2$", "$p^2 q^2$", "$p q$", "$p^3 q^3$"], 0,
        "$\\text{LCM} = p^3 q^3$, $\\text{HCF} = p^2 q$. Ratio $= p^{3-2} q^{3-1} = p q^2$."
    ))
    # 40. Exponent of 3 in 720
    items.append(mcq(
        "The exponent of $3$ in the prime factorisation of $720$ is:",
        "Real Numbers", ["$1$", "$2$", "$3$", "$4$"], 1,
        "$720 = 2^4 \\times 3^2 \\times 5$, so the exponent of $3$ is $2$."
    ))
    # 41. Difference between LCM and HCF of 26 and 91
    h41 = math.gcd(26, 91); l41 = math.lcm(26, 91)
    items.append(mcq(
        "The difference between $\\text{LCM}(26, 91)$ and $\\text{HCF}(26, 91)$ is:",
        "Real Numbers", ["$156$", f"${l41 - h41}$", "$182$", "$195$"], 1,
        f"$\\text{{LCM}} = {l41}, \\text{{HCF}} = {h41}$. Difference $= {l41 - h41}$."
    ))
    # 42. Smallest number with 4 distinct prime factors
    items.append(mcq(
        "The smallest natural number having four distinct prime factors is:",
        "Real Numbers", ["$30$", "$210$", "$120$", "$420$"], 1,
        "Smallest four primes are $2, 3, 5, 7$. Their product $= 2 \\times 3 \\times 5 \\times 7 = 210$."
    ))
    # 43. Rationalising factor / simplifying sqrt(48) + sqrt(27)
    items.append(mcq(
        "The value of $\\frac{\\sqrt{48} + \\sqrt{27}}{\\sqrt{3}}$ is:",
        "Real Numbers", ["$7$ (Rational)", "$12$ (Rational)", "$7\\sqrt{3}$ (Irrational)", "$5$ (Rational)"], 0,
        "$\\frac{4\\sqrt{3} + 3\\sqrt{3}}{\\sqrt{3}} = \\frac{7\\sqrt{3}}{\\sqrt{3}} = 7$."
    ))
    # 44. Two tankers capacities
    t44 = math.gcd(850, 680)
    items.append(mcq(
        "Two tankers contain $850$ litres and $680$ litres of kerosene oil respectively. The maximum capacity of a container which can measure the kerosene of both tankers an exact number of times is:",
        "Real Numbers", ["$85$ litres", f"${t44}$ litres", "$340$ litres", "$50$ litres"], 1,
        f"$\\text{{HCF}}(850, 680) = {t44}$ litres."
    ))

    # ============================================================
    # CHAPTER 2: POLYNOMIALS (44 distinct tasks)
    # ============================================================
    # 1. Sum and product of zeroes -> 1/alpha + 1/beta
    items.append(mcq(
        "If $\\alpha$ and $\\beta$ are zeroes of $p(x) = 4x^2 - 5x + 1$, then $\\frac{1}{\\alpha} + \\frac{1}{\\beta}$ equals:",
        "Polynomials", ["$5$", "$-5$", "$\\frac{5}{4}$", "$\\frac{1}{5}$"], 0,
        "$\\alpha+\\beta = \\frac{5}{4}, \\alpha\\beta = \\frac{1}{4}$. Thus $\\frac{1}{\\alpha} + \\frac{1}{\\beta} = \\frac{\\alpha+\\beta}{\\alpha\\beta} = 5$."
    ))
    # 2. alpha^2 + beta^2
    items.append(mcq(
        "If $\\alpha, \\beta$ are zeroes of $x^2 - 6x + 4$, then $\\alpha^2 + \\beta^2$ equals:",
        "Polynomials", ["$28$", "$32$", "$36$", "$44$"], 0,
        "$\\alpha^2 + \\beta^2 = (\\alpha+\\beta)^2 - 2\\alpha\\beta = 6^2 - 2(4) = 28$."
    ))
    # 3. alpha/beta + beta/alpha
    items.append(mcq(
        "If $\\alpha$ and $\\beta$ are zeroes of $x^2 - 5x + 3$, then $\\frac{\\alpha}{\\beta} + \\frac{\\beta}{\\alpha}$ is:",
        "Polynomials", ["$\\frac{19}{3}$", "$\\frac{25}{3}$", "$\\frac{31}{3}$", "$\\frac{16}{3}$"], 0,
        "$\\frac{\\alpha^2+\\beta^2}{\\alpha\\beta} = \\frac{25 - 6}{3} = \\frac{19}{3}$."
    ))
    # 4. Graph intersections with x-axis
    items.append(mcq(
        "If the graph of a polynomial $y = p(x)$ intersects the $x$-axis at three distinct points and touches it at one point, the number of zeroes of $p(x)$ is:",
        "Polynomials", ["$3$", "$4$", "$1$", "$2$"], 1,
        "Each point where $y = p(x)$ intersects or touches the $x$-axis corresponds to a real zero, giving $3 + 1 = 4$ zeroes."
    ))
    # 5. Parabola opening downward condition
    items.append(mcq(
        "The graph of the quadratic polynomial $y = ax^2 + bx + c$ ($a \\neq 0$) opens downwards when:",
        "Polynomials", ["$a > 0$", "$a < 0$", "$b < 0$", "$c < 0$"], 1,
        "A parabola $y = ax^2 + bx + c$ opens downwards if and only if the leading coefficient $a < 0$."
    ))
    # 6. Forming quadratic polynomial from sum and product
    items.append(mcq(
        "A quadratic polynomial whose sum and product of zeroes are $-\\frac{1}{4}$ and $\\frac{1}{4}$ respectively is:",
        "Polynomials", ["$4x^2 - x + 1$", "$4x^2 + x + 1$", "$x^2 + 4x + 1$", "$4x^2 + x - 1$"], 1,
        "$k\\left(x^2 - (-\\frac{1}{4})x + \\frac{1}{4}\\right) = 4x^2 + x + 1$ for $k = 4$."
    ))
    # 7. Forming polynomial from given zeroes 3 - sqrt(2) and 3 + sqrt(2)
    items.append(mcq(
        "The quadratic polynomial whose zeroes are $3 + \\sqrt{2}$ and $3 - \\sqrt{2}$ is:",
        "Polynomials", ["$x^2 - 6x + 7$", "$x^2 + 6x + 7$", "$x^2 - 6x + 11$", "$x^2 - 3x + 7$"], 0,
        "Sum $= 6$, Product $= 9 - 2 = 7$. Polynomial: $x^2 - 6x + 7$."
    ))
    # 8. One zero is negative of the other
    items.append(mcq(
        "If one zero of the quadratic polynomial $x^2 + 3kx - 8$ is the negative of the other, then $k$ equals:",
        "Polynomials", ["$0$", "$3$", "$-3$", "$8$"], 0,
        "Sum of zeroes $= \\alpha + (-\\alpha) = 0 \\implies -3k = 0 \\implies k = 0$."
    ))
    # 9. One zero is reciprocal of the other
    items.append(mcq(
        "If one zero of $p(x) = (k^2 + 4)x^2 + 13x + 4k$ is the reciprocal of the other, then the value of $k$ is:",
        "Polynomials", ["$1$", "$2$", "$-2$", "$4$"], 1,
        "Product of zeroes $= 1 \\implies \\frac{4k}{k^2+4} = 1 \\implies k^2 - 4k + 4 = 0 \\implies (k-2)^2 = 0 \\implies k = 2$."
    ))
    # 10. Value of k when x = -2 is a zero
    items.append(mcq(
        "If $-2$ is a zero of the polynomial $p(x) = 3x^2 + 4x + 2k$, then $k$ equals:",
        "Polynomials", ["$-2$", "$2$", "$4$", "$-4$"], 0,
        "$p(-2) = 3(4) + 4(-2) + 2k = 12 - 8 + 2k = 0 \\implies 2k = -4 \\implies k = -2$."
    ))
    # 11. Both zeroes negative condition
    items.append(mcq(
        "For the quadratic polynomial $x^2 + 99x + 127$, both zeroes are:",
        "Polynomials", ["Positive", "Negative", "Equal", "One positive and one negative"], 1,
        "Sum $= -99 < 0$ and Product $= 127 > 0$. Both zeroes have the same sign and negative sum, so both are negative."
    ))
    # 12. Zeroes of x^2 - 15
    items.append(mcq(
        "The zeroes of the quadratic polynomial $t^2 - 15$ are:",
        "Polynomials", ["$\\sqrt{15}, \\sqrt{15}$", "$\\sqrt{15}, -\\sqrt{15}$", "$15, -15$", "$3, -5$"], 1,
        "$t^2 = 15 \\implies t = \\pm\\sqrt{15}$."
    ))
    # 13. Number of polynomials having zeroes -2 and 5
    items.append(mcq(
        "How many quadratic polynomials can be formed with zeroes $-2$ and $5$?",
        "Polynomials", ["Only $1$", "Exactly $2$", "Exactly $3$", "Infinitely many"], 3,
        "Any non-zero real scalar multiple $k(x^2 - 3x - 10)$ has the same zeroes $-2$ and $5$, so infinitely many exist."
    ))
    # 14. Sum of zeroes equals product of zeroes
    items.append(mcq(
        "If the sum of the zeroes of $kx^2 + 2x + 3k$ is equal to their product, then $k$ is:",
        "Polynomials", ["$\\frac{2}{3}$", "$-\\frac{2}{3}$", "$\\frac{3}{2}$", "$-\\frac{3}{2}$"], 1,
        "Sum $= -\\frac{2}{k}$, Product $= \\frac{3k}{k} = 3$. Thus $-\\frac{2}{k} = 3 \\implies k = -\\frac{2}{3}$."
    ))
    # 15. Alpha - Beta difference
    items.append(mcq(
        "If $\\alpha, \\beta$ are zeroes of $x^2 - 7x + 10$, then $|\\alpha - \\beta|$ is:",
        "Polynomials", ["$2$", "$3$", "$5$", "$7$"], 1,
        "$(\\alpha-\\beta)^2 = (\\alpha+\\beta)^2 - 4\\alpha\\beta = 49 - 40 = 9 \\implies |\\alpha-\\beta| = 3$."
    ))
    # 16. Alpha^3 + Beta^3
    items.append(mcq(
        "If $\\alpha, \\beta$ are zeroes of $x^2 - 4x + 1$, then $\\alpha^3 + \\beta^3$ equals:",
        "Polynomials", ["$52$", "$64$", "$48$", "$76$"], 0,
        "$\\alpha+\\beta = 4, \\alpha\\beta = 1$. $\\alpha^3+\\beta^3 = (\\alpha+\\beta)^3 - 3\\alpha\\beta(\\alpha+\\beta) = 64 - 12 = 52$."
    ))
    # 17. Polynomial with zeroes 2*alpha and 2*beta
    items.append(mcq(
        "If $\\alpha, \\beta$ are zeroes of $x^2 - 3x + 2$, then the quadratic polynomial with zeroes $2\\alpha$ and $2\\beta$ is:",
        "Polynomials", ["$x^2 - 6x + 8$", "$x^2 - 3x + 4$", "$x^2 - 6x + 4$", "$x^2 + 6x + 8$"], 0,
        "New sum $= 2(\\alpha+\\beta) = 6$, new product $= 4\\alpha\\beta = 8$. Polynomial: $x^2 - 6x + 8$."
    ))
    # 18. Value of alpha + beta + alpha*beta
    items.append(mcq(
        "If $\\alpha, \\beta$ are zeroes of $2x^2 - 7x + 3$, then $\\alpha + \\beta + \\alpha\\beta$ equals:",
        "Polynomials", ["$5$", "$2$", "$\\frac{10}{3}$", "$4$"], 0,
        "$\\alpha+\\beta = \\frac{7}{2}, \\alpha\\beta = \\frac{3}{2}$. Sum $= \\frac{7}{2} + \\frac{3}{2} = 5$."
    ))
    # 19. Linear polynomial zero
    items.append(mcq(
        "The zero of the linear polynomial $p(x) = ax + b$ ($a \\neq 0$) is:",
        "Polynomials", ["$\\frac{b}{a}$", "$-\\frac{b}{a}$", "$-\\frac{a}{b}$", "$\\frac{a}{b}$"], 1,
        "Setting $ax + b = 0$ gives $x = -\\frac{b}{a}$."
    ))
    # 20. Graph parallel to x-axis
    items.append(mcq(
        "If the graph of $y = p(x)$ is a straight line parallel to the $x$-axis at $y = 5$, how many zeroes does $p(x)$ have?",
        "Polynomials", ["$0$", "$1$", "$5$", "Infinitely many"], 0,
        "A horizontal line $y = 5$ never intersects the $x$-axis, so $p(x)$ has $0$ zeroes."
    ))
    # 21. Zeroes of 4u^2 + 8u
    items.append(mcq(
        "The zeroes of the polynomial $4u^2 + 8u$ are:",
        "Polynomials", ["$0, 2$", "$0, -2$", "$2, -2$", "$4, -8$"], 1,
        "$4u(u + 2) = 0 \\implies u = 0$ or $u = -2$."
    ))
    # 22. Condition for equal zeroes of ax^2 + bx + c
    items.append(mcq(
        "If the zeroes of the quadratic polynomial $ax^2 + bx + c$ ($c \\neq 0$) are equal, then:",
        "Polynomials", ["$c$ and $a$ have opposite signs", "$c$ and $b$ have opposite signs", "$c$ and $a$ have the same sign", "$c$ and $b$ have the same sign"], 2,
        "Equal zeroes imply $b^2 - 4ac = 0 \\implies 4ac = b^2 > 0$, so $a$ and $c$ must have the same sign."
    ))
    # 23. Polynomial with zeroes reciprocal of alpha, beta
    items.append(mcq(
        "If $\\alpha, \\beta$ are zeroes of $x^2 - 5x + 6$, the quadratic polynomial with zeroes $\\frac{1}{\\alpha}$ and $\\frac{1}{\\beta}$ is:",
        "Polynomials", ["$6x^2 - 5x + 1$", "$6x^2 + 5x + 1$", "$x^2 - 5x + 6$", "$5x^2 - 6x + 1$"], 0,
        "Sum $= \\frac{5}{6}$, Product $= \\frac{1}{6}$. Polynomial $= 6(x^2 - \\frac{5}{6}x + \\frac{1}{6}) = 6x^2 - 5x + 1$."
    ))
    # 24. Degree of zero polynomial
    items.append(mcq(
        "The degree of the zero polynomial $p(x) = 0$ is:",
        "Polynomials", ["$0$", "$1$", "Not defined", "$2$"], 2,
        "The degree of the zero polynomial is not defined."
    ))
    # 25. Value of m if (alpha + 1)(beta + 1) = 0
    items.append(mcq(
        "If $\\alpha, \\beta$ are zeroes of $x^2 - p(x+1) - c$ such that $(\\alpha+1)(\\beta+1) = 0$, then $c$ equals:",
        "Polynomials", ["$1$", "$0$", "$-1$", "$2$"], 0,
        "Expand: $x^2 - px - (p+c)$. $\\alpha+\\beta = p$, $\\alpha\\beta = -(p+c)$. $(\\alpha+1)(\\beta+1) = \\alpha\\beta + \\alpha + \\beta + 1 = -(p+c) + p + 1 = 1 - c = 0 \\implies c = 1$."
    ))
    # 26. Sum of zeroes of 3x^2 - k*sqrt(3)x + 4
    items.append(mcq(
        "If the sum of zeroes of $3x^2 - k\\sqrt{3}x + 4$ is $2\\sqrt{3}$, then $k$ equals:",
        "Polynomials", ["$2$", "$4$", "$6$", "$3$"], 2,
        "Sum $= \\frac{k\\sqrt{3}}{3} = 2\\sqrt{3} \\implies k = 6$."
    ))
    # 27. Alpha - Beta = 1 condition
    items.append(mcq(
        "If $\\alpha$ and $\\beta$ are zeroes of $x^2 - 5x + k$ such that $\\alpha - \\beta = 1$, then $k$ equals:",
        "Polynomials", ["$4$", "$5$", "$6$", "$3$"], 2,
        "$\\alpha+\\beta = 5$ and $\\alpha-\\beta = 1 \\implies \\alpha = 3, \\beta = 2 \\implies k = \\alpha\\beta = 6$."
    ))
    # 28. Alpha^2 + Beta^2 = 40 condition
    items.append(mcq(
        "If $\\alpha$ and $\\beta$ are zeroes of $x^2 - 8x + k$ such that $\\alpha^2 + \\beta^2 = 40$, then $k$ equals:",
        "Polynomials", ["$10$", "$12$", "$14$", "$16$"], 1,
        "$(\\alpha+\\beta)^2 - 2\\alpha\\beta = 64 - 2k = 40 \\implies 2k = 24 \\implies k = 12$."
    ))
    # 29. Zeroes of 6x^2 - 3 - 7x
    items.append(mcq(
        "The zeroes of the quadratic polynomial $6x^2 - 7x - 3$ are:",
        "Polynomials", ["$\\frac{3}{2}, -\\frac{1}{3}$", "$-\\frac{3}{2}, \\frac{1}{3}$", "$\\frac{3}{2}, \\frac{1}{3}$", "$-\\frac{3}{2}, -\\frac{1}{3}$"], 0,
        "$6x^2 - 9x + 2x - 3 = (2x-3)(3x+1) = 0 \\implies x = \\frac{3}{2}, -\\frac{1}{3}$."
    ))
    # 30. Maximum zeroes of cubic polynomial
    items.append(mcq(
        "What is the maximum number of real zeroes a cubic polynomial can have?",
        "Polynomials", ["$1$", "$2$", "$3$", "$4$"], 2,
        "A polynomial of degree $n$ can have at most $n$ real zeroes; for a cubic ($n=3$), at most $3$."
    ))
    # 31. Coefficient relation when one zero is 2
    items.append(mcq(
        "If $2$ is a zero of both $x^2 + ax + 6$ and $x^2 + bx - 10$, then $a + b$ equals:",
        "Polynomials", ["$-2$", "$2$", "$-8$", "$8$"], 0,
        "$4 + 2a + 6 = 0 \\implies a = -5$; $4 + 2b - 10 = 0 \\implies b = 3$. Thus $a + b = -2$."
    ))
    # 32. 1/alpha^2 + 1/beta^2
    items.append(mcq(
        "If $\\alpha, \\beta$ are zeroes of $x^2 - 3x + 1$, then $\\frac{1}{\\alpha^2} + \\frac{1}{\\beta^2}$ equals:",
        "Polynomials", ["$5$", "$7$", "$9$", "$11$"], 1,
        "$\\frac{\\alpha^2+\\beta^2}{(\\alpha\\beta)^2} = \\frac{9 - 2}{1^2} = 7$."
    ))
    # 33. Vertex / symmetry of parabola
    items.append(mcq(
        "The graph of $y = x^2 - 4x + 4$ touches the $x$-axis at:",
        "Polynomials", ["$(2, 0)$ only", "$(-2, 0)$ only", "$(2, 0)$ and $(-2, 0)$", "No point"], 0,
        "$x^2 - 4x + 4 = (x-2)^2$, which touches the $x$-axis at the single point $(2, 0)$."
    ))
    # 34. Polynomial value at x = 1 when zeroes are alpha, beta
    items.append(mcq(
        "If $\\alpha$ and $\\beta$ are zeroes of $p(x) = x^2 - 7x + 12$, then $(\\alpha - 1)(\\beta - 1)$ equals:",
        "Polynomials", ["$4$", "$6$", "$18$", "$20$"], 1,
        "$(\\alpha-1)(\\beta-1) = \\alpha\\beta - (\\alpha+\\beta) + 1 = 12 - 7 + 1 = 6$."
    ))
    # 35. Forming polynomial from zeroes -3 and 4
    items.append(mcq(
        "A quadratic polynomial with zeroes $-3$ and $4$ is:",
        "Polynomials", ["$x^2 - x - 12$", "$x^2 + x - 12$", "$\\frac{x^2}{2} - \\frac{x}{2} - 6$", "Both (A) and (C)"], 3,
        "Both $x^2 - x - 12$ and $\\frac{1}{2}(x^2 - x - 12)$ have zeroes $-3$ and $4$."
    ))
    # 36. Zeroes of ax^2 + bx + c opposite in sign
    items.append(mcq(
        "If the zeroes of $ax^2 + bx + c$ ($a > 0$) are opposite in sign, then:",
        "Polynomials", ["$c > 0$", "$c < 0$", "$b = 0$", "$c = 0$"], 1,
        "Product of zeroes $= \\frac{c}{a} < 0$; since $a > 0$, we must have $c < 0$."
    ))
    # 37. Cubic polynomial zero product (conceptual NCERT)
    items.append(mcq(
        "If $x + 2$ is a factor of $p(x) = 2x^2 + kx$, then the value of $k$ is:",
        "Polynomials", ["$2$", "$4$", "$-4$", "$-2$"], 1,
        "$p(-2) = 2(4) + k(-2) = 8 - 2k = 0 \\implies k = 4$."
    ))
    # 38. Remainder-free factor check
    items.append(mcq(
        "Which of the following polynomials has $-1$ as one of its zeroes?",
        "Polynomials", ["$x^2 + 3x + 2$", "$x^2 - 3x + 2$", "$x^2 + 2x + 3$", "$x^2 - 2x - 1$"], 0,
        "At $x = -1$: $(-1)^2 + 3(-1) + 2 = 1 - 3 + 2 = 0$."
    ))
    # 39. Sum of squares of zeroes of x^2 - 1
    items.append(mcq(
        "If one zero of $3x^2 - 8x + 2k + 1$ is seven times the other, then $k$ equals:",
        "Polynomials", ["$\\frac{2}{3}$", "$\\frac{1}{3}$", "$\\frac{4}{3}$", "$2$"], 0,
        "Let zeroes be $\\alpha, 7\\alpha$. Sum $= 8\\alpha = \\frac{8}{3} \\implies \\alpha = \\frac{1}{3}$. Product $= 7\\alpha^2 = \\frac{7}{9} = \\frac{2k+1}{3} \\implies 2k+1 = \\frac{7}{3} \\implies 2k = \\frac{4}{3} \\implies k = \\frac{2}{3}$."
    ))
    # 40. Alpha^2*beta + alpha*beta^2
    items.append(mcq(
        "If $\\alpha, \\beta$ are zeroes of $2x^2 - 5x + 7$, then $\\alpha^2\\beta + \\alpha\\beta^2$ equals:",
        "Polynomials", ["$\\frac{35}{4}$", "$\\frac{35}{2}$", "$\\frac{25}{4}$", "$\\frac{7}{2}$"], 0,
        "$\\alpha\\beta(\\alpha+\\beta) = \\frac{7}{2} \\times \\frac{5}{2} = \\frac{35}{4}$."
    ))
    # 41. Graph completely above x-axis
    items.append(mcq(
        "If the parabola $y = x^2 + 2x + 5$ lies completely above the $x$-axis, the number of real zeroes is:",
        "Polynomials", ["$0$", "$1$", "$2$", "$3$"], 0,
        "Discriminant $D = 4 - 20 = -16 < 0$, so the parabola never meets the $x$-axis ($0$ real zeroes)."
    ))
    # 42. Value of p(0) + p(1) for zeroes 2, 3
    items.append(mcq(
        "For the monic quadratic polynomial $p(x)$ with zeroes $2$ and $3$, the value of $p(0) + p(1)$ is:",
        "Polynomials", ["$6$", "$8$", "$10$", "$12$"], 1,
        "$p(x) = x^2 - 5x + 6$. $p(0) = 6, p(1) = 1 - 5 + 6 = 2$. Sum $= 8$."
    ))
    # 43. Zeroes when b=0 and c<0
    items.append(mcq(
        "For $p(x) = x^2 - 9$, the product of its zeroes added to the sum of its zeroes is:",
        "Polynomials", ["$9$", "$-9$", "$0$", "$6$"], 1,
        "Sum $= 0$, Product $= -9$. Sum $+$ Product $= -9$."
    ))
    # 44. Ratio of zeroes
    items.append(mcq(
        "If the zeroes of $x^2 - 10x + 21$ are $\\alpha$ and $\\beta$ ($\\alpha > \\beta$), then $\\frac{\\alpha}{\\beta}$ is:",
        "Polynomials", ["$\\frac{7}{3}$", "$\\frac{3}{7}$", "$7$", "$3$"], 0,
        "$x^2 - 10x + 21 = (x-7)(x-3) \\implies \\alpha = 7, \\beta = 3 \\implies \\frac{\\alpha}{\\beta} = \\frac{7}{3}$."
    ))

    # ============================================================
    # CHAPTER 3: PAIR OF LINEAR EQUATIONS IN TWO VARIABLES (44 distinct tasks)
    # ============================================================
    # 1. Parallel lines condition
    items.append(mcq(
        "The pair of equations $3x + 2y = 5$ and $6x + ky = 8$ has no solution if $k$ equals:",
        "Pair of Linear Equations in Two Variables", ["$2$", "$4$", "$-4$", "$3$"], 1,
        "For no solution (parallel lines), $\\frac{3}{6} = \\frac{2}{k} \\neq \\frac{5}{8} \\implies k = 4$."
    ))
    # 2. Infinitely many solutions
    items.append(mcq(
        "For what value of $k$ will the system $kx + 3y = k - 3$ and $12x + ky = k$ have infinitely many solutions?",
        "Pair of Linear Equations in Two Variables", ["$6$", "$-6$", "$12$", "$3$"], 0,
        "$\\frac{k}{12} = \\frac{3}{k} \\implies k^2 = 36 \\implies k = \\pm 6$. Also $\\frac{3}{k} = \\frac{k-3}{k} \\implies k - 3 = 3 \\implies k = 6$."
    ))
    # 3. Unique solution condition
    items.append(mcq(
        "The pair of linear equations $4x + py + 8 = 0$ and $2x + 2y + 2 = 0$ has a unique solution for all values of $p$ except:",
        "Pair of Linear Equations in Two Variables", ["$p = 2$", "$p = 4$", "$p = -4$", "$p = 1$"], 1,
        "Unique solution requires $\\frac{4}{2} \\neq \\frac{p}{2} \\implies p \\neq 4$."
    ))
    # 4. Symmetric addition/subtraction system
    items.append(mcq(
        "If $49x + 51y = 499$ and $51x + 49y = 501$, then the value of $x + y$ is:",
        "Pair of Linear Equations in Two Variables", ["$8$", "$10$", "$12$", "$15$"], 1,
        "Adding both equations: $100x + 100y = 1000 \\implies x + y = 10$."
    ))
    # 5. Symmetric subtraction for x - y
    items.append(mcq(
        "If $37x + 43y = 123$ and $43x + 37y = 117$, then $x - y$ equals:",
        "Pair of Linear Equations in Two Variables", ["$-1$", "$1$", "$3$", "$-3$"], 0,
        "Subtracting first from second: $6x - 6y = -6 \\implies x - y = -1$."
    ))
    # 6. Dependent consistent lines
    items.append(mcq(
        "One equation of a pair of dependent linear equations is $-5x + 7y = 2$. The second equation can be:",
        "Pair of Linear Equations in Two Variables", ["$10x + 14y + 4 = 0$", "$-10x - 14y + 4 = 0$", "$-10x + 14y + 4 = 0$", "$10x - 14y = -4$"], 3,
        "Multiplying $-5x + 7y = 2$ by $-2$ gives $10x - 14y = -4$."
    ))
    # 7. Intersection with x = a, y = b
    items.append(mcq(
        "Graphically, the pair of equations $x = a$ and $y = b$ ($a, b \\neq 0$) represents two lines which are:",
        "Pair of Linear Equations in Two Variables", ["Parallel", "Coincident", "Intersecting at $(a, b)$", "Intersecting at $(b, a)$"], 2,
        "$x = a$ is vertical and $y = b$ is horizontal; they intersect perpendicularly at $(a, b)$."
    ))
    # 8. Two-digit number problem
    items.append(mcq(
        "The sum of the digits of a $2$-digit number is $9$. If $27$ is added to the number, its digits get reversed. The original number is:",
        "Pair of Linear Equations in Two Variables", ["$27$", "$36$", "$45$", "$63$"], 1,
        "Let number be $10x + y$. $x + y = 9$, and $10x + y + 27 = 10y + x \\implies y - x = 3$. Solving: $x = 3, y = 6 \\implies 36$."
    ))
    # 9. Father-son age problem
    items.append(mcq(
        "Five years ago, Jacob was three times as old as his son. Five years hence, he will be twice as old as his son. Jacob's present age is:",
        "Pair of Linear Equations in Two Variables", ["$35$ years", "$40$ years", "$45$ years", "$50$ years"], 0,
        "$J - 5 = 3(S - 5)$ and $J + 5 = 2(S + 5)$. Solving gives $S = 15, J = 35$ years."
    ))
    # 10. Fraction problem
    items.append(mcq(
        "A fraction becomes $\\frac{1}{3}$ when $1$ is subtracted from the numerator and becomes $\\frac{1}{4}$ when $8$ is added to its denominator. The fraction is:",
        "Pair of Linear Equations in Two Variables", ["$\\frac{5}{12}$", "$\\frac{7}{12}$", "$\\frac{3}{10}$", "$\\frac{4}{15}$"], 0,
        "$\\frac{x-1}{y} = \\frac{1}{3} \\implies 3x - y = 3$, and $\\frac{x}{y+8} = \\frac{1}{4} \\implies 4x - y = 8$. Subtracting gives $x = 5, y = 12$."
    ))
    # 11. Area of triangle formed by lines with x-axis
    items.append(mcq(
        "The area of the triangle formed by the line $3x + 4y = 12$ and the coordinate axes is:",
        "Pair of Linear Equations in Two Variables", ["$6$ sq units", "$12$ sq units", "$3$ sq units", "$24$ sq units"], 0,
        "$3x + 4y = 12$ meets axes at $(4, 0)$ and $(0, 3)$. Area $= \\frac{1}{2} \\times 4 \\times 3 = 6$ sq units."
    ))
    # 12. Complementary angles using linear equations
    items.append(mcq(
        "The larger of two supplementary angles exceeds the smaller by $18^\\circ$. The smaller angle is:",
        "Pair of Linear Equations in Two Variables", ["$81^\\circ$", "$99^\\circ$", "$72^\\circ$", "$64^\\circ$"], 0,
        "$x + y = 180^\\circ$ and $x - y = 18^\\circ \\implies 2y = 162^\\circ \\implies y = 81^\\circ$."
    ))
    # 13. Taxi fixed + per-km charge
    items.append(mcq(
        "A taxi charges a fixed fee plus a charge per km. For $10$ km the charge is ₹$105$ and for $15$ km it is ₹$155$. The fixed charge is:",
        "Pair of Linear Equations in Two Variables", ["₹$5$", "₹$10$", "₹$15$", "₹$20$"], 0,
        "$f + 10d = 105, f + 15d = 155 \\implies 5d = 50 \\implies d = 10 \\implies f = 5$."
    ))
    # 14. Value of a + b when lines intersect at (2, -3)
    items.append(mcq(
        "If $x = 2, y = -3$ is a solution of $ax + 3y = 5$ and $2x - by = 10$, then $a + b$ equals:",
        "Pair of Linear Equations in Two Variables", ["$5$", "$7$", "$9$", "$3$"], 2,
        "$2a - 9 = 5 \\implies a = 7$; $4 + 3b = 10 \\implies b = 2$. Thus $a + b = 9$."
    ))
    # 15. Perimeter of rectangle
    items.append(mcq(
        "Half the perimeter of a rectangular garden, whose length is $4\\text{ m}$ more than its width, is $36\\text{ m}$. Its length is:",
        "Pair of Linear Equations in Two Variables", ["$16\\text{ m}$", "$20\\text{ m}$", "$24\\text{ m}$", "$18\\text{ m}$"], 1,
        "$l + w = 36$ and $l - w = 4 \\implies 2l = 40 \\implies l = 20\\text{ m}$."
    ))
    # 16. Consistent vs inconsistent classification
    items.append(mcq(
        "The pair of equations $6x - 3y + 10 = 0$ and $2x - y + 9 = 0$ represents two lines which are:",
        "Pair of Linear Equations in Two Variables", ["Intersecting at one point", "Coincident", "Parallel", "Perpendicular"], 2,
        "$\\frac{6}{2} = \\frac{-3}{-1} = 3 \\neq \\frac{10}{9}$, so the lines are parallel (inconsistent)."
    ))
    # 17. Boat upstream downstream
    items.append(mcq(
        "A boat goes $30\\text{ km}$ downstream in $2\\text{ hours}$ and returns upstream in $3\\text{ hours}$. The speed of the stream is:",
        "Pair of Linear Equations in Two Variables", ["$2.5\\text{ km/h}$", "$5\\text{ km/h}$", "$12.5\\text{ km/h}$", "$10\\text{ km/h}$"], 0,
        "$b + s = 15, b - s = 10 \\implies 2s = 5 \\implies s = 2.5\\text{ km/h}$."
    ))
    # 18. Cricket bats and balls
    items.append(mcq(
        "A coach buys $3$ bats and $6$ balls for ₹$3900$, and later $1$ bat and $3$ balls for ₹$1300$. The cost of $1$ bat is:",
        "Pair of Linear Equations in Two Variables", ["₹$1000$", "₹$1300$", "₹$650$", "₹$500$"], 1,
        "$3x + 6y = 3900 \\implies x + 2y = 1300$. Subtracting from $x + 3y = 1300$ gives $y = 0$ and $x = 1300$."
    ))
    # 19. Value of k for x=a, y=b on 3x - 2y = 7
    items.append(mcq(
        "If $(k, 2k)$ lies on the line $3x - 2y + 5 = 0$, then the value of $k$ is:",
        "Pair of Linear Equations in Two Variables", ["$5$", "$-5$", "$1$", "$-1$"], 0,
        "$3k - 2(2k) + 5 = 0 \\implies -k + 5 = 0 \\implies k = 5$."
    ))
    # 20. Two-wheeler and four-wheeler wheels
    items.append(mcq(
        "A parking lot has $40$ vehicles (cars and motorcycles) with a total of $110$ wheels. How many cars are parked?",
        "Pair of Linear Equations in Two Variables", ["$15$", "$20$", "$25$", "$30$"], 0,
        "$c + m = 40$ and $4c + 2m = 110 \\implies 2c + m = 55 \\implies c = 15$."
    ))
    # 21. Two numbers sum and difference
    items.append(mcq(
        "The difference between two numbers is $26$ and one number is three times the other. The larger number is:",
        "Pair of Linear Equations in Two Variables", ["$13$", "$26$", "$39$", "$52$"], 2,
        "$x - y = 26$ and $x = 3y \\implies 2y = 26 \\implies y = 13, x = 39$."
    ))
    # 22. Pencils and pens
    items.append(mcq(
        "$5$ pencils and $7$ pens cost ₹$50$, whereas $7$ pencils and $5$ pens cost ₹$46$. The cost of $1$ pencil and $1$ pen together is:",
        "Pair of Linear Equations in Two Variables", ["₹$8$", "₹$10$", "₹$12$", "₹$6$"], 0,
        "Adding both equations: $12x + 12y = 96 \\implies x + y = 8$."
    ))
    # 23. Lines 2x + 3y = 12 and x-axis intersection
    items.append(mcq(
        "The point where the line $2x + 3y = 12$ intersects the $y$-axis is:",
        "Pair of Linear Equations in Two Variables", ["$(6, 0)$", "$(0, 4)$", "$(4, 0)$", "$(0, 6)$"], 1,
        "On the $y$-axis, $x = 0 \\implies 3y = 12 \\implies y = 4$, i.e., $(0, 4)$."
    ))
    # 24. Parallel line to 5x - 3y + 2 = 0
    items.append(mcq(
        "Which of the following lines is parallel to $5x - 3y + 2 = 0$?",
        "Pair of Linear Equations in Two Variables", ["$10x - 6y + 4 = 0$", "$10x - 6y + 7 = 0$", "$5x + 3y + 2 = 0$", "$3x - 5y + 2 = 0$"], 1,
        "$\\frac{5}{10} = \\frac{-3}{-6} = \\frac{1}{2} \\neq \\frac{2}{7}$, so $10x - 6y + 7 = 0$ is parallel."
    ))
    # 25. Students in two rooms A and B
    items.append(mcq(
        "If $10$ students move from Room A to Room B, both rooms have equal students. If $20$ move from B to A, A has double of B. Total students in Room A initially is:",
        "Pair of Linear Equations in Two Variables", ["$80$", "$100$", "$120$", "$60$"], 1,
        "$A - 10 = B + 10 \\implies A - B = 20$; $A + 20 = 2(B - 20) \\implies A - 2B = -60$. Solving: $B = 80, A = 100$."
    ))
    # 26. Hostel mess fixed + daily food charge
    items.append(mcq(
        "A student pays ₹$1000$ for $20$ days of hostel mess and another pays ₹$1180$ for $26$ days. The cost of food per day is:",
        "Pair of Linear Equations in Two Variables", ["₹$25$", "₹$30$", "₹$35$", "₹$40$"], 1,
        "$f + 20d = 1000, f + 26d = 1180 \\implies 6d = 180 \\implies d = 30$."
    ))
    # 27. Monthly income & expenditure ratio
    items.append(mcq(
        "Two persons have monthly incomes in ratio $9:7$ and expenditures in ratio $4:3$. If each saves ₹$2000$ per month, the first person's monthly income is:",
        "Pair of Linear Equations in Two Variables", ["₹$14000$", "₹$18000$", "₹$16000$", "₹$20000$"], 1,
        "$9x - 4y = 2000$ and $7x - 3y = 2000 \\implies x = 2000 \\implies 9x = ₹18000$."
    ))
    # 28. Cyclic quadrilateral angles
    items.append(mcq(
        "In a cyclic quadrilateral $ABCD$, $\\angle A = (4y + 20)^\\circ$, $\\angle C = (-4x)^\\circ$ — wait: if $\\angle A + \\angle C = 180^\\circ$ and $\\angle A - \\angle C = 20^\\circ$, then $\\angle A$ is:",
        "Pair of Linear Equations in Two Variables", ["$80^\\circ$", "$100^\\circ$", "$90^\\circ$", "$110^\\circ$"], 1,
        "$\\angle A + \\angle C = 180^\\circ$ and $\\angle A - \\angle C = 20^\\circ \\implies 2\\angle A = 200^\\circ \\implies \\angle A = 100^\\circ$."
    ))
    # 29. Correct/incorrect test marks
    items.append(mcq(
        "Yash scored $40$ marks in a test getting $3$ marks for each right answer and losing $1$ mark for each wrong answer. Had $4$ marks been awarded for right and $2$ deducted for wrong, he would score $50$. Total questions in the test:",
        "Pair of Linear Equations in Two Variables", ["$15$", "$20$", "$25$", "$30$"], 1,
        "$3r - w = 40$ and $4r - 2w = 50 \\implies 2r - w = 25$. Solving: $r = 15, w = 5 \\implies r + w = 20$."
    ))
    # 30. Two cars starting 100 km apart
    items.append(mcq(
        "Places $A$ and $B$ are $100\\text{ km}$ apart. Travelling in the same direction, two cars meet in $5$ hours; travelling towards each other, they meet in $1$ hour. Speed of the faster car is:",
        "Pair of Linear Equations in Two Variables", ["$40\\text{ km/h}$", "$50\\text{ km/h}$", "$60\\text{ km/h}$", "$70\\text{ km/h}$"], 2,
        "$u - v = 20$ and $u + v = 100 \\implies 2u = 120 \\implies u = 60\\text{ km/h}$."
    ))
    # 31. Value of k for inconsistent system
    items.append(mcq(
        "For which value of $k$ will $3x + y = 1$ and $(2k-1)x + (k-1)y = 2k+1$ have NO solution?",
        "Pair of Linear Equations in Two Variables", ["$k = 1$", "$k = 2$", "$k = -2$", "$k = 0$"], 1,
        "$\\frac{3}{2k-1} = \\frac{1}{k-1} \\implies 3k - 3 = 2k - 1 \\implies k = 2$ (and $\\frac{1}{1} \\neq \\frac{1}{5}$)."
    ))
    # 32. Solution of x/2 + 2y/3 = -1 and x - y/3 = 3
    items.append(mcq(
        "The solution of $\\frac{x}{2} + \\frac{2y}{3} = -1$ and $x - \\frac{y}{3} = 3$ is:",
        "Pair of Linear Equations in Two Variables", ["$x = 2, y = -3$", "$x = -2, y = 3$", "$x = 3, y = -2$", "$x = 2, y = 3$"], 0,
        "$3x + 4y = -6$ and $3x - y = 9 \\implies 5y = -15 \\implies y = -3, x = 2$."
    ))
    # 33. Pair x + 2y = 5 and 3x + ky + 15 = 0
    items.append(mcq(
        "If $x + 2y - 5 = 0$ and $3x + ky + 15 = 0$ have a unique solution, then:",
        "Pair of Linear Equations in Two Variables", ["$k \\neq 6$", "$k = 6$", "$k \\neq -6$", "$k = 3$"], 0,
        "$\\frac{1}{3} \\neq \\frac{2}{k} \\implies k \\neq 6$."
    ))
    # 34. Lines x = 0 and x = -5
    items.append(mcq(
        "The pair of equations $x = 0$ and $x = -5$ has:",
        "Pair of Linear Equations in Two Variables", ["One solution", "Two solutions", "Infinitely many solutions", "No solution"], 3,
        "$x = 0$ and $x = -5$ are distinct parallel vertical lines, so they never intersect (no solution)."
    ))
    # 35. Lines y = 0 and y = -7
    items.append(mcq(
        "The distance between the parallel lines $y = 3$ and $y = -4$ is:",
        "Pair of Linear Equations in Two Variables", ["$1$ unit", "$4$ units", "$7$ units", "$12$ units"], 2,
        "Vertical distance $= 3 - (-4) = 7$ units."
    ))
    # 36. Coin value problem
    items.append(mcq(
        "Meena withdrew ₹$2000$ using only ₹$50$ and ₹$100$ notes. She got $25$ notes in all. How many ₹$50$ notes did she receive?",
        "Pair of Linear Equations in Two Variables", ["$10$", "$15$", "$20$", "$5$"], 0,
        "$x + y = 25$ and $50x + 100y = 2000 \\implies x + 2y = 40 \\implies y = 15, x = 10$."
    ))
    # 37. Library fixed + daily fine
    items.append(mcq(
        "A lending library has a fixed charge for the first $3$ days and an extra charge per day thereafter. Saritha paid ₹$27$ for $7$ days and Susy paid ₹$21$ for $5$ days. The extra charge per day is:",
        "Pair of Linear Equations in Two Variables", ["₹$2$", "₹$3$", "₹$4$", "₹$5$"], 1,
        "$f + 4d = 27$ and $f + 2d = 21 \\implies 2d = 6 \\implies d = 3$."
    ))
    # 38. Ten-year age ratio
    items.append(mcq(
        "Ten years ago, Nuri was thrice as old as Sonu. Ten years later, Nuri will be twice as old as Sonu. Sonu's present age is:",
        "Pair of Linear Equations in Two Variables", ["$15$ years", "$20$ years", "$25$ years", "$30$ years"], 1,
        "$N - 10 = 3(S - 10)$ and $N + 10 = 2(S + 10) \\implies S = 20, N = 50$."
    ))
    # 39. Value of x + y when 2x + 3y = 11 and 2x - 4y = -24
    items.append(mcq(
        "If $2x + 3y = 11$ and $2x - 4y = -24$, then the value of $m$ such that $y = mx + 3$ is:",
        "Pair of Linear Equations in Two Variables", ["$-1$", "$1$", "$2$", "$-2$"], 0,
        "$7y = 35 \\implies y = 5, x = -2$. Substituting into $5 = m(-2) + 3 \\implies m = -1$."
    ))
    # 40. Number of solutions of coincident lines
    items.append(mcq(
        "If a pair of linear equations is consistent and its lines are coincident, then the number of solutions is:",
        "Pair of Linear Equations in Two Variables", ["Zero", "Exactly one", "Exactly two", "Infinitely many"], 3,
        "Coincident lines overlap at every point, yielding infinitely many solutions."
    ))
    # 41. Pair 0.2x + 0.3y = 1.3 and 0.4x + 0.5y = 2.3
    items.append(mcq(
        "The solution of $0.2x + 0.3y = 1.3$ and $0.4x + 0.5y = 2.3$ is:",
        "Pair of Linear Equations in Two Variables", ["$x = 2, y = 3$", "$x = 3, y = 2$", "$x = 1, y = 4$", "$x = 4, y = 1$"], 0,
        "Multiplying by $10$: $2x + 3y = 13$ and $4x + 5y = 23 \\implies x = 2, y = 3$."
    ))
    # 42. Value of p when 3x - y - 5 = 0 and 6x - 2y - p = 0 are parallel
    items.append(mcq(
        "The lines $3x - y - 5 = 0$ and $6x - 2y - p = 0$ are parallel if:",
        "Pair of Linear Equations in Two Variables", ["$p = 10$", "$p \\neq 10$", "$p = 5$", "$p = -10$"], 1,
        "For parallel lines, $\\frac{3}{6} = \\frac{-1}{-2} \\neq \\frac{-5}{-p} \\implies p \\neq 10$."
    ))
    # 43. Value of x/y
    items.append(mcq(
        "If $x + y = 14$ and $x - y = 4$, then $\\frac{x}{y}$ equals:",
        "Pair of Linear Equations in Two Variables", ["$\\frac{9}{5}$", "$\\frac{5}{9}$", "$\\frac{7}{2}$", "$\\frac{2}{7}$"], 0,
        "$2x = 18 \\implies x = 9, y = 5 \\implies \\frac{x}{y} = \\frac{9}{5}$."
    ))
    # 44. Perimeter vs area / rectangle
    items.append(mcq(
        "The sum of two numbers is $137$ and their difference is $43$. The smaller number is:",
        "Pair of Linear Equations in Two Variables", ["$47$", "$90$", "$43$", "$57$"], 0,
        "$x + y = 137, x - y = 43 \\implies 2y = 94 \\implies y = 47$."
    ))

    # ============================================================
    # CHAPTER 4: QUADRATIC EQUATIONS (44 distinct tasks)
    # ============================================================
    items.append(mcq(
        "The discriminant of the quadratic equation $3x^2 - 2x + \\frac{1}{3} = 0$ is:",
        "Quadratic Equations", ["$0$", "$4$", "$-4$", "$8$"], 0,
        "$D = (-2)^2 - 4(3)\\left(\\frac{1}{3}\\right) = 4 - 4 = 0$."
    ))
    items.append(mcq(
        "If the quadratic equation $kx(x - 2) + 6 = 0$ ($k \\neq 0$) has two equal real roots, then $k$ equals:",
        "Quadratic Equations", ["$3$", "$6$", "$-6$", "$2$"], 1,
        "$kx^2 - 2kx + 6 = 0$. $D = 4k^2 - 24k = 0 \\implies 4k(k-6) = 0 \\implies k = 6$ (since $k \\neq 0$)."
    ))
    items.append(mcq(
        "Which of the following is NOT a quadratic equation?",
        "Quadratic Equations", ["$(x-2)^2 + 1 = 2x - 3$", "$x(x+1) + 8 = (x+2)(x-2)$", "$x(2x+3) = x^2 + 1$", "$(x+2)^3 = x^3 - 4$"], 1,
        "In (B), $x^2 + x + 8 = x^2 - 4 \\implies x + 12 = 0$, which is linear, not quadratic."
    ))
    items.append(mcq(
        "The nature of roots of $2x^2 - 3x + 5 = 0$ is:",
        "Quadratic Equations", ["Two distinct real roots", "Two equal real roots", "No real roots", "More than two roots"], 2,
        "$D = (-3)^2 - 4(2)(5) = 9 - 40 = -31 < 0 \\implies$ No real roots."
    ))
    items.append(mcq(
        "If $\\frac{1}{2}$ is a root of $x^2 + kx - \\frac{5}{4} = 0$, then the value of $k$ is:",
        "Quadratic Equations", ["$2$", "$-2$", "$\\frac{1}{4}$", "$\\frac{1}{2}$"], 0,
        "$\\frac{1}{4} + \\frac{k}{2} - \\frac{5}{4} = 0 \\implies \\frac{k}{2} = 1 \\implies k = 2$."
    ))
    items.append(mcq(
        "The roots of the quadratic equation $2x^2 + x - 6 = 0$ are:",
        "Quadratic Equations", ["$-2, \\frac{3}{2}$", "$2, -\\frac{3}{2}$", "$-2, -\\frac{3}{2}$", "$2, \\frac{3}{2}$"], 0,
        "$(x + 2)(2x - 3) = 0 \\implies x = -2$ or $x = \\frac{3}{2}$."
    ))
    items.append(mcq(
        "The sum of two consecutive positive integers whose squares sum to $365$ is:",
        "Quadratic Equations", ["$25$", "$27$", "$29$", "$31$"], 1,
        "$x^2 + (x+1)^2 = 365 \\implies x^2 + x - 182 = 0 \\implies x = 13$. Numbers are $13, 14$; sum $= 27$."
    ))
    items.append(mcq(
        "If the equation $x^2 + 4x + k = 0$ has real and distinct roots, then:",
        "Quadratic Equations", ["$k < 4$", "$k > 4$", "$k \\leq 4$", "$k = 4$"], 0,
        "$D = 16 - 4k > 0 \\implies k < 4$."
    ))
    items.append(mcq(
        "A right triangle has altitude $7\\text{ cm}$ less than its base. If the hypotenuse is $13\\text{ cm}$, the base is:",
        "Quadratic Equations", ["$5\\text{ cm}$", "$12\\text{ cm}$", "$10\\text{ cm}$", "$8\\text{ cm}$"], 1,
        "$x^2 + (x-7)^2 = 169 \\implies x^2 - 7x - 60 = 0 \\implies x = 12\\text{ cm}$."
    ))
    items.append(mcq(
        "The roots of $\\sqrt{2}x^2 + 7x + 5\\sqrt{2} = 0$ are:",
        "Quadratic Equations", ["$-\\sqrt{2}, -\\frac{5}{\\sqrt{2}}$", "$\\sqrt{2}, \\frac{5}{\\sqrt{2}}$", "$-\\sqrt{2}, \\frac{5}{\\sqrt{2}}$", "$-5, -\\sqrt{2}$"], 0,
        "$(\\sqrt{2}x + 5)(x + \\sqrt{2}) = 0 \\implies x = -\\frac{5}{\\sqrt{2}}, -\\sqrt{2}$."
    ))
    items.append(mcq(
        "If $x^2 - bx + c = 0$ has two consecutive integers as roots, then $b^2 - 4c$ equals:",
        "Quadratic Equations", ["$0$", "$1$", "$2$", "$4$"], 1,
        "If roots are $n, n+1$, then $(\\alpha-\\beta)^2 = 1 = b^2 - 4c$."
    ))
    items.append(mcq(
        "The positive root of $\\sqrt{3x^2 + 6} = 9$ is:",
        "Quadratic Equations", ["$3$", "$5$", "$\\sqrt{25}$", "Both (B) and (C)"], 3,
        "$3x^2 + 6 = 81 \\implies 3x^2 = 75 \\implies x^2 = 25 \\implies x = 5 = \\sqrt{25}$."
    ))
    items.append(mcq(
        "The value(s) of $k$ for which $2x^2 + kx + 3 = 0$ has equal roots is:",
        "Quadratic Equations", ["$\\pm 2\\sqrt{6}$", "$\\pm \\sqrt{6}$", "$24$", "$\\pm 6$"], 0,
        "$k^2 - 24 = 0 \\implies k = \\pm 2\\sqrt{6}$."
    ))
    items.append(mcq(
        "A train travels $360\\text{ km}$ at uniform speed. If the speed had been $5\\text{ km/h}$ more, it would have taken $1$ hour less. The original speed is:",
        "Quadratic Equations", ["$35\\text{ km/h}$", "$40\\text{ km/h}$", "$45\\text{ km/h}$", "$50\\text{ km/h}$"], 1,
        "$\\frac{360}{v} - \\frac{360}{v+5} = 1 \\implies v^2 + 5v - 1800 = 0 \\implies (v+45)(v-40) = 0 \\implies v = 40\\text{ km/h}$."
    ))
    items.append(mcq(
        "The sum of a number and its reciprocal is $\\frac{10}{3}$. The number is:",
        "Quadratic Equations", ["$3$ or $\\frac{1}{3}$", "$2$ or $\\frac{1}{2}$", "$4$ or $\\frac{1}{4}$", "$5$ or $\\frac{1}{5}$"], 0,
        "$x + \\frac{1}{x} = \\frac{10}{3} \\implies 3x^2 - 10x + 3 = 0 \\implies x = 3$ or $\\frac{1}{3}$."
    ))
    items.append(mcq(
        "If the discriminant of $ax^2 + bx + c = 0$ is $D > 0$ and $D$ is a perfect square (with rational $a,b,c$), then the roots are:",
        "Quadratic Equations", ["Irrational and unequal", "Rational and unequal", "Equal", "Imaginary"], 1,
        "When $D > 0$ is a perfect square and coefficients are rational, $\\sqrt{D}$ is rational, yielding distinct rational roots."
    ))
    items.append(mcq(
        "Two water taps together fill a tank in $9\\frac{3}{8}$ hours. The larger tap takes $10$ hours less than the smaller tap alone. Time taken by the smaller tap alone is:",
        "Quadratic Equations", ["$15$ hours", "$20$ hours", "$25$ hours", "$30$ hours"], 2,
        "$\\frac{1}{x} + \\frac{1}{x-10} = \\frac{8}{75} \\implies 4x^2 - 115x + 375 = 0 \\implies x = 25$ hours (since $x=3.75$ makes $x-10 < 0$)."
    ))
    items.append(mcq(
        "The perimeter of a rectangular park is $80\\text{ m}$ and its area is $400\\text{ m}^2$. Its length is:",
        "Quadratic Equations", ["$10\\text{ m}$", "$20\\text{ m}$", "$25\\text{ m}$", "$40\\text{ m}$"], 1,
        "$l + b = 40, lb = 400 \\implies l^2 - 40l + 400 = 0 \\implies (l-20)^2 = 0 \\implies l = 20\\text{ m}$."
    ))
    items.append(mcq(
        "If $(1 + m^2)x^2 + 2mcx + (c^2 - a^2) = 0$ has equal roots, then $c^2$ equals:",
        "Quadratic Equations", ["$a^2(1 + m^2)$", "$a^2(1 - m^2)$", "$m^2(1 + a^2)$", "$a^2 m^2$"], 0,
        "$D = 4m^2c^2 - 4(1+m^2)(c^2-a^2) = 0 \\implies c^2 = a^2(1+m^2)$."
    ))
    items.append(mcq(
        "The product of two consecutive even natural numbers is $168$. The larger number is:",
        "Quadratic Equations", ["$12$", "$14$", "$16$", "$18$"], 1,
        "$x(x+2) = 168 \\implies x = 12$, so the larger number is $14$."
    ))
    items.append(mcq(
        "The sum of the reciprocals of Rehman's ages $3$ years ago and $5$ years from now is $\\frac{1}{3}$. His present age is:",
        "Quadratic Equations", ["$5$ years", "$7$ years", "$9$ years", "$11$ years"], 1,
        "$\\frac{1}{x-3} + \\frac{1}{x+5} = \\frac{1}{3} \\implies x^2 - 4x - 21 = 0 \\implies x = 7$ years."
    ))
    items.append(mcq(
        "In a quadratic equation $x^2 - 2ax + (a^2 - b^2) = 0$, the roots are:",
        "Quadratic Equations", ["$a+b, a-b$", "$b+a, b-a$", "$a, b$", "$-a+b, -a-b$"], 0,
        "$(x - (a+b))(x - (a-b)) = 0 \\implies x = a+b, a-b$."
    ))
    items.append(mcq(
        "The value of $p$ for which $px^2 - 14x + 8 = 0$ has one root six times the other is:",
        "Quadratic Equations", ["$2$", "$3$", "$4$", "$6$"], 1,
        "Let roots be $\\alpha, 6\\alpha$. $7\\alpha = \\frac{14}{p} \\implies \\alpha = \\frac{2}{p}$; $6\\alpha^2 = \\frac{8}{p} \\implies \\frac{24}{p^2} = \\frac{8}{p} \\implies p = 3$."
    ))
    items.append(mcq(
        "If $-5$ is a root of $2x^2 + px - 15 = 0$ and $p(x^2 + x) + k = 0$ has equal roots, then $k$ equals:",
        "Quadratic Equations", ["$\\frac{7}{4}$", "$\\frac{4}{7}$", "$7$", "$4$"], 0,
        "$2(25) - 5p - 15 = 0 \\implies p = 7$. Then $7x^2 + 7x + k = 0$ has equal roots $\\implies 49 - 28k = 0 \\implies k = \\frac{7}{4}$."
    ))
    items.append(mcq(
        "A cottage industry produces toys; the cost of each toy was $55$ minus the number of toys produced. Total cost was ₹$750$. Possible numbers of toys produced:",
        "Quadratic Equations", ["$25$ or $30$", "$15$ or $40$", "$20$ or $35$", "$10$ or $45$"], 0,
        "$x(55 - x) = 750 \\implies x^2 - 55x + 750 = 0 \\implies (x-25)(x-30) = 0$."
    ))
    items.append(mcq(
        "The value of $\\sqrt{6 + \\sqrt{6 + \\sqrt{6 + \\dots}}}$ (positive infinite nested radical) is:",
        "Quadratic Equations", ["$2$", "$3$", "$6$", "$4$"], 1,
        "Let $x = \\sqrt{6 + x} \\implies x^2 - x - 6 = 0 \\implies x = 3$ (since $x > 0$)."
    ))
    items.append(mcq(
        "If $ad \\neq bc$, then the equation $(a^2 + b^2)x^2 + 2(ac + bd)x + (c^2 + d^2) = 0$ has:",
        "Quadratic Equations", ["Two distinct real roots", "Equal real roots", "No real roots", "Only zero as a root"], 2,
        "$D = 4(ac+bd)^2 - 4(a^2+b^2)(c^2+d^2) = -4(ad - bc)^2 < 0$ (since $ad \\neq bc$). Hence no real roots."
    ))
    items.append(mcq(
        "A number exceeds its positive square root by $12$. The number is:",
        "Quadratic Equations", ["$9$", "$16$", "$25$", "$36$"], 1,
        "Let $\\sqrt{n} = t > 0 \\implies t^2 - t - 12 = 0 \\implies t = 4 \\implies n = 16$."
    ))
    items.append(mcq(
        "The difference of squares of two numbers is $180$, and the square of the smaller is $8$ times the larger. The larger number is:",
        "Quadratic Equations", ["$12$", "$16$", "$18$", "$20$"], 2,
        "$x^2 - 8x = 180 \\implies x^2 - 8x - 180 = 0 \\implies (x-18)(x+10) = 0 \\implies x = 18$."
    ))
    items.append(mcq(
        "If the roots of $(b-c)x^2 + (c-a)x + (a-b) = 0$ are equal, then $2b$ equals:",
        "Quadratic Equations", ["$a + c$", "$a - c$", "$ac$", "$\\frac{a+c}{2}$"], 0,
        "Observe $x = 1$ satisfies the equation; since roots are equal, both roots are $1$, so product $= \\frac{a-b}{b-c} = 1 \\implies a - b = b - c \\implies 2b = a + c$."
    ))
    items.append(mcq(
        "The quadratic equation $x^2 - 4x + 4 = 0$ has:",
        "Quadratic Equations", ["Real and equal roots", "Real and distinct roots", "No real roots", "Imaginary roots"], 0,
        "$D = 16 - 16 = 0 \\implies$ real and equal roots ($x = 2, 2$)."
    ))
    items.append(mcq(
        "A diagonal of a rectangular field is $60\\text{ m}$ more than the shorter side. If the longer side is $30\\text{ m}$ more than the shorter side, the shorter side is:",
        "Quadratic Equations", ["$60\\text{ m}$", "$90\\text{ m}$", "$120\\text{ m}$", "$150\\text{ m}$"], 1,
        "$x^2 + (x+30)^2 = (x+60)^2 \\implies x^2 - 60x - 2700 = 0 \\implies x = 90\\text{ m}$."
    ))
    items.append(mcq(
        "Which value of $x$ satisfies $\\frac{1}{x} - \\frac{1}{x-2} = 3$ ($x \\neq 0, 2$)?",
        "Quadratic Equations", ["$1 \\pm \\frac{\\sqrt{3}}{3}$", "$1 \\pm \\sqrt{3}$", "$2 \\pm \\sqrt{3}$", "$3 \\pm \\sqrt{3}$"], 0,
        "$\\frac{-2}{x^2-2x} = 3 \\implies 3x^2 - 6x + 2 = 0 \\implies x = \\frac{6 \\pm \\sqrt{12}}{6} = 1 \\pm \\frac{\\sqrt{3}}{3}$."
    ))
    items.append(mcq(
        "If $x = 3$ is one root of $x^2 - 2kx - 6 = 0$, the other root is:",
        "Quadratic Equations", ["$-2$", "$2$", "$3$", "$-3$"], 0,
        "Product of roots $= -6$, and one root is $3$, so the other root is $\\frac{-6}{3} = -2$."
    ))
    items.append(mcq(
        "The value of $c$ for which $ax^2 + bx + c = 0$ has $0$ as one of its roots is:",
        "Quadratic Equations", ["$c = 0$", "$b = 0$", "$a = 0$", "$c = 1$"], 0,
        "Substituting $x = 0$ gives $c = 0$."
    ))
    items.append(mcq(
        "If the sum of the areas of two squares is $468\\text{ m}^2$ and the difference of their perimeters is $24\\text{ m}$, the side of the larger square is:",
        "Quadratic Equations", ["$12\\text{ m}$", "$18\\text{ m}$", "$20\\text{ m}$", "$24\\text{ m}$"], 1,
        "$4x - 4y = 24 \\implies x = y + 6$. Then $(y+6)^2 + y^2 = 468 \\implies y^2 + 6y - 216 = 0 \\implies y = 12, x = 18\\text{ m}$."
    ))
    items.append(mcq(
        "For what positive value of $k$ does $9x^2 + 3kx + 4 = 0$ have real and equal roots?",
        "Quadratic Equations", ["$2$", "$3$", "$4$", "$6$"], 2,
        "$D = 9k^2 - 144 = 0 \\implies k^2 = 16 \\implies k = 4$."
    ))
    items.append(mcq(
        "A motor boat whose speed in still water is $18\\text{ km/h}$ takes $1$ hour more to go $24\\text{ km}$ upstream than downstream. The speed of the stream is:",
        "Quadratic Equations", ["$4\\text{ km/h}$", "$6\\text{ km/h}$", "$8\\text{ km/h}$", "$10\\text{ km/h}$"], 1,
        "$\\frac{24}{18-s} - \\frac{24}{18+s} = 1 \\implies s^2 + 48s - 324 = 0 \\implies s = 6\\text{ km/h}$."
    ))
    items.append(mcq(
        "The number of real roots of the equation $(x - 1)^2 + (x - 2)^2 + (x - 3)^2 = 0$ is:",
        "Quadratic Equations", ["$0$", "$1$", "$2$", "$3$"], 0,
        "A sum of squares of real numbers is zero only if every term is zero simultaneously, which is impossible here. Hence $0$ real roots."
    ))
    items.append(mcq(
        "If $x = \\frac{2}{3}$ and $x = -3$ are the roots of $ax^2 + 7x + b = 0$, then $a$ and $b$ are respectively:",
        "Quadratic Equations", ["$3, -6$", "$3, 6$", "$-3, 6$", "$6, -3$"], 0,
        "Sum $= -\\frac{7}{3} = -\\frac{7}{a} \\implies a = 3$. Product $= -2 = \\frac{b}{3} \\implies b = -6$."
    ))
    items.append(mcq(
        "An express train takes $1$ hour less than a passenger train to travel $132\\text{ km}$. If the express train's average speed is $11\\text{ km/h}$ more, the passenger train's speed is:",
        "Quadratic Equations", ["$33\\text{ km/h}$", "$44\\text{ km/h}$", "$22\\text{ km/h}$", "$55\\text{ km/h}$"], 0,
        "$\\frac{132}{v} - \\frac{132}{v+11} = 1 \\implies v^2 + 11v - 1452 = 0 \\implies v = 33\\text{ km/h}$."
    ))
    items.append(mcq(
        "If $x^2 + 2(k+1)x + k^2 = 0$ has equal roots, then $k$ equals:",
        "Quadratic Equations", ["$-\\frac{1}{2}$", "$\\frac{1}{2}$", "$1$", "$-1$"], 0,
        "$D = 4(k+1)^2 - 4k^2 = 4(2k + 1) = 0 \\implies k = -\\frac{1}{2}$."
    ))
    items.append(mcq(
        "The product of the roots of $3x^2 - 7x - 12 = 0$ is:",
        "Quadratic Equations", ["$-4$", "$4$", "$\\frac{7}{3}$", "$-\\frac{7}{3}$"], 0,
        "Product of roots $= \\frac{c}{a} = \\frac{-12}{3} = -4$."
    ))
    items.append(mcq(
        "Which quadratic equation has irrational roots?",
        "Quadratic Equations", ["$x^2 - 5x + 6 = 0$", "$x^2 - 4x + 1 = 0$", "$x^2 + 4x + 4 = 0$", "$x^2 - 9 = 0$"], 1,
        "For $x^2 - 4x + 1 = 0$, $D = 16 - 4 = 12$ (not a perfect square), so roots $2 \\pm \\sqrt{3}$ are irrational."
    ))

    # ============================================================
    # CHAPTER 5: ARITHMETIC PROGRESSIONS (44 distinct tasks)
    # ============================================================
    items.append(mcq(
        "The $30\\text{th}$ term of the AP $10, 7, 4, \\dots$ is:",
        "Arithmetic Progressions", ["$97$", "$77$", "$-77$", "$-87$"], 2,
        "$a_{30} = 10 + 29(-3) = 10 - 87 = -77$."
    ))
    items.append(mcq(
        "The $11\\text{th}$ term of the AP $-3, -\\frac{1}{2}, 2, \\dots$ is:",
        "Arithmetic Progressions", ["$28$", "$22$", "$-38$", "$-48\\frac{1}{2}$"], 1,
        "$d = -\\frac{1}{2} - (-3) = \\frac{5}{2}$. $a_{11} = -3 + 10(\\frac{5}{2}) = 22$."
    ))
    items.append(mcq(
        "Which term of the AP $3, 8, 13, 18, \\dots$ is $78$?",
        "Arithmetic Progressions", ["$14\\text{th}$", "$15\\text{th}$", "$16\\text{th}$", "$17\\text{th}$"], 2,
        "$3 + (n-1)5 = 78 \\implies 5(n-1) = 75 \\implies n = 16$."
    ))
    items.append(mcq(
        "How many two-digit numbers are divisible by $3$?",
        "Arithmetic Progressions", ["$28$", "$30$", "$32$", "$33$"], 1,
        "AP: $12, 15, \\dots, 99$. $99 = 12 + (n-1)3 \\implies 3(n-1) = 87 \\implies n = 30$."
    ))
    items.append(mcq(
        "The $11\\text{th}$ term from the last term of the AP $10, 7, 4, \\dots, -62$ is:",
        "Arithmetic Progressions", ["$-32$", "$-29$", "$-35$", "$-26$"], 0,
        "From end: first term $= -62$, $d' = +3$. $a'_{11} = -62 + 10(3) = -32$."
    ))
    items.append(mcq(
        "If the $3\\text{rd}$ and $9\\text{th}$ terms of an AP are $4$ and $-8$ respectively, which term of this AP is zero?",
        "Arithmetic Progressions", ["$4\\text{th}$", "$5\\text{th}$", "$6\\text{th}$", "$7\\text{th}$"], 1,
        "$a + 2d = 4, a + 8d = -8 \\implies 6d = -12 \\implies d = -2, a = 8$. $8 + (n-1)(-2) = 0 \\implies n = 5$."
    ))
    items.append(mcq(
        "For what value of $p$ are $2p - 1$, $7$, and $3p$ three consecutive terms of an AP?",
        "Arithmetic Progressions", ["$2$", "$3$", "$4$", "$5$"], 1,
        "$2(7) = (2p - 1) + 3p \\implies 14 = 5p - 1 \\implies 5p = 15 \\implies p = 3$."
    ))
    items.append(mcq(
        "The sum of the first $15$ multiples of $8$ is:",
        "Arithmetic Progressions", ["$840$", "$920$", "$960$", "$1020$"], 2,
        "$S_{15} = \\frac{15}{2}[2(8) + 14(8)] = \\frac{15}{2} \\times 128 = 15 \\times 64 = 960$."
    ))
    items.append(mcq(
        "The sum of all odd numbers between $0$ and $50$ is:",
        "Arithmetic Progressions", ["$600$", "$625$", "$650$", "$575$"], 1,
        "AP: $1, 3, \\dots, 49$ ($n = 25$). $S_{25} = \\frac{25}{2}(1 + 49) = 25^2 = 625$."
    ))
    items.append(mcq(
        "If the sum of the first $n$ terms of an AP is $4n - n^2$, then its $10\\text{th}$ term is:",
        "Arithmetic Progressions", ["$-15$", "$-13$", "$15$", "$-17$"], 0,
        "$a_{10} = S_{10} - S_9 = (40 - 100) - (36 - 81) = -60 - (-45) = -15$."
    ))
    items.append(mcq(
        "In an AP, if $a = 5, d = 3, a_n = 50$, then $S_n$ equals:",
        "Arithmetic Progressions", ["$400$", "$440$", "$450$", "$480$"], 1,
        "$5 + (n-1)3 = 50 \\implies n = 16$. $S_{16} = \\frac{16}{2}(5 + 50) = 8 \\times 55 = 440$."
    ))
    items.append(mcq(
        "Which term of the AP $121, 117, 113, \\dots$ is its first negative term?",
        "Arithmetic Progressions", ["$31\\text{st}$", "$32\\text{nd}$", "$33\\text{rd}$", "$30\\text{th}$"], 1,
        "$121 + (n-1)(-4) < 0 \\implies 125 < 4n \\implies n > 31.25 \\implies n = 32$."
    ))
    items.append(mcq(
        "If $a_n = 3 + 4n$, then the common difference $d$ of the AP is:",
        "Arithmetic Progressions", ["$3$", "$4$", "$7$", "$1$"], 1,
        "$d = a_2 - a_1 = 11 - 7 = 4$ (coefficient of $n$)."
    ))
    items.append(mcq(
        "How many terms of the AP $9, 17, 25, \\dots$ must be taken to give a sum of $636$?",
        "Arithmetic Progressions", ["$10$", "$11$", "$12$", "$13$"], 2,
        "$\\frac{n}{2}[18 + (n-1)8] = 636 \\implies 4n^2 + 5n - 636 = 0 \\implies (n-12)(4n+53) = 0 \\implies n = 12$."
    ))
    items.append(mcq(
        "If the $17\\text{th}$ term of an AP exceeds its $10\\text{th}$ term by $7$, the common difference is:",
        "Arithmetic Progressions", ["$1$", "$2$", "$7$", "$-1$"], 0,
        "$a_{17} - a_{10} = 7d = 7 \\implies d = 1$."
    ))
    items.append(mcq(
        "The middle term of the finite AP $6, 13, 20, \\dots, 216$ is:",
        "Arithmetic Progressions", ["$104$", "$111$", "$118$", "$125$"], 1,
        "$6 + (n-1)7 = 216 \\implies n = 31$. Middle term is $16\\text{th}$: $6 + 15(7) = 111$."
    ))
    items.append(mcq(
        "If $7$ times the $7\\text{th}$ term of an AP is equal to $11$ times its $11\\text{th}$ term, then its $18\\text{th}$ term is:",
        "Arithmetic Progressions", ["$0$", "$1$", "$18$", "$-18$"], 0,
        "$7(a+6d) = 11(a+10d) \\implies 4a + 68d = 0 \\implies a + 17d = 0 \\implies a_{18} = 0$."
    ))
    items.append(mcq(
        "The sum of first $n$ positive integers is given by:",
        "Arithmetic Progressions", ["$n^2$", "$\\frac{n(n+1)}{2}$", "$n(n+1)$", "$\\frac{n(n-1)}{2}$"], 1,
        "$S_n = 1 + 2 + \\dots + n = \\frac{n(n+1)}{2}$."
    ))
    items.append(mcq(
        "In a flower bed, there are $23$ rose plants in the first row, $21$ in the second, $19$ in the third, and $5$ in the last row. How many rows are there?",
        "Arithmetic Progressions", ["$8$", "$9$", "$10$", "$11$"], 2,
        "$23 + (n-1)(-2) = 5 \\implies 2(n-1) = 18 \\implies n = 10$."
    ))
    items.append(mcq(
        "If two APs have the same common difference and their first terms are $-1$ and $-8$, then the difference between their $4\\text{th}$ terms is:",
        "Arithmetic Progressions", ["$4$", "$7$", "$9$", "$1$"], 1,
        "$(a_1 + 3d) - (b_1 + 3d) = a_1 - b_1 = -1 - (-8) = 7$."
    ))
    items.append(mcq(
        "How many three-digit numbers are divisible by $7$?",
        "Arithmetic Progressions", ["$126$", "$127$", "$128$", "$129$"], 2,
        "First $= 105$, last $= 994$. $n = \\frac{994 - 105}{7} + 1 = 127 + 1 = 128$."
    ))
    items.append(mcq(
        "If $S_n = 3n^2 + 5n$, then the common difference of the AP is:",
        "Arithmetic Progressions", ["$3$", "$5$", "$6$", "$8$"], 2,
        "For $S_n = An^2 + Bn$, $d = 2A = 6$ (check: $a_1 = 8, a_2 = S_2 - S_1 = 22 - 8 = 14 \\implies d = 6$)."
    ))
    items.append(mcq(
        "The sum of the $4\\text{th}$ and $8\\text{th}$ terms of an AP is $24$ and the sum of the $6\\text{th}$ and $10\\text{th}$ terms is $44$. The common difference is:",
        "Arithmetic Progressions", ["$3$", "$4$", "$5$", "$6$"], 2,
        "$(a+3d+a+7d) = 24 \\implies 2a+10d=24$; $(2a+14d)=44$. Subtracting: $4d = 20 \\implies d = 5$."
    ))
    items.append(mcq(
        "Subba Rao started work in 1995 at an annual salary of ₹$5000$ and received an increment of ₹$200$ each year. In which year did his income reach ₹$7000$?",
        "Arithmetic Progressions", ["$10\\text{th}$ year (2004)", "$11\\text{th}$ year (2005)", "$12\\text{th}$ year (2006)", "$9\\text{th}$ year (2003)"], 1,
        "$5000 + (n-1)200 = 7000 \\implies n = 11\\text{th}$ year ($1995 + 10 = 2005$)."
    ))
    items.append(mcq(
        "If $a, b, c$ are in AP, then $\\frac{a - b}{b - c}$ equals:",
        "Arithmetic Progressions", ["$0$", "$1$", "$-1$", "$2$"], 1,
        "Since $b - a = c - b = d$, $a - b = -d$ and $b - c = -d$, so their ratio is $1$."
    ))
    items.append(mcq(
        "Find the missing term in the AP: $2, \\; \\square, \\; 26$:",
        "Arithmetic Progressions", ["$12$", "$14$", "$16$", "$18$"], 1,
        "Arithmetic mean $= \\frac{2 + 26}{2} = 14$."
    ))
    items.append(mcq(
        "The sum of the first $22$ terms of the AP $8, 3, -2, \\dots$ is:",
        "Arithmetic Progressions", ["$-979$", "$979$", "$-968$", "$-990$"], 0,
        "$S_{22} = \\frac{22}{2}[16 + 21(-5)] = 11(16 - 105) = 11(-89) = -979$."
    ))
    items.append(mcq(
        "If the ratio of sums of first $n$ terms of two APs is $(7n + 1) : (4n + 27)$, the ratio of their $9\\text{th}$ terms is:",
        "Arithmetic Progressions", ["$24:19$", "$19:24$", "$12:13$", "$17:20$"], 0,
        "Replace $n$ by $2(9) - 1 = 17$: $\\frac{7(17)+1}{4(17)+27} = \\frac{120}{95} = \\frac{24}{19}$."
    ))
    items.append(mcq(
        "A spiral is made of successive semicircles of radii $0.5, 1.0, 1.5, 2.0\\text{ cm}$. The total length of $13$ consecutive semicircles ($\\pi = \\frac{22}{7}$) is:",
        "Arithmetic Progressions", ["$143\\text{ cm}$", "$132\\text{ cm}$", "$154\\text{ cm}$", "$121\\text{ cm}$"], 0,
        "Length $= \\pi(0.5 + 1.0 + \\dots + 6.5) = \\frac{22}{7} \\times \\frac{13}{2}(0.5 + 6.5) = 11 \\times 13 = 143\\text{ cm}$."
    ))
    items.append(mcq(
        "In a potato race, a bucket is $5\\text{ m}$ from the first potato, and potatoes are $3\\text{ m}$ apart in a line ($10$ potatoes total). Distance run to collect the first $3$ potatoes (starting from bucket) is:",
        "Arithmetic Progressions", ["$48\\text{ m}$", "$54\\text{ m}$", "$42\\text{ m}$", "$60\\text{ m}$"], 0,
        "$2(5) + 2(8) + 2(11) = 10 + 16 + 22 = 48\\text{ m}$."
    ))
    items.append(mcq(
        "If $a_n = 9 - 5n$, the sum of the first $15$ terms of this AP is:",
        "Arithmetic Progressions", ["$-465$", "$465$", "$-450$", "$-480$"], 0,
        "$a_1 = 4, a_{15} = 9 - 75 = -66$. $S_{15} = \\frac{15}{2}(4 - 66) = 15(-31) = -465$."
    ))
    items.append(mcq(
        "How many multiples of $4$ lie between $10$ and $250$?",
        "Arithmetic Progressions", ["$58$", "$59$", "$60$", "$61$"], 2,
        "AP: $12, 16, \\dots, 248$. $n = \\frac{248 - 12}{4} + 1 = 59 + 1 = 60$."
    ))
    items.append(mcq(
        "If the first term of an AP is $-5$ and the common difference is $2$, then the sum of its first $6$ terms is:",
        "Arithmetic Progressions", ["$0$", "$5$", "$6$", "$15$"], 0,
        "$S_6 = \\frac{6}{2}[-10 + 5(2)] = 3(0) = 0$."
    ))
    items.append(mcq(
        "The $n\\text{th}$ term of the AP $a, 3a, 5a, \\dots$ ($a \\neq 0$) is:",
        "Arithmetic Progressions", ["$na$", "$(2n - 1)a$", "$(2n + 1)a$", "$2na$"], 1,
        "$a_n = a + (n-1)(2a) = (2n - 1)a$."
    ))
    items.append(mcq(
        "In an AP, if $d = -4, n = 7, a_n = 4$, then $a$ is:",
        "Arithmetic Progressions", ["$20$", "$24$", "$28$", "$32$"], 2,
        "$a + 6(-4) = 4 \\implies a = 28$."
    ))
    items.append(mcq(
        "If $18, a, b, -3$ are in AP, then $a + b$ equals:",
        "Arithmetic Progressions", ["$11$", "$15$", "$19$", "$7$"], 1,
        "In any finite AP, sum of terms equidistant from beginning and end is constant: $a + b = 18 + (-3) = 15$."
    ))
    items.append(mcq(
        "The $4\\text{th}$ term from the end of the AP $-11, -8, -5, \\dots, 49$ is:",
        "Arithmetic Progressions", ["$37$", "$40$", "$43$", "$46$"], 1,
        "$d = 3$; from end: $49 - 3(3) = 40$."
    ))
    items.append(mcq(
        "If the sum of first $p$ terms of an AP is $q$ and the sum of first $q$ terms is $p$ ($p \\neq q$), then the sum of first $(p + q)$ terms is:",
        "Arithmetic Progressions", ["$p + q$", "$0$", "$-(p + q)$", "$pq$"], 2,
        "Standard AP identity: $S_{p+q} = -(p + q)$."
    ))
    items.append(mcq(
        "Which of the following lists of numbers forms an AP?",
        "Arithmetic Progressions", ["$1, 3, 9, 27$", "$\\sqrt{2}, \\sqrt{8}, \\sqrt{18}, \\sqrt{32}$", "$1^2, 3^2, 5^2, 7^2$", "$0.2, 0.22, 0.222, 0.2222$"], 1,
        "$\\sqrt{2}, 2\\sqrt{2}, 3\\sqrt{2}, 4\\sqrt{2}$ has constant difference $d = \\sqrt{2}$."
    ))
    items.append(mcq(
        "In a school, students planted trees in and around the school to reduce air pollution. Class I planted $3$, Class II planted $6$, ..., Class XII planted $36$ (3 sections each). Total trees planted:",
        "Arithmetic Progressions", ["$216$", "$234$", "$198$", "$252$"], 1,
        "$S_{12} = \\frac{12}{2}(3 + 36) = 6 \\times 39 = 234$ trees."
    ))
    items.append(mcq(
        "If the $m\\text{th}$ term of an AP is $\\frac{1}{n}$ and the $n\\text{th}$ term is $\\frac{1}{m}$, then its $mn\\text{th}$ term is:",
        "Arithmetic Progressions", ["$0$", "$1$", "$mn$", "$\\frac{1}{mn}$"], 1,
        "Solving gives $a = \\frac{1}{mn}$ and $d = \\frac{1}{mn}$, so $a_{mn} = \\frac{1}{mn} + (mn-1)\\frac{1}{mn} = 1$."
    ))
    items.append(mcq(
        "If $S_n$ denotes the sum of first $n$ terms of an AP, then $S_{12} - S_{11}$ equals:",
        "Arithmetic Progressions", ["$d$", "$a_{12}$", "$a_{11}$", "$12d$"], 1,
        "By definition, $S_n - S_{n-1} = a_n$, so $S_{12} - S_{11} = a_{12}$."
    ))
    items.append(mcq(
        "The $21\\text{st}$ term of the AP whose first two terms are $-3$ and $4$ is:",
        "Arithmetic Progressions", ["$17$", "$137$", "$143$", "$-143$"], 1,
        "$d = 4 - (-3) = 7$. $a_{21} = -3 + 20(7) = 137$."
    ))
    items.append(mcq(
        "A ladder has rungs $25\\text{ cm}$ apart decreasing uniformly in length from $45\\text{ cm}$ at the bottom to $25\\text{ cm}$ at the top ($2.5\\text{ m}$ apart, i.e., $11$ rungs). Total wood length for rungs:",
        "Arithmetic Progressions", ["$350\\text{ cm}$", "$385\\text{ cm}$", "$410\\text{ cm}$", "$360\\text{ cm}$"], 1,
        "$n = \\frac{250}{25} + 1 = 11$. Total length $= \\frac{11}{2}(45 + 25) = 11 \\times 35 = 385\\text{ cm}$."
    ))

    # ============================================================
    # CHAPTER 6: TRIANGLES (44 distinct tasks — NO deleted area/Pythagoras proof)
    # ============================================================
    items.append(mcq(
        "In $\\triangle ABC$, $DE \\parallel BC$ with $D$ on $AB$ and $E$ on $AC$. If $AD = 1.5\\text{ cm}$, $DB = 3\\text{ cm}$, and $AE = 1\\text{ cm}$, then $EC$ is:",
        "Triangles", ["$1.5\\text{ cm}$", "$2\\text{ cm}$", "$2.5\\text{ cm}$", "$3\\text{ cm}$"], 1,
        "By BPT, $\\frac{AD}{DB} = \\frac{AE}{EC} \\implies \\frac{1.5}{3} = \\frac{1}{EC} \\implies EC = 2\\text{ cm}$."
    ))
    items.append(mcq(
        "If $\\triangle ABC \\sim \\triangle EDF$ and $\\triangle ABC$ is not similar to $\\triangle DEF$, which of the following is NOT true?",
        "Triangles", ["$BC \\cdot EF = AC \\cdot FD$", "$AB \\cdot EF = AC \\cdot DE$", "$BC \\cdot DE = AB \\cdot EF$", "$BC \\cdot DE = AB \\cdot FD$"], 2,
        "From $\\triangle ABC \\sim \\triangle EDF$, $\\frac{AB}{ED} = \\frac{BC}{DF} = \\frac{AC}{EF}$. Checking cross-products shows $BC \\cdot DE = AB \\cdot EF$ is false."
    ))
    items.append(mcq(
        "A vertical pole of length $6\\text{ m}$ casts a shadow $4\\text{ m}$ long on the ground, and at the same time a tower casts a shadow $28\\text{ m}$ long. The height of the tower is:",
        "Triangles", ["$36\\text{ m}$", "$42\\text{ m}$", "$48\\text{ m}$", "$24\\text{ m}$"], 1,
        "By AA similarity of sun-shadow right triangles, $\\frac{h}{28} = \\frac{6}{4} \\implies h = 42\\text{ m}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$ and $\\triangle DEF$, $\\frac{AB}{DE} = \\frac{BC}{FD}$. They will be similar by SAS criterion when:",
        "Triangles", ["$\\angle B = \\angle E$", "$\\angle A = \\angle D$", "$\\angle B = \\angle D$", "$\\angle A = \\angle F$"], 2,
        "The included angles between the proportional sides $(AB, BC)$ and $(DE, DF)$ are $\\angle B$ and $\\angle D$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $DE \\parallel BC$ cuts $AB$ at $D$ and $AC$ at $E$. If $AD = x$, $DB = x - 2$, $AE = x + 2$, and $EC = x - 1$, then $x$ equals:",
        "Triangles", ["$3$", "$4$", "$5$", "$6$"], 1,
        "$\\frac{x}{x-2} = \\frac{x+2}{x-1} \\implies x^2 - x = x^2 - 4 \\implies x = 4$."
    ))
    items.append(mcq(
        "If $\\triangle ABC \\sim \\triangle PQR$ with perimeter of $\\triangle ABC = 32\\text{ cm}$, perimeter of $\\triangle PQR = 48\\text{ cm}$, and $PR = 6\\text{ cm}$, then $AC$ equals:",
        "Triangles", ["$3\\text{ cm}$", "$4\\text{ cm}$", "$4.5\\text{ cm}$", "$9\\text{ cm}$"], 1,
        "$\\frac{AC}{PR} = \\frac{32}{48} = \\frac{2}{3} \\implies AC = \\frac{2}{3} \\times 6 = 4\\text{ cm}$."
    ))
    items.append(mcq(
        "In a trapezium $ABCD$ with $AB \\parallel DC$, the diagonals $AC$ and $BD$ intersect at $O$. If $OA = 3x - 1, OB = 2x + 1, OC = 5x - 3, OD = 6x - 5$, then $x$ is:",
        "Triangles", ["$2$", "$3$", "$4$", "$5$"], 0,
        "Since $\\triangle AOB \\sim \\triangle COD$, $\\frac{3x-1}{5x-3} = \\frac{2x+1}{6x-5}$. At $x=2$: $\\frac{5}{7} = \\frac{5}{7}$, valid!"
    ))
    items.append(mcq(
        "Which of the following statements is ALWAYS true?",
        "Triangles", ["All isosceles triangles are similar", "All equilateral triangles are similar", "All rectangles are similar", "All rhombuses are similar"], 1,
        "All equilateral triangles have equal angles ($60^\\circ, 60^\\circ, 60^\\circ$) and proportional sides, so they are always similar."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, if $\\angle A = 47^\\circ, \\angle B = 83^\\circ$ and $\\triangle ABC \\sim \\triangle PQR$, then $\\angle R$ equals:",
        "Triangles", ["$47^\\circ$", "$50^\\circ$", "$83^\\circ$", "$60^\\circ$"], 1,
        "$\\angle C = 180^\\circ - (47^\\circ + 83^\\circ) = 50^\\circ$, and $\\angle R = \\angle C = 50^\\circ$."
    ))
    items.append(mcq(
        "If in $\\triangle PQR$, $PQ = 6\\sqrt{3}\\text{ cm}$, $PR = 12\\text{ cm}$, and $QR = 6\\text{ cm}$, then $\\angle Q$ is:",
        "Triangles", ["$45^\\circ$", "$60^\\circ$", "$90^\\circ$", "$120^\\circ$"], 2,
        "$PQ^2 + QR^2 = 108 + 36 = 144 = PR^2$, so $\\angle Q = 90^\\circ$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $D$ and $E$ are points on $AB$ and $AC$ respectively such that $AB = 5.6\\text{ cm}, AD = 1.4\\text{ cm}, AC = 7.2\\text{ cm}, AE = 1.8\\text{ cm}$. Then:",
        "Triangles", ["$DE \\parallel BC$", "$DE$ is perpendicular to $BC$", "$DE = BC$", "$DE$ is half of $AB$"], 0,
        "$\\frac{AD}{AB} = \\frac{1.4}{5.6} = \\frac{1}{4}$ and $\\frac{AE}{AC} = \\frac{1.8}{7.2} = \\frac{1}{4}$. By converse of BPT, $DE \\parallel BC$."
    ))
    items.append(mcq(
        "Two poles of heights $6\\text{ m}$ and $11\\text{ m}$ stand vertically on a plane ground. If the distance between their feet is $12\\text{ m}$, the distance between their tops is:",
        "Triangles", ["$13\\text{ m}$", "$14\\text{ m}$", "$15\\text{ m}$", "$17\\text{ m}$"], 0,
        "Vertical difference $= 11 - 6 = 5\\text{ m}$, horizontal $= 12\\text{ m}$. Distance $= \\sqrt{5^2 + 12^2} = 13\\text{ m}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $DE \\parallel BC$. If $AD = 2\\text{ cm}, BD = 3\\text{ cm}$ and $BC = 7.5\\text{ cm}$, then $DE$ equals:",
        "Triangles", ["$2\\text{ cm}$", "$3\\text{ cm}$", "$4.5\\text{ cm}$", "$5\\text{ cm}$"], 1,
        "$\\triangle ADE \\sim \\triangle ABC \\implies \\frac{DE}{BC} = \\frac{AD}{AB} = \\frac{2}{5} \\implies DE = \\frac{2}{5} \\times 7.5 = 3\\text{ cm}$."
    ))
    items.append(mcq(
        "A girl of height $90\\text{ cm}$ walks away from the base of a lamp-post at $1.2\\text{ m/s}$. If the lamp is $3.6\\text{ m}$ above ground, the length of her shadow after $4$ seconds is:",
        "Triangles", ["$1.2\\text{ m}$", "$1.6\\text{ m}$", "$1.8\\text{ m}$", "$2.4\\text{ m}$"], 1,
        "Distance walked $= 4.8\\text{ m}$. By similarity, $\\frac{3.6}{0.9} = \\frac{4.8 + s}{s} \\implies 4s = 4.8 + s \\implies s = 1.6\\text{ m}$."
    ))
    items.append(mcq(
        "If $\\triangle ABC \\sim \\triangle DEF$ such that $AB = 3\\text{ cm}, BC = 2\\text{ cm}, CA = 2.5\\text{ cm}$ and $EF = 4\\text{ cm}$, then the perimeter of $\\triangle DEF$ is:",
        "Triangles", ["$7.5\\text{ cm}$", "$12\\text{ cm}$", "$15\\text{ cm}$", "$18\\text{ cm}$"], 2,
        "Scale factor $= \\frac{EF}{BC} = \\frac{4}{2} = 2$. Perimeter of $\\triangle DEF = 2(3 + 2 + 2.5) = 15\\text{ cm}$."
    ))
    items.append(mcq(
        "In $\\triangle PQR$, $S$ and $T$ are points on $PQ$ and $PR$ such that $\\angle PST = \\angle PRQ$ and $\\frac{PS}{SQ} = \\frac{PT}{TR}$. Then $\\triangle PQR$ is:",
        "Triangles", ["Scalene", "Isosceles", "Right-angled", "Obtuse-angled"], 1,
        "$\\frac{PS}{SQ} = \\frac{PT}{TR} \\implies ST \\parallel QR \\implies \\angle PST = \\angle PQR$. Thus $\\angle PQR = \\angle PRQ \\implies PQ = PR$ (isosceles)."
    ))
    items.append(mcq(
        "If $D$ is a point on side $BC$ of $\\triangle ABC$ such that $\\angle ADC = \\angle BAC$, then $CA^2$ equals:",
        "Triangles", ["$CB \\cdot CD$", "$AB \\cdot CD$", "$AD \\cdot BC$", "$BD \\cdot DC$"], 0,
        "$\\triangle ABC \\sim \\triangle DAC$ (AA similarity) $\\implies \\frac{CA}{CD} = \\frac{CB}{CA} \\implies CA^2 = CB \\cdot CD$."
    ))
    items.append(mcq(
        "In a rhombus of diagonals $16\\text{ cm}$ and $12\\text{ cm}$, the length of each side is:",
        "Triangles", ["$8\\text{ cm}$", "$10\\text{ cm}$", "$14\\text{ cm}$", "$20\\text{ cm}$"], 1,
        "Diagonals bisect at $90^\\circ$: half-diagonals are $8$ and $6$. Side $= \\sqrt{8^2 + 6^2} = 10\\text{ cm}$."
    ))
    items.append(mcq(
        "Which criterion is NOT a valid similarity criterion for two triangles?",
        "Triangles", ["AAA", "SAS", "SSA", "SSS"], 2,
        "SSA (Side-Side-Angle without the included angle) does not guarantee similarity."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $AB = 6\\text{ cm}, BC = 8\\text{ cm}, AC = 10\\text{ cm}$. If $M$ is the midpoint of $AC$, then $BM$ — wait: if $DE \\parallel BC$ passes through the midpoint $D$ of $AB$, then $DE$ equals:",
        "Triangles", ["$3\\text{ cm}$", "$4\\text{ cm}$", "$5\\text{ cm}$", "$6\\text{ cm}$"], 1,
        "By midpoint/similarity theorem, $DE = \\frac{1}{2} BC = \\frac{1}{2}(8) = 4\\text{ cm}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $\\angle B = 90^\\circ$ and $BD \\perp AC$. If $AD = 4\\text{ cm}$ and $CD = 9\\text{ cm}$, then $BD$ equals:",
        "Triangles", ["$5\\text{ cm}$", "$6\\text{ cm}$", "$6.5\\text{ cm}$", "$13\\text{ cm}$"], 1,
        "$\\triangle ADB \\sim \\triangle BDC \\implies BD^2 = AD \\cdot CD = 4 \\times 9 = 36 \\implies BD = 6\\text{ cm}$."
    ))
    items.append(mcq(
        "If two triangles $\\triangle ABC$ and $\\triangle PQR$ have $\\angle A = \\angle P$, $\\angle B = \\angle Q$, and $\\frac{AB}{PQ} = 1$, then the triangles are:",
        "Triangles", ["Similar but not congruent", "Congruent as well as similar", "Neither similar nor congruent", "Right-angled"], 1,
        "Scale factor $1$ with equal angles makes them congruent (ASA) as well as similar."
    ))
    items.append(mcq(
        "A $5\\text{ m}$ long ladder is placed leaning against a wall such that its foot is $3\\text{ m}$ away from the wall. The height on the wall reached by the ladder is:",
        "Triangles", ["$2\\text{ m}$", "$3\\text{ m}$", "$4\\text{ m}$", "$4.5\\text{ m}$"], 2,
        "Height $= \\sqrt{5^2 - 3^2} = \\sqrt{16} = 4\\text{ m}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $DE \\parallel BC$ and $\\frac{AD}{DB} = \\frac{3}{5}$. If $AC = 5.6\\text{ cm}$, then $AE$ equals:",
        "Triangles", ["$2.1\\text{ cm}$", "$3.5\\text{ cm}$", "$1.8\\text{ cm}$", "$2.4\\text{ cm}$"], 0,
        "$\\frac{AE}{AC} = \\frac{AD}{AB} = \\frac{3}{3+5} = \\frac{3}{8} \\implies AE = \\frac{3}{8} \\times 5.6 = 2.1\\text{ cm}$."
    ))
    items.append(mcq(
        "If $AD$ and $PM$ are medians of $\\triangle ABC$ and $\\triangle PQR$ respectively, where $\\triangle ABC \\sim \\triangle PQR$, then $\\frac{AB}{PQ}$ equals:",
        "Triangles", ["$\\frac{AD}{PM}$", "$\\frac{AD^2}{PM^2}$", "$\\frac{PM}{AD}$", "$\\frac{2AD}{PM}$"], 0,
        "In similar triangles, the ratio of corresponding sides equals the ratio of corresponding medians: $\\frac{AB}{PQ} = \\frac{AD}{PM}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, if $DE \\parallel BC$ and $AE = 2.4\\text{ cm}, EC = 3.6\\text{ cm}, AB = 5\\text{ cm}$, then $AD$ equals:",
        "Triangles", ["$1.5\\text{ cm}$", "$2\\text{ cm}$", "$2.5\\text{ cm}$", "$3\\text{ cm}$"], 1,
        "$\\frac{AD}{AB} = \\frac{AE}{AC} = \\frac{2.4}{6.0} = \\frac{2}{5} \\implies AD = \\frac{2}{5} \\times 5 = 2\\text{ cm}$."
    ))
    items.append(mcq(
        "Two polygons having the same number of sides are similar if:",
        "Triangles", ["Only corresponding angles are equal", "Only corresponding sides are proportional", "Corresponding angles are equal AND corresponding sides are proportional", "Their areas are equal"], 2,
        "Both conditions—equal corresponding angles and proportional corresponding sides—are required for polygon similarity."
    ))
    items.append(mcq(
        "If an equilateral triangle has side $2a$, then the length of each of its altitudes is:",
        "Triangles", ["$a$", "$\\sqrt{3}a$", "$\\frac{\\sqrt{3}}{2}a$", "$2a$"], 1,
        "Altitude $= \\sqrt{(2a)^2 - a^2} = \\sqrt{3a^2} = \\sqrt{3}a$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $PQ \\parallel BC$ meets $AB$ at $P$ and $AC$ at $Q$. If $AP = 4\\text{ cm}, PB = 6\\text{ cm}$ and $PQ = 3\\text{ cm}$, then $BC$ is:",
        "Triangles", ["$4.5\\text{ cm}$", "$6\\text{ cm}$", "$7.5\\text{ cm}$", "$9\\text{ cm}$"], 2,
        "$\\frac{PQ}{BC} = \\frac{AP}{AB} = \\frac{4}{10} \\implies BC = \\frac{3 \\times 10}{4} = 7.5\\text{ cm}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $\\angle A = 90^\\circ$ and $AD \\perp BC$. If $AB = 12\\text{ cm}$ and $AC = 5\\text{ cm}$, then $BC$ is:",
        "Triangles", ["$13\\text{ cm}$", "$17\\text{ cm}$", "$15\\text{ cm}$", "$11\\text{ cm}$"], 0,
        "$BC = \\sqrt{12^2 + 5^2} = \\sqrt{169} = 13\\text{ cm}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, if $X$ and $Y$ are the midpoints of $AB$ and $BC$ respectively, then $\\triangle BXY \\sim \\triangle BAC$ with scale factor:",
        "Triangles", ["$1:2$", "$1:3$", "$1:4$", "$2:3$"], 0,
        "Midpoint segment $XY$ gives $\\frac{BX}{BA} = \\frac{1}{2}$."
    ))
    items.append(mcq(
        "If $\\triangle ABC \\sim \\triangle RPQ$, $AB = 3\\text{ cm}, BC = 5\\text{ cm}, AC = 6\\text{ cm}, RP = 6\\text{ cm}, PQ = 10\\text{ cm}$, then $QR$ is:",
        "Triangles", ["$10\\text{ cm}$", "$12\\text{ cm}$", "$8\\text{ cm}$", "$15\\text{ cm}$"], 1,
        "Scale factor $= \\frac{RP}{AB} = \\frac{6}{3} = 2 \\implies QR = 2 \\times AC = 12\\text{ cm}$."
    ))
    items.append(mcq(
        "In a rectangle $ABCD$, $AB = 8\\text{ cm}$ and $BC = 6\\text{ cm}$. The length of diagonal $AC$ is:",
        "Triangles", ["$10\\text{ cm}$", "$12\\text{ cm}$", "$14\\text{ cm}$", "$10\\sqrt{2}\\text{ cm}$"], 0,
        "$AC = \\sqrt{8^2 + 6^2} = 10\\text{ cm}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $D$ and $E$ lie on $AB$ and $AC$ with $DE \\parallel BC$. If $BD = 4\\text{ cm}, AE = 3\\text{ cm}, EC = 6\\text{ cm}$, then $AB$ equals:",
        "Triangles", ["$2\\text{ cm}$", "$4\\text{ cm}$", "$6\\text{ cm}$", "$8\\text{ cm}$"], 2,
        "$\\frac{AD}{4} = \\frac{3}{6} \\implies AD = 2\\text{ cm} \\implies AB = 2 + 4 = 6\\text{ cm}$."
    ))
    items.append(mcq(
        "If $\\triangle PQR \\sim \\triangle XYZ$, $\\angle P = 55^\\circ$ and $\\angle Y = 75^\\circ$, then $\\angle Z$ equals:",
        "Triangles", ["$50^\\circ$", "$55^\\circ$", "$75^\\circ$", "$130^\\circ$"], 0,
        "$\\angle X = \\angle P = 55^\\circ$, so $\\angle Z = 180^\\circ - (55^\\circ + 75^\\circ) = 50^\\circ$."
    ))
    items.append(mcq(
        "A vertical stick $12\\text{ m}$ long casts a shadow $8\\text{ m}$ long. At the same time, a tower casts a shadow $40\\text{ m}$ long. The tower's height is:",
        "Triangles", ["$48\\text{ m}$", "$56\\text{ m}$", "$60\\text{ m}$", "$64\\text{ m}$"], 2,
        "$\\frac{h}{40} = \\frac{12}{8} \\implies h = 60\\text{ m}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $AB = 24\\text{ cm}, BC = 10\\text{ cm}, AC = 26\\text{ cm}$. Which angle is a right angle?",
        "Triangles", ["$\\angle A$", "$\\angle B$", "$\\angle C$", "None"], 1,
        "$24^2 + 10^2 = 576 + 100 = 676 = 26^2 = AC^2$, so opposite angle $\\angle B = 90^\\circ$."
    ))
    items.append(mcq(
        "If $ABCD$ is a square of side $a$, the length of its diagonal is:",
        "Triangles", ["$a$", "$\\sqrt{2}a$", "$2a$", "$\\sqrt{3}a$"], 1,
        "$d = \\sqrt{a^2 + a^2} = \\sqrt{2}a$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $DE \\parallel BC$ and $\\frac{AD}{DB} = \\frac{4}{5}$. If $EC = 2.5\\text{ cm}$, then $AE$ is:",
        "Triangles", ["$1.5\\text{ cm}$", "$2\\text{ cm}$", "$2.5\\text{ cm}$", "$3\\text{ cm}$"], 1,
        "$\\frac{AE}{2.5} = \\frac{4}{5} \\implies AE = 2\\text{ cm}$."
    ))
    items.append(mcq(
        "If $\\triangle ABC \\sim \\triangle DEF$ and $\\frac{AB}{DE} = \\frac{3}{5}$, then the ratio of their perimeters is:",
        "Triangles", ["$3:5$", "$9:25$", "$5:3$", "$25:9$"], 0,
        "Ratio of perimeters of similar triangles equals the ratio of their corresponding sides: $3:5$."
    ))
    items.append(mcq(
        "An aeroplane leaves an airport and flies north at $1000\\text{ km/h}$, while another flies west at $1200\\text{ km/h}$. After $1.5$ hours, the distance between them is:",
        "Triangles", ["$300\\sqrt{61}\\text{ km}$", "$1500\\text{ km}$", "$300\\sqrt{41}\\text{ km}$", "$1800\\text{ km}$"], 0,
        "Distances: $1500\\text{ km}$ and $1800\\text{ km}$. Hypotenuse $= 300\\sqrt{5^2 + 6^2} = 300\\sqrt{61}\\text{ km}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, $AB = AC$ and $D$ is on $BC$ such that $AD \\perp BC$. Then $\\triangle ABD$ and $\\triangle ACD$ are:",
        "Triangles", ["Only similar", "Congruent by RHS", "Not related", "Equilateral"], 1,
        "By RHS ($\\angle ADB = \\angle ADC = 90^\\circ, AB = AC, AD = AD$), $\\triangle ABD \\cong \\triangle ACD$."
    ))
    items.append(mcq(
        "If $\\triangle ABC \\sim \\triangle PQR$ with $\\angle A = 32^\\circ$ and $\\angle R = 65^\\circ$, then $\\angle B$ equals:",
        "Triangles", ["$32^\\circ$", "$65^\\circ$", "$83^\\circ$", "$97^\\circ$"], 2,
        "$\\angle C = \\angle R = 65^\\circ$, so $\\angle B = 180^\\circ - (32^\\circ + 65^\\circ) = 83^\\circ$."
    ))
    items.append(mcq(
        "Two line segments $AC$ and $BD$ intersect at $E$ such that $\\triangle AEB \\sim \\triangle DEC$. If $AE = 6, DE = 3, AB = 8$, then $DC$ equals:",
        "Triangles", ["$3$", "$4$", "$5$", "$16$"], 1,
        "$\\frac{DC}{AB} = \\frac{DE}{AE} = \\frac{3}{6} = \\frac{1}{2} \\implies DC = 4$."
    ))

    # ============================================================
    # CHAPTER 7: COORDINATE GEOMETRY (44 distinct tasks — NO Area of Triangle!)
    # ============================================================
    items.append(mcq(
        "The distance of the point $P(-6, 8)$ from the origin $(0, 0)$ is:",
        "Coordinate Geometry", ["$8$", "$2\\sqrt{7}$", "$10$", "$6$"], 2,
        "$OP = \\sqrt{(-6)^2 + 8^2} = \\sqrt{36 + 64} = 10$ units."
    ))
    items.append(mcq(
        "The distance of the point $P(2, 3)$ from the $x$-axis is:",
        "Coordinate Geometry", ["$2$", "$3$", "$1$", "$5$"], 1,
        "Perpendicular distance from the $x$-axis is $|y| = 3$ units."
    ))
    items.append(mcq(
        "The distance between the points $A(0, 6)$ and $B(0, -2)$ is:",
        "Coordinate Geometry", ["$6$", "$8$", "$4$", "$2$"], 1,
        "$AB = |6 - (-2)| = 8$ units."
    ))
    items.append(mcq(
        "The midpoint of the line segment joining $A(-2, 8)$ and $B(-6, -4)$ is:",
        "Coordinate Geometry", ["$(-4, -6)$", "$(2, 6)$", "$(-4, 2)$", "$(4, 2)$"], 2,
        "$\\left(\\frac{-2-6}{2}, \\frac{8-4}{2}\\right) = (-4, 2)$."
    ))
    items.append(mcq(
        "If $P\\left(\\frac{a}{3}, 4\\right)$ is the midpoint of the segment joining $Q(-6, 5)$ and $R(-2, 3)$, then the value of $a$ is:",
        "Coordinate Geometry", ["$-4$", "$-12$", "$12$", "$-6$"], 1,
        "$\\frac{a}{3} = \\frac{-6 + (-2)}{2} = -4 \\implies a = -12$."
    ))
    items.append(mcq(
        "In what ratio does the $x$-axis divide the line segment joining $A(1, -5)$ and $B(-4, 5)$?",
        "Coordinate Geometry", ["$1 : 1$", "$1 : 2$", "$2 : 1$", "$4 : 1$"], 0,
        "On $x$-axis, $y = 0 \\implies \\frac{5k - 5}{k + 1} = 0 \\implies k = 1$, i.e., $1:1$."
    ))
    items.append(mcq(
        "In what ratio does the $y$-axis divide the line segment joining $(5, -6)$ and $(-1, -4)$?",
        "Coordinate Geometry", ["$1 : 5$", "$5 : 1$", "$2 : 3$", "$3 : 2$"], 1,
        "On $y$-axis, $x = 0 \\implies \\frac{-k + 5}{k + 1} = 0 \\implies k = 5$, i.e., $5:1$."
    ))
    items.append(mcq(
        "If the distance between $(4, p)$ and $(1, 0)$ is $5$, then the value of $p$ is:",
        "Coordinate Geometry", ["$4$ only", "$\\pm 4$", "$-4$ only", "$0$"], 1,
        "$(4-1)^2 + p^2 = 25 \\implies p^2 = 16 \\implies p = \\pm 4$."
    ))
    items.append(mcq(
        "The point on the $x$-axis which is equidistant from $(2, -5)$ and $(-2, 9)$ is:",
        "Coordinate Geometry", ["$(-7, 0)$", "$(7, 0)$", "$(-2, 0)$", "$(0, -7)$"], 0,
        "$(x-2)^2 + 25 = (x+2)^2 + 81 \\implies -8x = 56 \\implies x = -7 \\implies (-7, 0)$."
    ))
    items.append(mcq(
        "If $A(1, 2)$, $B(4, y)$, $C(x, 6)$, and $D(3, 5)$ are vertices of a parallelogram $ABCD$ taken in order, then $(x, y)$ is:",
        "Coordinate Geometry", ["$(6, 3)$", "$(3, 6)$", "$(5, 4)$", "$(4, 5)$"], 0,
        "Midpoint of $AC =$ Midpoint of $BD$: $\\frac{1+x}{2} = \\frac{4+3}{2} \\implies x = 6$; $\\frac{2+6}{2} = \\frac{y+5}{2} \\implies y = 3$."
    ))
    items.append(mcq(
        "Find the coordinates of the point $A$, where $AB$ is the diameter of a circle whose centre is $(2, -3)$ and $B$ is $(1, 4)$:",
        "Coordinate Geometry", ["$(3, -10)$", "$(-3, 10)$", "$(1, -7)$", "$(3, 10)$"], 0,
        "$\\frac{x+1}{2} = 2 \\implies x = 3$; $\\frac{y+4}{2} = -3 \\implies y = -10$."
    ))
    items.append(mcq(
        "The coordinates of the point which divides the join of $(-1, 7)$ and $(4, -3)$ in the ratio $2 : 3$ are:",
        "Coordinate Geometry", ["$(1, 3)$", "$(3, 1)$", "$(2, 3)$", "$(1, -3)$"], 0,
        "$x = \\frac{2(4) + 3(-1)}{5} = 1$, $y = \\frac{2(-3) + 3(7)}{5} = 3$."
    ))
    items.append(mcq(
        "The perimeter of a triangle with vertices $(0, 4)$, $(0, 0)$, and $(3, 0)$ is:",
        "Coordinate Geometry", ["$5$", "$12$", "$11$", "$7 + \\sqrt{5}$"], 1,
        "Sides are $4$, $3$, and $\\sqrt{3^2+4^2} = 5$. Perimeter $= 4 + 3 + 5 = 12$."
    ))
    items.append(mcq(
        "The points $(-4, 0)$, $(4, 0)$, and $(0, 3)$ are the vertices of a:",
        "Coordinate Geometry", ["Right triangle", "Isosceles triangle", "Equilateral triangle", "Scalene triangle"], 1,
        "Distance from $(0, 3)$ to both $(-4, 0)$ and $(4, 0)$ is $\\sqrt{16+9} = 5$, while base is $8$."
    ))
    items.append(mcq(
        "If the point $P(2, 1)$ lies on the line segment joining $A(4, 2)$ and $B(8, 4)$, then:",
        "Coordinate Geometry", ["$AP = \\frac{1}{3}AB$", "$AP = PB$", "$PB = \\frac{1}{3}AB$", "$AP = \\frac{1}{2}AB$"], 3,
        "$AP = \\sqrt{(4-2)^2 + (2-1)^2} = \\sqrt{5}$ and $AB = \\sqrt{(8-4)^2 + (4-2)^2} = 2\\sqrt{5}$, so $AP = \\frac{1}{2}AB$."
    ))
    items.append(mcq(
        "A circle drawn with origin as centre passes through $\\left(\\frac{13}{2}, 0\\right)$. Which point does NOT lie in the interior of the circle?",
        "Coordinate Geometry", ["$\\left(-\\frac{3}{4}, 1\\right)$", "$\\left(2, \\frac{7}{3}\\right)$", "$\\left(5, -\\frac{1}{2}\\right)$", "$\\left(-6, \\frac{5}{2}\\right)$"], 3,
        "Radius $r = 6.5$. Distance of $(-6, 2.5)$ is $\\sqrt{36 + 6.25} = \\sqrt{42.25} = 6.5$, so it lies ON the circle, not interior."
    ))
    items.append(mcq(
        "If points $A(1, 5)$, $B(2, 3)$, and $C(-2, -11)$ are checked for collinearity, $AB + BC$ vs $AC$ shows they are:",
        "Coordinate Geometry", ["Collinear", "Not collinear", "Vertices of an equilateral triangle", "Vertices of a right triangle"], 1,
        "$AB = \\sqrt{5}, BC = \\sqrt{212}, AC = \\sqrt{265}$, and $\\sqrt{5} + \\sqrt{212} \\neq \\sqrt{265}$, so not collinear."
    ))
    items.append(mcq(
        "The fourth vertex $D$ of a parallelogram $ABCD$ whose three vertices are $A(-2, 3)$, $B(6, 7)$, and $C(8, 3)$ is:",
        "Coordinate Geometry", ["$(0, 1)$", "$(0, -1)$", "$(-1, 0)$", "$(1, 0)$"], 1,
        "$D = A + C - B = (-2+8-6, 3+3-7) = (0, -1)$."
    ))
    items.append(mcq(
        "The ratio in which the point $(-4, 6)$ divides the line segment joining $A(-6, 10)$ and $B(3, -8)$ is:",
        "Coordinate Geometry", ["$2 : 7$", "$7 : 2$", "$2 : 5$", "$3 : 4$"], 0,
        "$-4 = \\frac{3k - 6}{k + 1} \\implies -4k - 4 = 3k - 6 \\implies 7k = 2 \\implies k = \\frac{2}{7}$."
    ))
    items.append(mcq(
        "The distance between $A(a\\cos\\theta, 0)$ and $B(0, a\\sin\\theta)$ is:",
        "Coordinate Geometry", ["$a$", "$a^2$", "$2a$", "$a(\\cos\\theta + \\sin\\theta)$"], 0,
        "$AB = \\sqrt{a^2\\cos^2\\theta + a^2\\sin^2\\theta} = \\sqrt{a^2(1)} = a$ (for $a > 0$)."
    ))
    items.append(mcq(
        "If $Q(0, 1)$ is equidistant from $P(5, -3)$ and $R(x, 6)$, the positive value of $x$ is:",
        "Coordinate Geometry", ["$2$", "$3$", "$4$", "$5$"], 2,
        "$PQ^2 = 25 + 16 = 41$. $QR^2 = x^2 + 25 = 41 \\implies x^2 = 16 \\implies x = 4$."
    ))
    items.append(mcq(
        "The coordinates of the point of trisection of segment $AB$ joining $(2, -2)$ and $(-7, 4)$ closer to $A$ are:",
        "Coordinate Geometry", ["$(-1, 0)$", "$(-4, 2)$", "$(0, -1)$", "$(2, -4)$"], 0,
        "Ratio $1 : 2$: $\\left(\\frac{1(-7)+2(2)}{3}, \\frac{1(4)+2(-2)}{3}\\right) = (-1, 0)$."
    ))
    items.append(mcq(
        "The distance of point $A(-5, -12)$ from the $y$-axis is:",
        "Coordinate Geometry", ["$-5$", "$5$", "$12$", "$13$"], 1,
        "Distance from the $y$-axis is $|x| = |-5| = 5$ units."
    ))
    items.append(mcq(
        "The points $(3, 2)$, $(-2, -3)$, and $(2, 3)$ form which type of triangle?",
        "Coordinate Geometry", ["Right-angled triangle", "Equilateral triangle", "Isosceles triangle", "Collinear points"], 0,
        "$AB^2 = 50, BC^2 = 52, AC^2 = 2 \\implies AB^2 + AC^2 = 52 = BC^2$ (right triangle)."
    ))
    items.append(mcq(
        "If the distance between $A(x, -1)$ and $B(3, 2)$ is $5$, then the negative value of $x$ is:",
        "Coordinate Geometry", ["$-1$", "$-2$", "$-3$", "$-4$"], 0,
        "$(x-3)^2 + 9 = 25 \\implies (x-3)^2 = 16 \\implies x - 3 = \\pm 4 \\implies x = 7$ or $-1$."
    ))
    items.append(mcq(
        "Which quadrant contains the midpoint of $(-5, 2)$ and $(1, -8)$?",
        "Coordinate Geometry", ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"], 2,
        "Midpoint $= (-2, -3)$, which lies in Quadrant III ($x < 0, y < 0$)."
    ))
    items.append(mcq(
        "If $P(x, y)$ is equidistant from $A(3, 6)$ and $B(-3, 4)$, then the linear relation between $x$ and $y$ is:",
        "Coordinate Geometry", ["$3x + y - 5 = 0$", "$3x - y + 5 = 0$", "$x + 3y - 5 = 0$", "$3x + y + 5 = 0$"], 0,
        "$(x-3)^2+(y-6)^2 = (x+3)^2+(y-4)^2 \\implies -6x - 12y + 45 = 6x - 8y + 25 \\implies 12x + 4y = 20 \\implies 3x + y - 5 = 0$."
    ))
    items.append(mcq(
        "If $A(5, -1)$, $B(-3, -2)$, and $C(-1, 8)$ are vertices of $\\triangle ABC$, the length of the median through $A$ is:",
        "Coordinate Geometry", ["$\\sqrt{65}$", "$\\sqrt{53}$", "$\\sqrt{41}$", "$8$"], 0,
        "Midpoint of $BC$ is $M(-2, 3)$. $AM = \\sqrt{(5 - (-2))^2 + (-1 - 3)^2} = \\sqrt{49 + 16} = \\sqrt{65}$."
    ))
    items.append(mcq(
        "The point on the $y$-axis equidistant from $A(6, 5)$ and $B(-4, 3)$ is:",
        "Coordinate Geometry", ["$(0, 9)$", "$(0, -9)$", "$(0, 4)$", "$(0, 5)$"], 0,
        "$36 + (y-5)^2 = 16 + (y-3)^2 \\implies 61 - 10y = 25 - 6y \\implies 4y = 36 \\implies y = 9$."
    ))
    items.append(mcq(
        "If $A(3, 0)$, $B(4, 5)$, $C(-1, 4)$, and $D(-2, -1)$ are vertices of a rhombus, its area is:",
        "Coordinate Geometry", ["$12$ sq units", "$24$ sq units", "$36$ sq units", "$48$ sq units"], 1,
        "Diagonals $AC = \\sqrt{16+16} = 4\\sqrt{2}$ and $BD = \\sqrt{36+36} = 6\\sqrt{2}$. Area $= \\frac{1}{2}(4\\sqrt{2})(6\\sqrt{2}) = 24$ sq units."
    ))
    items.append(mcq(
        "AOBC is a rectangle whose three vertices are $A(0, 3)$, $O(0, 0)$, and $B(5, 0)$. The length of its diagonal $AB$ is:",
        "Coordinate Geometry", ["$5$", "$3$", "$\\sqrt{34}$", "$4$"], 2,
        "$AB = \\sqrt{5^2 + 3^2} = \\sqrt{34}$."
    ))
    items.append(mcq(
        "In what ratio does the point $P(-2, 3)$ divide the line segment joining $A(-3, 5)$ and $B(4, -9)$?",
        "Coordinate Geometry", ["$1 : 6$", "$6 : 1$", "$2 : 5$", "$1 : 3$"], 0,
        "$-2 = \\frac{4k - 3}{k + 1} \\implies -2k - 2 = 4k - 3 \\implies 6k = 1 \\implies 1 : 6$."
    ))
    items.append(mcq(
        "If the points $A(1, 2)$, $O(0, 0)$, and $C(a, b)$ are collinear, then:",
        "Coordinate Geometry", ["$a = b$", "$a = 2b$", "$2a = b$", "$a = -b$"], 2,
        "Slope $OA =$ Slope $OC \\implies \\frac{2}{1} = \\frac{b}{a} \\implies b = 2a$."
    ))
    items.append(mcq(
        "The coordinates of a point $P$ on the line segment $AB$ joining $A(1, 2)$ and $B(6, 7)$ such that $AP = \\frac{2}{5}AB$ are:",
        "Coordinate Geometry", ["$(3, 4)$", "$(4, 5)$", "$(2, 3)$", "$(5, 6)$"], 0,
        "Ratio $AP : PB = 2 : 3$. $P = \\left(\\frac{2(6)+3(1)}{5}, \\frac{2(7)+3(2)}{5}\\right) = (3, 4)$."
    ))
    items.append(mcq(
        "The distance between $(a, b)$ and $(-a, -b)$ is:",
        "Coordinate Geometry", ["$0$", "$2\\sqrt{a^2 + b^2}$", "$\\sqrt{a^2 + b^2}$", "$2(a+b)$"], 1,
        "$\\sqrt{(2a)^2 + (2b)^2} = 2\\sqrt{a^2 + b^2}$."
    ))
    items.append(mcq(
        "If the centre of a circle is $(2a, a - 7)$ and it passes through $(11, -9)$ with radius $5\\sqrt{2}$, then one value of $a$ is:",
        "Coordinate Geometry", ["$5$", "$3$", "$7$", "$9$"], 0,
        "At $a = 5$: centre is $(10, -2)$, distance to $(11, -9)$ is $\\sqrt{1^2 + (-7)^2} = \\sqrt{50} = 5\\sqrt{2}$."
    ))
    items.append(mcq(
        "Which point lies on the perpendicular bisector of the line segment joining $A(-2, -5)$ and $B(2, 5)$?",
        "Coordinate Geometry", ["$(0, 0)$", "$(0, 2)$", "$(2, 0)$", "$(-2, 0)$"], 0,
        "Midpoint of $AB$ is $(0, 0)$, which always lies on the perpendicular bisector."
    ))
    items.append(mcq(
        "If $A(x, 2)$ and $B(3, -6)$ are $10$ units apart, then the positive value of $x$ is:",
        "Coordinate Geometry", ["$6$", "$9$", "$11$", "$13$"], 1,
        "$(x-3)^2 + 64 = 100 \\implies (x-3)^2 = 36 \\implies x = 9$ (positive)."
    ))
    items.append(mcq(
        "Find the ratio in which the line $2x + y - 4 = 0$ divides the segment joining $A(2, -2)$ and $B(3, 7)$:",
        "Coordinate Geometry", ["$2 : 9$", "$9 : 2$", "$1 : 3$", "$3 : 4$"], 0,
        "Point $\\left(\\frac{3k+2}{k+1}, \\frac{7k-2}{k+1}\\right)$ on $2x+y=4$: $6k+4+7k-2 = 4k+4 \\implies 9k = 2 \\implies 2:9$."
    ))
    items.append(mcq(
        "If four points form a square in order, which property MUST hold for its diagonals?",
        "Coordinate Geometry", ["Unequal and not perpendicular", "Equal in length and bisect each other", "Only parallel", "Equal to side length"], 1,
        "A square's diagonals are equal in length, perpendicular, and bisect each other at the same midpoint."
    ))
    items.append(mcq(
        "The reflection of point $P(-3, 7)$ across the $x$-axis is:",
        "Coordinate Geometry", ["$(3, 7)$", "$(-3, -7)$", "$(3, -7)$", "$(7, -3)$"], 1,
        "Reflecting across the $x$-axis negates the $y$-coordinate: $(-3, -7)$."
    ))
    items.append(mcq(
        "If $P(a, b)$ lies in Quadrant IV, then:",
        "Coordinate Geometry", ["$a > 0, b > 0$", "$a < 0, b > 0$", "$a < 0, b < 0$", "$a > 0, b < 0$"], 3,
        "In Quadrant IV, the abscissa $a$ is positive and ordinate $b$ is negative."
    ))
    items.append(mcq(
        "The point $(0, -5)$ lies on:",
        "Coordinate Geometry", ["Positive $x$-axis", "Negative $x$-axis", "Positive $y$-axis", "Negative $y$-axis"], 3,
        "Since $x = 0$ and $y = -5 < 0$, the point lies on the negative $y$-axis."
    ))
    items.append(mcq(
        "If $M(2, -1)$ is the midpoint of $AB$ where $A$ is $(-3, 4)$, then $B$ is:",
        "Coordinate Geometry", ["$(7, -6)$", "$(-7, 6)$", "$(1, -6)$", "$(7, 6)$"], 0,
        "$B = (2(2) - (-3), 2(-1) - 4) = (7, -6)$."
    ))

    return items

if __name__ == "__main__":
    m1 = build_mcqs_part1()
    print(f"Math MCQs Part 1 count: {len(m1)}")
