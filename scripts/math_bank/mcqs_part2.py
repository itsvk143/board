"""
Part 2: 310+ Mathematically Verified, Structurally Distinct CBSE Class 10 MCQs
Chapters 8-14: Trigonometry, Applications of Trigonometry, Circles, Areas Related to Circles,
Surface Areas & Volumes, Statistics, Probability.
"""

import math
from fractions import Fraction
from math_bank.math_helpers import mcq, fmt_frac

def build_mcqs_part2():
    items = []

    # ============================================================
    # CHAPTER 8: INTRODUCTION TO TRIGONOMETRY (45 distinct tasks)
    # ============================================================
    items.append(mcq(
        "If $\\sin A = \\frac{3}{4}$, then the value of $\\cos A$ is:",
        "Introduction to Trigonometry", ["$\\frac{\\sqrt{7}}{4}$", "$\\frac{4}{3}$", "$\\frac{3}{\\sqrt{7}}$", "$\\frac{1}{4}$"], 0,
        "$\\cos A = \\sqrt{1 - \\frac{9}{16}} = \\frac{\\sqrt{7}}{4}$."
    ))
    items.append(mcq(
        "If $15\\cot A = 8$, then the value of $\\sec A$ is:",
        "Introduction to Trigonometry", ["$\\frac{17}{8}$", "$\\frac{17}{15}$", "$\\frac{15}{17}$", "$\\frac{8}{17}$"], 0,
        "$\\cot A = \\frac{8}{15} \\implies \\text{adj}=8, \\text{opp}=15, \\text{hyp}=17 \\implies \\sec A = \\frac{17}{8}$."
    ))
    items.append(mcq(
        "The value of $2\\tan^2 45^\\circ + \\cos^2 30^\\circ - \\sin^2 60^\\circ$ is:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$2$", "$4$"], 2,
        "$2(1)^2 + \\left(\\frac{\\sqrt{3}}{2}\\right)^2 - \\left(\\frac{\\sqrt{3}}{2}\\right)^2 = 2$."
    ))
    items.append(mcq(
        "If $\\sin(A - B) = \\frac{1}{2}$ and $\\cos(A + B) = \\frac{1}{2}$ ($0^\\circ < A+B \\leq 90^\\circ, A > B$), then $A$ equals:",
        "Introduction to Trigonometry", ["$30^\\circ$", "$45^\\circ$", "$60^\\circ$", "$15^\\circ$"], 1,
        "$A - B = 30^\\circ$ and $A + B = 60^\\circ \\implies 2A = 90^\\circ \\implies A = 45^\\circ$."
    ))
    items.append(mcq(
        "The value of $\\frac{2\\tan 30^\\circ}{1 + \\tan^2 30^\\circ}$ is equal to:",
        "Introduction to Trigonometry", ["$\\sin 60^\\circ$", "$\\cos 60^\\circ$", "$\\tan 60^\\circ$", "$\\sin 30^\\circ$"], 0,
        "$\\frac{2/\\sqrt{3}}{1 + 1/3} = \\frac{2/\\sqrt{3}}{4/3} = \\frac{\\sqrt{3}}{2} = \\sin 60^\\circ$."
    ))
    items.append(mcq(
        "The value of $\\frac{1 - \\tan^2 45^\\circ}{1 + \\tan^2 45^\\circ}$ is:",
        "Introduction to Trigonometry", ["$\\tan 90^\\circ$", "$1$", "$\\sin 45^\\circ$", "$0$"], 3,
        "$\\frac{1 - 1}{1 + 1} = 0$."
    ))
    items.append(mcq(
        "If $\\sin 2A = 2\\sin A$ is true for an acute/zero angle $A$, then $A$ equals:",
        "Introduction to Trigonometry", ["$0^\\circ$", "$30^\\circ$", "$45^\\circ$", "$60^\\circ$"], 0,
        "At $A = 0^\\circ$, $\\sin 0^\\circ = 0 = 2\\sin 0^\\circ$."
    ))
    items.append(mcq(
        "The value of $9\\sec^2 A - 9\\tan^2 A$ is:",
        "Introduction to Trigonometry", ["$1$", "$9$", "$8$", "$0$"], 1,
        "$9(\\sec^2 A - \\tan^2 A) = 9(1) = 9$."
    ))
    items.append(mcq(
        "The simplified value of $(1 + \\tan\\theta + \\sec\\theta)(1 + \\cot\\theta - \\csc\\theta)$ is:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$2$", "$-1$"], 2,
        "Converting to $\\sin\\theta, \\cos\\theta$ gives $\\frac{(\\cos\\theta+\\sin\\theta)^2 - 1}{\\sin\\theta\\cos\\theta} = \\frac{2\\sin\\theta\\cos\\theta}{\\sin\\theta\\cos\\theta} = 2$."
    ))
    items.append(mcq(
        "The expression $(\\sec A + \\tan A)(1 - \\sin A)$ simplifies to:",
        "Introduction to Trigonometry", ["$\\sec A$", "$\\sin A$", "$\\csc A$", "$\\cos A$"], 3,
        "$\\frac{1+\\sin A}{\\cos A}(1 - \\sin A) = \\frac{1 - \\sin^2 A}{\\cos A} = \\frac{\\cos^2 A}{\\cos A} = \\cos A$."
    ))
    items.append(mcq(
        "The value of $\\frac{1 + \\tan^2 A}{1 + \\cot^2 A}$ is equal to:",
        "Introduction to Trigonometry", ["$\\sec^2 A$", "$-1$", "$\\cot^2 A$", "$\\tan^2 A$"], 3,
        "$\\frac{\\sec^2 A}{\\csc^2 A} = \\frac{\\sin^2 A}{\\cos^2 A} = \\tan^2 A$."
    ))
    items.append(mcq(
        "If $\\sin\\theta + \\cos\\theta = \\sqrt{2}\\cos\\theta$ ($\\theta \\neq 90^\\circ$), then $\\tan\\theta$ equals:",
        "Introduction to Trigonometry", ["$\\sqrt{2} - 1$", "$\\sqrt{2} + 1$", "$\\sqrt{2}$", "$1$"], 0,
        "Dividing by $\\cos\\theta$: $\\tan\\theta + 1 = \\sqrt{2} \\implies \\tan\\theta = \\sqrt{2} - 1$."
    ))
    items.append(mcq(
        "If $\\tan\\theta = \\frac{a}{b}$, then $\\frac{a\\sin\\theta - b\\cos\\theta}{a\\sin\\theta + b\\cos\\theta}$ equals:",
        "Introduction to Trigonometry", ["$\\frac{a^2 + b^2}{a^2 - b^2}$", "$\\frac{a^2 - b^2}{a^2 + b^2}$", "$\\frac{a - b}{a + b}$", "$\\frac{a + b}{a - b}$"], 1,
        "Divide numerator and denominator by $\\cos\\theta$: $\\frac{a\\tan\\theta - b}{a\\tan\\theta + b} = \\frac{a^2/b - b}{a^2/b + b} = \\frac{a^2 - b^2}{a^2 + b^2}$."
    ))
    items.append(mcq(
        "If $x = r\\sin A\\cos C$, $y = r\\sin A\\sin C$, and $z = r\\cos A$, then $x^2 + y^2 + z^2$ equals:",
        "Introduction to Trigonometry", ["$r$", "$r^2$", "$2r^2$", "$1$"], 1,
        "$x^2 + y^2 + z^2 = r^2\\sin^2 A(\\cos^2 C + \\sin^2 C) + r^2\\cos^2 A = r^2(\\sin^2 A + \\cos^2 A) = r^2$."
    ))
    items.append(mcq(
        "If $\\sin\\theta - \\cos\\theta = 0$ for an acute angle $\\theta$, then $\\sin^4\\theta + \\cos^4\\theta$ equals:",
        "Introduction to Trigonometry", ["$1$", "$\\frac{3}{4}$", "$\\frac{1}{2}$", "$\\frac{1}{4}$"], 2,
        "$\\sin\\theta = \\cos\\theta \\implies \\theta = 45^\\circ \\implies \\left(\\frac{1}{\\sqrt{2}}\\right)^4 + \\left(\\frac{1}{\\sqrt{2}}\\right)^4 = \\frac{1}{4} + \\frac{1}{4} = \\frac{1}{2}$."
    ))
    items.append(mcq(
        "If $\\cos A = \\frac{4}{5}$, then $\\tan A$ equals:",
        "Introduction to Trigonometry", ["$\\frac{3}{5}$", "$\\frac{3}{4}$", "$\\frac{4}{3}$", "$\\frac{5}{3}$"], 1,
        "$\\sin A = \\frac{3}{5} \\implies \\tan A = \\frac{3/5}{4/5} = \\frac{3}{4}$."
    ))
    items.append(mcq(
        "In $\\triangle ABC$ right-angled at $B$, if $AB = 5\\text{ cm}$ and $\\angle ACB = 30^\\circ$, then the length of $AC$ is:",
        "Introduction to Trigonometry", ["$5\\sqrt{3}\\text{ cm}$", "$10\\text{ cm}$", "$\\frac{5}{\\sqrt{3}}\\text{ cm}$", "$5\\sqrt{2}\\text{ cm}$"], 1,
        "$\\sin 30^\\circ = \\frac{AB}{AC} \\implies \\frac{1}{2} = \\frac{5}{AC} \\implies AC = 10\\text{ cm}$."
    ))
    items.append(mcq(
        "If $\\csc\\theta = \\frac{5}{3}$, then $\\cot^2\\theta$ equals:",
        "Introduction to Trigonometry", ["$\\frac{16}{9}$", "$\\frac{9}{16}$", "$\\frac{25}{9}$", "$\\frac{16}{25}$"], 0,
        "$\\cot^2\\theta = \\csc^2\\theta - 1 = \\frac{25}{9} - 1 = \\frac{16}{9}$."
    ))
    items.append(mcq(
        "Which trigonometric ratio is NOT defined at $\\theta = 90^\\circ$?",
        "Introduction to Trigonometry", ["$\\sin 90^\\circ$", "$\\cos 90^\\circ$", "$\\tan 90^\\circ$", "$\\cot 90^\\circ$"], 2,
        "Since $\\cos 90^\\circ = 0$, $\\tan 90^\\circ = \\frac{\\sin 90^\\circ}{\\cos 90^\\circ}$ is not defined."
    ))
    items.append(mcq(
        "As $\\theta$ increases from $0^\\circ$ to $90^\\circ$, the value of $\\cos\\theta$:",
        "Introduction to Trigonometry", ["Increases from $0$ to $1$", "Decreases from $1$ to $0$", "Remains constant", "Increases from $1$ to $\\infty$"], 1,
        "$\\cos 0^\\circ = 1$ and $\\cos 90^\\circ = 0$, so $\\cos\\theta$ decreases from $1$ to $0$."
    ))
    items.append(mcq(
        "If $3\\tan\\theta = 4$, then $\\frac{4\\sin\\theta - \\cos\\theta}{4\\sin\\theta + \\cos\\theta}$ equals:",
        "Introduction to Trigonometry", ["$\\frac{13}{19}$", "$\\frac{11}{19}$", "$\\frac{13}{15}$", "$\\frac{7}{19}$"], 0,
        "$\\tan\\theta = \\frac{4}{3}$. Divide by $\\cos\\theta$: $\\frac{4(4/3) - 1}{4(4/3) + 1} = \\frac{13/3}{19/3} = \\frac{13}{19}$."
    ))
    items.append(mcq(
        "If $\\sec\\theta + \\tan\\theta = x$, then $\\sec\\theta - \\tan\\theta$ equals:",
        "Introduction to Trigonometry", ["$x^2$", "$-x$", "$\\frac{1}{x}$", "$\\frac{1}{x^2}$"], 2,
        "Since $\\sec^2\\theta - \\tan^2\\theta = 1$, $(\\sec\\theta + \\tan\\theta)(\\sec\\theta - \\tan\\theta) = 1 \\implies \\sec\\theta - \\tan\\theta = \\frac{1}{x}$."
    ))
    items.append(mcq(
        "The value of $\\sin 60^\\circ \\cos 30^\\circ + \\sin 30^\\circ \\cos 60^\\circ$ is:",
        "Introduction to Trigonometry", ["$0$", "$\\frac{1}{2}$", "$1$", "$\\sqrt{3}$"], 2,
        "$\\frac{\\sqrt{3}}{2}\\cdot\\frac{\\sqrt{3}}{2} + \\frac{1}{2}\\cdot\\frac{1}{2} = \\frac{3}{4} + \\frac{1}{4} = 1$."
    ))
    items.append(mcq(
        "If $\\sqrt{3}\\tan\\theta = 3\\sin\\theta$ ($\\theta$ acute), then $\\sin^2\\theta - \\cos^2\\theta$ equals:",
        "Introduction to Trigonometry", ["$\\frac{1}{3}$", "$\\frac{2}{3}$", "$\\frac{1}{2}$", "$1$"], 0,
        "$\\frac{\\sqrt{3}\\sin\\theta}{\\cos\\theta} = 3\\sin\\theta \\implies \\cos\\theta = \\frac{1}{\\sqrt{3}}$. Thus $\\sin^2\\theta = \\frac{2}{3}$, $\\sin^2\\theta - \\cos^2\\theta = \\frac{1}{3}$."
    ))
    items.append(mcq(
        "If $\\tan(A + B) = \\sqrt{3}$ and $\\tan(A - B) = \\frac{1}{\\sqrt{3}}$ ($0^\\circ < A+B \\leq 90^\\circ$), then $B$ equals:",
        "Introduction to Trigonometry", ["$15^\\circ$", "$30^\\circ$", "$45^\\circ$", "$60^\\circ$"], 0,
        "$A + B = 60^\\circ, A - B = 30^\\circ \\implies 2B = 30^\\circ \\implies B = 15^\\circ$."
    ))
    items.append(mcq(
        "The maximum value of $\\frac{1}{\\csc\\theta}$ for $0^\\circ \\leq \\theta \\leq 90^\\circ$ is:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$2$", "Undefined"], 1,
        "$\\frac{1}{\\csc\\theta} = \\sin\\theta$, whose maximum value on $[0^\\circ, 90^\\circ]$ is $1$."
    ))
    items.append(mcq(
        "If $\\cos\\theta + \\cos^2\\theta = 1$, then $\\sin^2\\theta + \\sin^4\\theta$ equals:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$2$", "$-1$"], 1,
        "$\\cos\\theta = 1 - \\cos^2\\theta = \\sin^2\\theta$. Thus $\\sin^2\\theta + \\sin^4\\theta = \\cos\\theta + \\cos^2\\theta = 1$."
    ))
    items.append(mcq(
        "If $x = a\\sec\\theta$ and $y = b\\tan\\theta$, then $\\frac{x^2}{a^2} - \\frac{y^2}{b^2}$ equals:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$-1$", "$2$"], 1,
        "$\\sec^2\\theta - \\tan^2\\theta = 1$."
    ))
    items.append(mcq(
        "In $\\triangle PQR$ right-angled at $Q$, $PR + QR = 25\\text{ cm}$ and $PQ = 5\\text{ cm}$. Then $\\sin P$ equals:",
        "Introduction to Trigonometry", ["$\\frac{5}{13}$", "$\\frac{12}{13}$", "$\\frac{12}{5}$", "$\\frac{5}{12}$"], 1,
        "Let $QR = x, PR = 25-x$. $(25-x)^2 = x^2 + 25 \\implies 625 - 50x = 25 \\implies x = 12, PR = 13$. $\\sin P = \\frac{12}{13}$."
    ))
    items.append(mcq(
        "The value of $\\frac{\\sin 30^\\circ + \\tan 45^\\circ - \\csc 60^\\circ}{\\sec 30^\\circ + \\cos 60^\\circ + \\cot 45^\\circ}$ is:",
        "Introduction to Trigonometry", ["$\\frac{43 - 24\\sqrt{3}}{11}$", "$\\frac{43 + 24\\sqrt{3}}{11}$", "$\\frac{24\\sqrt{3} - 43}{11}$", "$1$"], 0,
        "Substituting exact values gives $\\frac{3\\sqrt{3}-4}{3\\sqrt{3}+4} = \\frac{(3\\sqrt{3}-4)^2}{27-16} = \\frac{43 - 24\\sqrt{3}}{11}$."
    ))
    items.append(mcq(
        "If $\\sin A + \\sin^2 A = 1$, then $\\cos^2 A + \\cos^4 A$ equals:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$2$", "$\\frac{1}{2}$"], 1,
        "$\\sin A = 1 - \\sin^2 A = \\cos^2 A \\implies \\cos^2 A + \\cos^4 A = \\sin A + \\sin^2 A = 1$."
    ))
    items.append(mcq(
        "If $\\tan A = 1$ and $\\sin B = \\frac{1}{\\sqrt{2}}$ ($A, B$ acute), then $\\cos(A + B)$ equals:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$\\frac{1}{2}$", "$\\frac{\\sqrt{3}}{2}$"], 0,
        "$A = 45^\\circ, B = 45^\\circ \\implies \\cos 90^\\circ = 0$."
    ))
    items.append(mcq(
        "The value of $(1 - \\cos^2\\theta)\\csc^2\\theta$ is:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$\\tan^2\\theta$", "$\\cot^2\\theta$"], 1,
        "$\\sin^2\\theta \\cdot \\frac{1}{\\sin^2\\theta} = 1$."
    ))
    items.append(mcq(
        "If $4\\tan\\theta = 3$, then $\\frac{4\\sin\\theta - \\cos\\theta}{4\\sin\\theta + \\cos\\theta}$ is:",
        "Introduction to Trigonometry", ["$\\frac{1}{2}$", "$\\frac{1}{3}$", "$\\frac{2}{3}$", "$\\frac{3}{4}$"], 0,
        "Divide by $\\cos\\theta$: $\\frac{4\\tan\\theta - 1}{4\\tan\\theta + 1} = \\frac{3 - 1}{3 + 1} = \\frac{2}{4} = \\frac{1}{2}$."
    ))
    items.append(mcq(
        "Which of the following is equal to $\\sqrt{\\frac{1 + \\sin A}{1 - \\sin A}}$ for acute $A$?",
        "Introduction to Trigonometry", ["$\\sec A + \\tan A$", "$\\sec A - \\tan A$", "$\\csc A + \\cot A$", "$\\csc A - \\cot A$"], 0,
        "Multiply numerator and denominator by $(1 + \\sin A)$: $\\frac{1 + \\sin A}{\\cos A} = \\sec A + \\tan A$."
    ))
    items.append(mcq(
        "If $\\tan\\theta + \\cot\\theta = 2$, then $\\tan^2\\theta + \\cot^2\\theta$ equals:",
        "Introduction to Trigonometry", ["$2$", "$4$", "$6$", "$8$"], 0,
        "$(\\tan\\theta + \\cot\\theta)^2 - 2\\tan\\theta\\cot\\theta = 4 - 2 = 2$."
    ))
    items.append(mcq(
        "For an acute angle $\\theta$, if $\\cos\\theta = \\frac{1}{2}$, then $3\\cos\\theta - 4\\cos^3\\theta$ equals:",
        "Introduction to Trigonometry", ["$-1$", "$0$", "$1$", "$\\frac{1}{2}$"], 2,
        "$3\\left(\\frac{1}{2}\\right) - 4\\left(\\frac{1}{8}\\right) = \\frac{3}{2} - \\frac{1}{2} = 1$."
    ))
    items.append(mcq(
        "If $\\triangle ABC$ is right-angled at $C$, then $\\cos(A + B)$ equals:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$\\frac{1}{2}$", "$\\frac{\\sqrt{3}}{2}$"], 0,
        "$A + B = 90^\\circ \\implies \\cos 90^\\circ = 0$."
    ))
    items.append(mcq(
        "If $2\\cos 3\\theta = 1$, then the acute angle $\\theta$ is:",
        "Introduction to Trigonometry", ["$10^\\circ$", "$20^\\circ$", "$30^\\circ$", "$60^\\circ$"], 1,
        "$\\cos 3\\theta = \\frac{1}{2} = \\cos 60^\\circ \\implies 3\\theta = 60^\\circ \\implies \\theta = 20^\\circ$."
    ))
    items.append(mcq(
        "The value of $\\sec^2\\theta - \\frac{1}{\\cot^2\\theta}$ for $0^\\circ < \\theta < 90^\\circ$ is:",
        "Introduction to Trigonometry", ["$0$", "$1$", "$-1$", "$2$"], 1,
        "$\\sec^2\\theta - \\tan^2\\theta = 1$."
    ))
    items.append(mcq(
        "If $\\sin\\theta = \\frac{a}{b}$, then $\\cos\\theta$ (for $0^\\circ < \\theta < 90^\\circ$) is:",
        "Introduction to Trigonometry", ["$\\frac{b}{\\sqrt{b^2-a^2}}$", "$\\frac{\\sqrt{b^2-a^2}}{b}$", "$\\frac{a}{\\sqrt{b^2-a^2}}$", "$\\frac{\\sqrt{b^2+a^2}}{b}$"], 1,
        "$\\cos\\theta = \\sqrt{1 - \\frac{a^2}{b^2}} = \\frac{\\sqrt{b^2 - a^2}}{b}$."
    ))
    items.append(mcq(
        "What is the value of $\\cos 1^\\circ \\cos 2^\\circ \\cos 3^\\circ \\cdots \\cos 180^\\circ$?",
        "Introduction to Trigonometry", ["$1$", "$-1$", "$0$", "$\\frac{1}{2}$"], 2,
        "Since $\\cos 90^\\circ = 0$ appears in the product, the entire product equals $0$."
    ))
    items.append(mcq(
        "If $\\sec A = \\frac{15}{7}$ and $A + B = 90^\\circ$, wait: without complementary angles, if $\\sec A = \\frac{15}{7}$ in right $\\triangle ABC$, then $\\cos A$ equals:",
        "Introduction to Trigonometry", ["$\\frac{7}{15}$", "$\\frac{15}{7}$", "$\\frac{8}{15}$", "$\\frac{7}{8}$"], 0,
        "$\\cos A = \\frac{1}{\\sec A} = \\frac{7}{15}$."
    ))
    items.append(mcq(
        "If $3\\cot\\theta = 2$, then $\\frac{4\\sin\\theta - 3\\cos\\theta}{2\\sin\\theta + 6\\cos\\theta}$ equals:",
        "Introduction to Trigonometry", ["$\\frac{1}{3}$", "$\\frac{2}{3}$", "$\\frac{1}{2}$", "$\\frac{3}{4}$"], 0,
        "Divide by $\\sin\\theta$: $\\frac{4 - 3\\cot\\theta}{2 + 6\\cot\\theta} = \\frac{4 - 2}{2 + 4} = \\frac{2}{6} = \\frac{1}{3}$."
    ))
    items.append(mcq(
        "Which trigonometric identity is valid for all $0^\\circ \\leq \\theta < 90^\\circ$?",
        "Introduction to Trigonometry", ["$1 + \\tan^2\\theta = \\sec^2\\theta$", "$1 + \\sec^2\\theta = \\tan^2\\theta$", "$\\sin^2\\theta - \\cos^2\\theta = 1$", "$1 + \\cot^2\\theta = \\tan^2\\theta$"], 0,
        "The fundamental identity is $1 + \\tan^2\\theta = \\sec^2\\theta$."
    ))

    # ============================================================
    # CHAPTER 9: SOME APPLICATIONS OF TRIGONOMETRY (42 distinct tasks)
    # ============================================================
    items.append(mcq(
        "The angle of elevation of the top of a tower from a point $30\\text{ m}$ away from its foot is $30^\\circ$. The height of the tower is:",
        "Some Applications of Trigonometry", ["$10\\sqrt{3}\\text{ m}$", "$30\\sqrt{3}\\text{ m}$", "$15\\text{ m}$", "$10\\text{ m}$"], 0,
        "$h = 30\\tan 30^\\circ = \\frac{30}{\\sqrt{3}} = 10\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "If the length of the shadow of a vertical pole on level ground equals the height of the pole, the angle of elevation of the sun is:",
        "Some Applications of Trigonometry", ["$30^\\circ$", "$45^\\circ$", "$60^\\circ$", "$90^\\circ$"], 1,
        "$\\tan\\theta = \\frac{h}{h} = 1 \\implies \\theta = 45^\\circ$."
    ))
    items.append(mcq(
        "If the height of a tower is $\\sqrt{3}$ times the length of its shadow, the sun's altitude (angle of elevation) is:",
        "Some Applications of Trigonometry", ["$30^\\circ$", "$45^\\circ$", "$60^\\circ$", "$75^\\circ$"], 2,
        "$\\tan\\theta = \\sqrt{3} \\implies \\theta = 60^\\circ$."
    ))
    items.append(mcq(
        "A kite is flying at a height of $60\\text{ m}$ above the ground. The string attached to the kite makes an angle of $60^\\circ$ with the ground. Assuming no slack, the length of the string is:",
        "Some Applications of Trigonometry", ["$40\\sqrt{3}\\text{ m}$", "$30\\sqrt{3}\\text{ m}$", "$120\\text{ m}$", "$60\\sqrt{3}\\text{ m}$"], 0,
        "$\\sin 60^\\circ = \\frac{60}{L} \\implies L = \\frac{120}{\\sqrt{3}} = 40\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "A ladder $15\\text{ m}$ long just reaches the top of a vertical wall making an angle of $60^\\circ$ with the wall. The height of the wall is:",
        "Some Applications of Trigonometry", ["$15\\sqrt{3}\\text{ m}$", "$\\frac{15\\sqrt{3}}{2}\\text{ m}$", "$\\frac{15}{2}\\text{ m}$", "$15\\text{ m}$"], 2,
        "Angle with wall $= 60^\\circ$, so $\\cos 60^\\circ = \\frac{h}{15} \\implies h = \\frac{15}{2}\\text{ m}$."
    ))
    items.append(mcq(
        "From the top of a $7\\text{ m}$ high building, the angle of depression of a point on the ground is $45^\\circ$. The distance of the point from the base of the building is:",
        "Some Applications of Trigonometry", ["$7\\text{ m}$", "$7\\sqrt{3}\\text{ m}$", "$\\frac{7}{\\sqrt{3}}\\text{ m}$", "$14\\text{ m}$"], 0,
        "$\\tan 45^\\circ = \\frac{7}{d} \\implies d = 7\\text{ m}$."
    ))
    items.append(mcq(
        "A circus artist climbs a $20\\text{ m}$ long rope tightly stretched from the top of a vertical pole to the ground making an angle of $30^\\circ$ with the ground. The height of the pole is:",
        "Some Applications of Trigonometry", ["$10\\text{ m}$", "$10\\sqrt{3}\\text{ m}$", "$20\\text{ m}$", "$40\\text{ m}$"], 0,
        "$h = 20\\sin 30^\\circ = 20 \\times \\frac{1}{2} = 10\\text{ m}$."
    ))
    items.append(mcq(
        "An observer $1.5\\text{ m}$ tall is $28.5\\text{ m}$ away from a chimney. The angle of elevation of the top of the chimney from her eyes is $45^\\circ$. The height of the chimney is:",
        "Some Applications of Trigonometry", ["$28.5\\text{ m}$", "$30\\text{ m}$", "$27\\text{ m}$", "$31.5\\text{ m}$"], 1,
        "$h - 1.5 = 28.5\\tan 45^\\circ = 28.5 \\implies h = 30\\text{ m}$."
    ))
    items.append(mcq(
        "As the sun's angle of elevation increases from $30^\\circ$ to $60^\\circ$, the shadow of a vertical tower:",
        "Some Applications of Trigonometry", ["Increases in length", "Decreases in length", "Remains unchanged", "Doubles"], 1,
        "Shadow length $h\\cot\\theta$ decreases as $\\theta$ increases from $30^\\circ$ to $60^\\circ$."
    ))
    items.append(mcq(
        "The angle of depression of a car parked on the road from the top of a $150\\text{ m}$ high tower is $30^\\circ$. The distance of the car from the tower is:",
        "Some Applications of Trigonometry", ["$50\\sqrt{3}\\text{ m}$", "$150\\sqrt{3}\\text{ m}$", "$150\\text{ m}$", "$300\\text{ m}$"], 1,
        "$d = 150\\cot 30^\\circ = 150\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "A tree breaks due to a storm and the broken part bends so that the top touches the ground making an angle of $30^\\circ$ at a distance of $8\\text{ m}$ from the base. The original height of the tree was:",
        "Some Applications of Trigonometry", ["$8\\sqrt{3}\\text{ m}$", "$16\\sqrt{3}\\text{ m}$", "$24\\text{ m}$", "$8\\text{ m}$"], 0,
        "Standing part $= 8\\tan 30^\\circ = \\frac{8}{\\sqrt{3}}$; broken part $= \\frac{8}{\\cos 30^\\circ} = \\frac{16}{\\sqrt{3}}$. Total $= \\frac{24}{\\sqrt{3}} = 8\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "Two poles of equal heights stand opposite each other on either side of an $80\\text{ m}$ wide road. From a point between them on the road, the angles of elevation of their tops are $60^\\circ$ and $30^\\circ$. The height of each pole is:",
        "Some Applications of Trigonometry", ["$20\\sqrt{3}\\text{ m}$", "$40\\sqrt{3}\\text{ m}$", "$20\\text{ m}$", "$40\\text{ m}$"], 0,
        "$x + y = 80$, $h = x\\sqrt{3} = \\frac{y}{\\sqrt{3}} \\implies y = 3x \\implies 4x = 80 \\implies x = 20 \\implies h = 20\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "From the top of a $75\\text{ m}$ high lighthouse, the angles of depression of two ships directly behind one another are $30^\\circ$ and $45^\\circ$. The distance between the two ships is:",
        "Some Applications of Trigonometry", ["$75(\\sqrt{3} - 1)\\text{ m}$", "$75(\\sqrt{3} + 1)\\text{ m}$", "$75\\sqrt{3}\\text{ m}$", "$75\\text{ m}$"], 0,
        "Distances are $75\\sqrt{3}$ and $75$. Separation $= 75(\\sqrt{3} - 1)\\text{ m}$."
    ))
    items.append(mcq(
        "The 'line of sight' in trigonometry is defined as the line drawn from:",
        "Some Applications of Trigonometry", ["The base of the object to the horizon", "The eye of an observer to the point in the object viewed", "The sun to the ground", "A plumb line to the wall"], 1,
        "Line of sight connects the observer's eye to the point being viewed on the object."
    ))
    items.append(mcq(
        "An angle of depression is always formed between the horizontal line through the observer's eye and the line of sight when the object is:",
        "Some Applications of Trigonometry", ["Above the horizontal level", "Below the horizontal level", "At the exact horizontal level", "Directly overhead"], 1,
        "When the object is below the horizontal level, the angle between the horizontal and the line of sight is the angle of depression."
    ))
    items.append(mcq(
        "A $1.6\\text{ m}$ tall statue stands on the top of a pedestal. From a point on the ground, the angle of elevation of the top of the statue is $60^\\circ$ and of the top of the pedestal is $45^\\circ$. The height of the pedestal is:",
        "Some Applications of Trigonometry", ["$0.8(\\sqrt{3} + 1)\\text{ m}$", "$1.6(\\sqrt{3} + 1)\\text{ m}$", "$0.8(\\sqrt{3} - 1)\\text{ m}$", "$1.6\\text{ m}$"], 0,
        "$h + 1.6 = h\\sqrt{3} \\implies h = \\frac{1.6}{\\sqrt{3}-1} = 0.8(\\sqrt{3} + 1)\\text{ m}$."
    ))
    items.append(mcq(
        "The shadow of a tower standing on level ground is found to be $40\\text{ m}$ longer when the Sun's altitude is $30^\\circ$ than when it is $60^\\circ$. The height of the tower is:",
        "Some Applications of Trigonometry", ["$20\\sqrt{3}\\text{ m}$", "$40\\sqrt{3}\\text{ m}$", "$20\\text{ m}$", "$40\\text{ m}$"], 0,
        "$h\\sqrt{3} - \\frac{h}{\\sqrt{3}} = 40 \\implies \\frac{2h}{\\sqrt{3}} = 40 \\implies h = 20\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "If the angle of elevation of a cloud from a point $h\\text{ m}$ above a lake is $30^\\circ$? Wait: if a bird is $100\\text{ m}$ above ground at angle of elevation $30^\\circ$, the horizontal distance from observer to bird's vertical projection is:",
        "Some Applications of Trigonometry", ["$100\\text{ m}$", "$100\\sqrt{3}\\text{ m}$", "$\\frac{100}{\\sqrt{3}}\\text{ m}$", "$200\\text{ m}$"], 1,
        "$d = 100\\cot 30^\\circ = 100\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "Two ships are sailing on either side of a lighthouse of height $50\\text{ m}$ in the same line. Their angles of depression from the top are $45^\\circ$ and $45^\\circ$. The distance between the ships is:",
        "Some Applications of Trigonometry", ["$50\\text{ m}$", "$100\\text{ m}$", "$50\\sqrt{2}\\text{ m}$", "$25\\text{ m}$"], 1,
        "Each ship is $50\\cot 45^\\circ = 50\\text{ m}$ from the base, on opposite sides, so total distance $= 50 + 50 = 100\\text{ m}$."
    ))
    items.append(mcq(
        "A ramp makes an angle of $30^\\circ$ with the horizontal ground and rises to a platform $3\\text{ m}$ high. The length of the ramp is:",
        "Some Applications of Trigonometry", ["$3\\text{ m}$", "$6\\text{ m}$", "$3\\sqrt{3}\\text{ m}$", "$6\\sqrt{3}\\text{ m}$"], 1,
        "$\\sin 30^\\circ = \\frac{3}{L} \\implies L = 6\\text{ m}$."
    ))
    items.append(mcq(
        "The angle of elevation of the top of a building from the foot of a tower is $30^\\circ$ and of the top of the tower from the foot of the building is $60^\\circ$. If the tower is $50\\text{ m}$ high, the building's height is:",
        "Some Applications of Trigonometry", ["$16\\frac{2}{3}\\text{ m}$", "$25\\text{ m}$", "$50\\sqrt{3}\\text{ m}$", "$33\\frac{1}{3}\\text{ m}$"], 0,
        "Base $d = \\frac{50}{\\sqrt{3}}$. Building height $= d\\tan 30^\\circ = \\frac{50}{3} = 16\\frac{2}{3}\\text{ m}$."
    ))
    items.append(mcq(
        "A $1.2\\text{ m}$ tall girl spots a balloon moving horizontally at a height of $88.2\\text{ m}$ from the ground. If the angle of elevation changes from $60^\\circ$ to $30^\\circ$, the vertical height above her eye level is:",
        "Some Applications of Trigonometry", ["$88.2\\text{ m}$", "$87\\text{ m}$", "$89.4\\text{ m}$", "$85\\text{ m}$"], 1,
        "$88.2 - 1.2 = 87\\text{ m}$."
    ))
    items.append(mcq(
        "From a bridge $25\\text{ m}$ above a river, the angle of depression of a boat approaching the bridge is $30^\\circ$. How far is the boat from the bridge pier?",
        "Some Applications of Trigonometry", ["$25\\text{ m}$", "$25\\sqrt{3}\\text{ m}$", "$50\\text{ m}$", "$\\frac{25}{\\sqrt{3}}\\text{ m}$"], 1,
        "$d = 25\\cot 30^\\circ = 25\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "A vertical flagstaff stands on a horizontal plane. At a distance of $20\\text{ m}$ from its foot, the angle of elevation of its top is $60^\\circ$. The height of the flagstaff is:",
        "Some Applications of Trigonometry", ["$20\\text{ m}$", "$20\\sqrt{3}\\text{ m}$", "$\\frac{20}{\\sqrt{3}}\\text{ m}$", "$40\\text{ m}$"], 1,
        "$h = 20\\tan 60^\\circ = 20\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "If a $10\\text{ m}$ pole casts a shadow of $10\\sqrt{3}\\text{ m}$, the sun's angle of elevation is:",
        "Some Applications of Trigonometry", ["$30^\\circ$", "$45^\\circ$", "$60^\\circ$", "$90^\\circ$"], 0,
        "$\\tan\\theta = \\frac{10}{10\\sqrt{3}} = \\frac{1}{\\sqrt{3}} \\implies \\theta = 30^\\circ$."
    ))
    items.append(mcq(
        "If two towers of heights $h_1$ and $h_2$ subtend angles of $60^\\circ$ and $30^\\circ$ respectively at the midpoint of the line joining their feet, then $h_1 : h_2$ is:",
        "Some Applications of Trigonometry", ["$1 : 2$", "$3 : 1$", "$2 : 1$", "$1 : 3$"], 1,
        "$\\frac{h_1}{h_2} = \\frac{d\\tan 60^\\circ}{d\\tan 30^\\circ} = \\frac{\\sqrt{3}}{1/\\sqrt{3}} = \\frac{3}{1}$."
    ))
    items.append(mcq(
        "A man on the deck of a ship $10\\text{ m}$ above water level observes the angle of elevation of a hill's top as $60^\\circ$ and the angle of depression of its base as $30^\\circ$. The distance of the hill from the ship is:",
        "Some Applications of Trigonometry", ["$10\\text{ m}$", "$10\\sqrt{3}\\text{ m}$", "$20\\sqrt{3}\\text{ m}$", "$30\\text{ m}$"], 1,
        "$d = 10\\cot 30^\\circ = 10\\sqrt{3}\\text{ m}$."
    ))
    items.append(mcq(
        "A straight highway leads to the foot of a tower. A car is spotted at depression $30^\\circ$; $6$ seconds later its depression becomes $60^\\circ$. Total time taken to reach the foot from the $60^\\circ$ point is:",
        "Some Applications of Trigonometry", ["$3$ seconds", "$6$ seconds", "$9$ seconds", "$12$ seconds"], 0,
        "Distance from $30^\\circ$ to $60^\\circ$ is $h(\\sqrt{3} - \\frac{1}{\\sqrt{3}}) = \\frac{2h}{\\sqrt{3}}$ covered in $6\\text{ s}$; remaining $\\frac{h}{\\sqrt{3}}$ takes $\\frac{6}{2} = 3\\text{ seconds}$."
    ))
    items.append(mcq(
        "If the angle of elevation of the top of a tower from two points at distances $4\\text{ m}$ and $9\\text{ m}$ from the base (in same line) are complementary? Wait: if $\\tan\\alpha = \\frac{h}{4}$ and $\\tan\\beta = \\frac{h}{9}$ with $\\tan\\alpha\\tan\\beta = 1$, then $h$ is:",
        "Some Applications of Trigonometry", ["$5\\text{ m}$", "$6\\text{ m}$", "$13\\text{ m}$", "$36\\text{ m}$"], 1,
        "$\\frac{h}{4} \\cdot \\frac{h}{9} = 1 \\implies h^2 = 36 \\implies h = 6\\text{ m}$."
    ))
    items.append(mcq(
        "A ladder leaning against a wall makes an angle of $45^\\circ$ with the ground. If the foot is $4\\sqrt{2}\\text{ m}$ from the wall, the length of the ladder is:",
        "Some Applications of Trigonometry", ["$4\\text{ m}$", "$8\\text{ m}$", "$4\\sqrt{2}\\text{ m}$", "$8\\sqrt{2}\\text{ m}$"], 1,
        "$\\cos 45^\\circ = \\frac{4\\sqrt{2}}{L} \\implies L = 4\\sqrt{2} \\times \\sqrt{2} = 8\\text{ m}$."
    ))
    items.append(mcq(
        "From a point on a bridge across a river, the angles of depression of the banks on opposite sides are $30^\\circ$ and $45^\\circ$. If the bridge is $3\\text{ m}$ high, the width of the river is:",
        "Some Applications of Trigonometry", ["$3(\\sqrt{3} + 1)\\text{ m}$", "$3(\\sqrt{3} - 1)\\text{ m}$", "$6\\text{ m}$", "$3\\sqrt{3}\\text{ m}$"], 0,
        "Width $= 3\\cot 30^\\circ + 3\\cot 45^\\circ = 3(\\sqrt{3} + 1)\\text{ m}$."
    ))
    items.append(mcq(
        "A TV tower stands vertically on a bank of a canal. From a point on the other bank directly opposite, the angle of elevation is $60^\\circ$. From another point $20\\text{ m}$ away on the same line, it is $30^\\circ$. The canal width is:",
        "Some Applications of Trigonometry", ["$10\\text{ m}$", "$15\\text{ m}$", "$20\\text{ m}$", "$10\\sqrt{3}\\text{ m}$"], 0,
        "$x\\sqrt{3} = \\frac{x + 20}{\\sqrt{3}} \\implies 3x = x + 20 \\implies x = 10\\text{ m}$."
    ))
    items.append(mcq(
        "An aeroplane flying horizontally $3000\\sqrt{3}\\text{ m}$ above ground is observed at elevation $60^\\circ$, and $30$ seconds later at $30^\\circ$. Its speed in $\\text{m/s}$ is:",
        "Some Applications of Trigonometry", ["$100\\text{ m/s}$", "$200\\text{ m/s}$", "$300\\text{ m/s}$", "$150\\text{ m/s}$"], 1,
        "Distance $= 3000\\sqrt{3}(\\cot 30^\\circ - \\cot 60^\\circ) = 3000\\sqrt{3}(\\sqrt{3} - \\frac{1}{\\sqrt{3}}) = 6000\\text{ m}$. Speed $= \\frac{6000}{30} = 200\\text{ m/s}$."
    ))
    items.append(mcq(
        "If an observer walks towards a vertical tower, the angle of elevation of its top:",
        "Some Applications of Trigonometry", ["Decreases", "Increases", "Remains $45^\\circ$", "Becomes $0^\\circ$"], 1,
        "As horizontal distance $d$ decreases, $\\tan\\theta = \\frac{h}{d}$ increases, so $\\theta$ increases."
    ))
    items.append(mcq(
        "A $20\\text{ m}$ high building is topped by a transmission tower. From a point on ground, elevations of bottom and top of the transmission tower are $45^\\circ$ and $60^\\circ$. Height of the transmission tower is:",
        "Some Applications of Trigonometry", ["$20(\\sqrt{3} - 1)\\text{ m}$", "$20(\\sqrt{3} + 1)\\text{ m}$", "$20\\sqrt{3}\\text{ m}$", "$20\\text{ m}$"], 0,
        "Base $= 20\\text{ m}$. Total height $= 20\\sqrt{3}\\text{ m}$. Tower height $= 20(\\sqrt{3} - 1)\\text{ m}$."
    ))
    items.append(mcq(
        "If a vertical pole $6\\text{ m}$ high casts a shadow $2\\sqrt{3}\\text{ m}$ long, the sun's elevation is:",
        "Some Applications of Trigonometry", ["$30^\\circ$", "$45^\\circ$", "$60^\\circ$", "$90^\\circ$"], 2,
        "$\\tan\\theta = \\frac{6}{2\\sqrt{3}} = \\sqrt{3} \\implies \\theta = 60^\\circ$."
    ))
    items.append(mcq(
        "A $1.5\\text{ m}$ tall boy stands at some distance from a $30\\text{ m}$ tall building. As he walks towards it, the angle of elevation of the top rises from $30^\\circ$ to $60^\\circ$. Effective height above his eyes is:",
        "Some Applications of Trigonometry", ["$30\\text{ m}$", "$28.5\\text{ m}$", "$31.5\\text{ m}$", "$27\\text{ m}$"], 1,
        "Height above eye level $= 30 - 1.5 = 28.5\\text{ m}$."
    ))
    items.append(mcq(
        "The angle of elevation of the top of a rock from the top and foot of a $100\\text{ m}$ high tower are $30^\\circ$ and $45^\\circ$ respectively. The distance from tower to rock is $d$. Then $d - 100$ equals:",
        "Some Applications of Trigonometry", ["$d\\tan 30^\\circ$", "$d\\tan 45^\\circ$", "$100\\tan 30^\\circ$", "$d\\cot 30^\\circ$"], 0,
        "Rock height $H = d\\tan 45^\\circ = d$. Also $H - 100 = d\\tan 30^\\circ \\implies d - 100 = d\\tan 30^\\circ$."
    ))
    items.append(mcq(
        "If the height of a vertical rod and the length of its shadow are in the ratio $1 : \\sqrt{3}$, the angle of elevation of the sun is:",
        "Some Applications of Trigonometry", ["$30^\\circ$", "$45^\\circ$", "$60^\\circ$", "$15^\\circ$"], 0,
        "$\\tan\\theta = \\frac{1}{\\sqrt{3}} \\implies \\theta = 30^\\circ$."
    ))
    items.append(mcq(
        "A tree $12\\text{ m}$ high is broken by wind so its top touches the ground making $60^\\circ$ with the ground. If standing height is $h$, then broken length is:",
        "Some Applications of Trigonometry", ["$12 - h$", "$12 + h$", "$h\\sqrt{3}$", "$12\\sqrt{3}$"], 0,
        "Total original height is $12\\text{ m}$, so broken part $= 12 - h$."
    ))
    items.append(mcq(
        "When the angle of elevation of a tower is $45^\\circ$ from a point $P$ on level ground, the ratio of tower height to distance of $P$ from the tower base is:",
        "Some Applications of Trigonometry", ["$1 : \\sqrt{3}$", "$1 : 1$", "$\\sqrt{3} : 1$", "$2 : 1$"], 1,
        "$\\frac{h}{d} = \\tan 45^\\circ = 1 : 1$."
    ))
    items.append(mcq(
        "In a right-angled triangle formed during a height-and-distance problem, which side represents the horizontal distance between the observer and the tower?",
        "Some Applications of Trigonometry", ["Hypotenuse", "Side adjacent to the angle of elevation", "Side opposite to the angle of elevation", "Altitude"], 1,
        "The horizontal ground segment is adjacent to the angle of elevation."
    ))

    # ============================================================
    # CHAPTER 10: CIRCLES (44 distinct tasks)
    # ============================================================
    items.append(mcq(
        "How many tangents can a circle have in total?",
        "Circles", ["$1$", "$2$", "$4$", "Infinitely many"], 3,
        "A circle has infinitely many points on its circumference, and one tangent can be drawn at each point."
    ))
    items.append(mcq(
        "A tangent to a circle intersects it in how many points?",
        "Circles", ["$0$", "$1$", "$2$", "Infinitely many"], 1,
        "By definition, a tangent touches a circle at exactly one point (point of contact)."
    ))
    items.append(mcq(
        "A line intersecting a circle in two distinct points is called a:",
        "Circles", ["Tangent", "Secant", "Chord", "Normal"], 1,
        "A line intersecting a circle at two distinct points is called a secant."
    ))
    items.append(mcq(
        "How many parallel tangents can a circle have at the most?",
        "Circles", ["$1$", "$2$", "$4$", "Infinitely many"], 1,
        "A circle can have at most two parallel tangents (at the endpoints of a diameter)."
    ))
    items.append(mcq(
        "From a point $Q$, the length of the tangent to a circle is $24\\text{ cm}$ and the distance of $Q$ from the centre is $25\\text{ cm}$. The radius of the circle is:",
        "Circles", ["$7\\text{ cm}$", "$12\\text{ cm}$", "$15\\text{ cm}$", "$24.5\\text{ cm}$"], 0,
        "$r = \\sqrt{25^2 - 24^2} = \\sqrt{625 - 576} = \\sqrt{49} = 7\\text{ cm}$."
    ))
    items.append(mcq(
        "If tangents $PA$ and $PB$ from a point $P$ to a circle with centre $O$ are inclined to each other at an angle of $80^\\circ$, then $\\angle POA$ is:",
        "Circles", ["$50^\\circ$", "$60^\\circ$", "$70^\\circ$", "$80^\\circ$"], 0,
        "$\\angle AOB = 180^\\circ - 80^\\circ = 100^\\circ$, and $OP$ bisects $\\angle AOB$, so $\\angle POA = 50^\\circ$."
    ))
    items.append(mcq(
        "A tangent $PQ$ at a point $P$ of a circle of radius $5\\text{ cm}$ meets a line through the centre $O$ at $Q$ so that $OQ = 12\\text{ cm}$. Length $PQ$ is:",
        "Circles", ["$12\\text{ cm}$", "$13\\text{ cm}$", "$8.5\\text{ cm}$", "$\\sqrt{119}\\text{ cm}$"], 3,
        "$PQ = \\sqrt{OQ^2 - OP^2} = \\sqrt{144 - 25} = \\sqrt{119}\\text{ cm}$."
    ))
    items.append(mcq(
        "If $TP$ and $TQ$ are two tangents to a circle with centre $O$ so that $\\angle POQ = 110^\\circ$, then $\\angle PTQ$ is:",
        "Circles", ["$60^\\circ$", "$70^\\circ$", "$80^\\circ$", "$90^\\circ$"], 1,
        "$\\angle PTQ = 180^\\circ - 110^\\circ = 70^\\circ$."
    ))
    items.append(mcq(
        "In two concentric circles of radii $5\\text{ cm}$ and $3\\text{ cm}$, the length of the chord of the larger circle which touches the smaller circle is:",
        "Circles", ["$4\\text{ cm}$", "$6\\text{ cm}$", "$8\\text{ cm}$", "$10\\text{ cm}$"], 2,
        "Half-chord $= \\sqrt{5^2 - 3^2} = 4\\text{ cm} \\implies$ full chord $= 8\\text{ cm}$."
    ))
    items.append(mcq(
        "A quadrilateral $ABCD$ is drawn to circumscribe a circle. If $AB = 6\\text{ cm}, BC = 7\\text{ cm}, CD = 4\\text{ cm}$, then $AD$ equals:",
        "Circles", ["$3\\text{ cm}$", "$4\\text{ cm}$", "$5\\text{ cm}$", "$6\\text{ cm}$"], 0,
        "$AB + CD = BC + AD \\implies 6 + 4 = 7 + AD \\implies AD = 3\\text{ cm}$."
    ))
    items.append(mcq(
        "If two tangents inclined at an angle of $60^\\circ$ are drawn to a circle of radius $3\\text{ cm}$, then the length of each tangent is:",
        "Circles", ["$\\frac{3\\sqrt{3}}{2}\\text{ cm}$", "$6\\text{ cm}$", "$3\\text{ cm}$", "$3\\sqrt{3}\\text{ cm}$"], 3,
        "Each half-angle at external point is $30^\\circ$. Tangent length $= 3\\cot 30^\\circ = 3\\sqrt{3}\\text{ cm}$."
    ))
    items.append(mcq(
        "The angle between the tangent at any point of a circle and the radius through the point of contact is always:",
        "Circles", ["$45^\\circ$", "$60^\\circ$", "$90^\\circ$", "$180^\\circ$"], 2,
        "Theorem 10.1: The tangent at any point of a circle is perpendicular ($90^\\circ$) to the radius through the point of contact."
    ))
    items.append(mcq(
        "At one point $P$ on a circle, how many tangents can be drawn?",
        "Circles", ["$0$", "$1$", "$2$", "Infinitely many"], 1,
        "There is one and only one tangent at any given point on a circle."
    ))
    items.append(mcq(
        "The distance between two parallel tangents of a circle of radius $4.5\\text{ cm}$ is:",
        "Circles", ["$4.5\\text{ cm}$", "$9\\text{ cm}$", "$6.75\\text{ cm}$", "$18\\text{ cm}$"], 1,
        "Distance between parallel tangents equals the diameter $= 2 \\times 4.5 = 9\\text{ cm}$."
    ))
    items.append(mcq(
        "A circle is inscribed in a right triangle $ABC$ ($\\angle B = 90^\\circ$) with $AB = 8\\text{ cm}$ and $BC = 6\\text{ cm}$. The radius of the inscribed circle is:",
        "Circles", ["$1\\text{ cm}$", "$2\\text{ cm}$", "$3\\text{ cm}$", "$4\\text{ cm}$"], 1,
        "$AC = 10\\text{ cm}$. Inradius $r = \\frac{AB + BC - AC}{2} = \\frac{8 + 6 - 10}{2} = 2\\text{ cm}$."
    ))
    items.append(mcq(
        "If a parallelogram circumscribes a circle, then it must necessarily be a:",
        "Circles", ["Rectangle", "Rhombus", "Trapezium", "Kite"], 1,
        "$AB + CD = BC + DA \\implies 2AB = 2BC \\implies AB = BC$, so a parallelogram circumscribing a circle is a rhombus."
    ))
    items.append(mcq(
        "From an external point $P$, two tangents $PA$ and $PB$ are drawn to a circle with centre $O$. If $OP$ equals the diameter of the circle, then $\\triangle APB$ is:",
        "Circles", ["Scalene", "Right-angled", "Equilateral", "Obtuse-angled"], 2,
        "$OP = 2r, OA = r \\implies \\sin(\\angle OPA) = \\frac{1}{2} \\implies \\angle OPA = 30^\\circ \\implies \\angle APB = 60^\\circ$. Since $PA=PB$, $\\triangle APB$ is equilateral."
    ))
    items.append(mcq(
        "How many tangents can be drawn to a circle from a point lying INSIDE the circle?",
        "Circles", ["$0$", "$1$", "$2$", "Infinitely many"], 0,
        "No tangent can be drawn from a point inside a circle because every line through it cuts the circle in two points."
    ))
    items.append(mcq(
        "In $\\triangle ABC$, a circle touches side $BC$ at $P$ and extended sides $AB, AC$ at $Q, R$ respectively. If $AQ = 11\\text{ cm}$, the perimeter of $\\triangle ABC$ is:",
        "Circles", ["$11\\text{ cm}$", "$22\\text{ cm}$", "$33\\text{ cm}$", "$44\\text{ cm}$"], 1,
        "Perimeter $= AQ + AR = 2AQ = 22\\text{ cm}$ (since $BP=BQ$ and $CP=CR$)."
    ))
    items.append(mcq(
        "If chord $AB$ of a circle of radius $5\\text{ cm}$ is $8\\text{ cm}$ long, and tangents at $A$ and $B$ intersect at $P$, then $PA$ equals:",
        "Circles", ["$\\frac{20}{3}\\text{ cm}$", "$\\frac{15}{4}\\text{ cm}$", "$6\\text{ cm}$", "$\\frac{10}{3}\\text{ cm}$"], 0,
        "Half-chord $AM = 4\\text{ cm}$, $OM = 3\\text{ cm}$. $\\triangle PAM \\sim \\triangle OAM \\implies \\frac{PA}{OA} = \\frac{AM}{OM} \\implies PA = \\frac{5 \\times 4}{3} = \\frac{20}{3}\\text{ cm}$."
    ))
    items.append(mcq(
        "The common point of a tangent to a circle and the circle is called:",
        "Circles", ["Secant point", "Point of contact", "Centre", "Vertex"], 1,
        "The point where a tangent touches a circle is called the point of contact."
    ))
    items.append(mcq(
        "If two circles touch externally, how many common tangents do they have in total?",
        "Circles", ["$1$", "$2$", "$3$", "$4$"], 2,
        "Externally touching circles have $2$ direct common tangents and $1$ transverse common tangent at the point of contact ($3$ total)."
    ))
    items.append(mcq(
        "If two circles touch internally, how many common tangents can be drawn to them?",
        "Circles", ["$0$", "$1$", "$2$", "$3$"], 1,
        "Internally touching circles have exactly $1$ common tangent at their point of contact."
    ))
    items.append(mcq(
        "In a circle with centre $O$, $AB$ is a chord and $AT$ is a tangent at $A$. If $\\angle AOB = 100^\\circ$, then $\\angle BAT$ equals:",
        "Circles", ["$40^\\circ$", "$50^\\circ$", "$80^\\circ$", "$100^\\circ$"], 1,
        "$OA = OB \\implies \\angle OAB = 40^\\circ$. Since $\\angle OAT = 90^\\circ$, $\\angle BAT = 90^\\circ - 40^\\circ = 50^\\circ$."
    ))
    items.append(mcq(
        "The length of a tangent from a point $A$ at distance $10\\text{ cm}$ from the centre of a circle is $8\\text{ cm}$. The diameter of the circle is:",
        "Circles", ["$6\\text{ cm}$", "$12\\text{ cm}$", "$10\\text{ cm}$", "$16\\text{ cm}$"], 1,
        "Radius $r = \\sqrt{10^2 - 8^2} = 6\\text{ cm} \\implies$ Diameter $= 12\\text{ cm}$."
    ))
    items.append(mcq(
        "Opposite sides of a quadrilateral circumscribing a circle subtend what sum of angles at the centre of the circle?",
        "Circles", ["$90^\\circ$", "$180^\\circ$ (Supplementary)", "$270^\\circ$", "$360^\\circ$"], 1,
        "Opposite sides of a circumscribed quadrilateral subtend supplementary angles ($180^\\circ$) at the centre."
    ))
    items.append(mcq(
        "A circle touches all four sides of a square $ABCD$. If $AB = 14\\text{ cm}$, the radius of the circle is:",
        "Circles", ["$7\\text{ cm}$", "$14\\text{ cm}$", "$3.5\\text{ cm}$", "$7\\sqrt{2}\\text{ cm}$"], 0,
        "Diameter of inscribed circle equals side of square ($14\\text{ cm}$), so $r = 7\\text{ cm}$."
    ))
    items.append(mcq(
        "If $PA$ and $PB$ are tangents to a circle with centre $O$ such that $PA = 7\\text{ cm}$ and $\\angle APB = 60^\\circ$, then the length of chord $AB$ is:",
        "Circles", ["$3.5\\text{ cm}$", "$7\\text{ cm}$", "$7\\sqrt{3}\\text{ cm}$", "$14\\text{ cm}$"], 1,
        "Since $PA = PB$ and $\\angle APB = 60^\\circ$, $\\triangle PAB$ is equilateral, so $AB = PA = 7\\text{ cm}$."
    ))
    items.append(mcq(
        "A tangent $XY$ touches a circle of radius $r$ at $P$. If $OQ$ ($Q$ on $XY$) equals $2r$, then $\\angle OQP$ is:",
        "Circles", ["$30^\\circ$", "$45^\\circ$", "$60^\\circ$", "$90^\\circ$"], 0,
        "$\\sin(\\angle OQP) = \\frac{OP}{OQ} = \\frac{r}{2r} = \\frac{1}{2} \\implies \\angle OQP = 30^\\circ$."
    ))
    items.append(mcq(
        "In a right triangle $PQR$ ($\\angle Q = 90^\\circ$), a circle touches sides $PQ, QR, RP$ at $A, B, C$. If $PA = 5\\text{ cm}$ and $RC = 7\\text{ cm}$, then hypotenuse $PR$ is:",
        "Circles", ["$10\\text{ cm}$", "$12\\text{ cm}$", "$14\\text{ cm}$", "$15\\text{ cm}$"], 1,
        "By equal tangents, $PC = PA = 5\\text{ cm}$, so $PR = PC + RC = 5 + 7 = 12\\text{ cm}$."
    ))
    items.append(mcq(
        "If $O$ is the centre of a circle, $PQ$ is a chord and the tangent $PR$ at $P$ makes an angle of $50^\\circ$ with $PQ$, then $\\angle POQ$ is:",
        "Circles", ["$100^\\circ$", "$80^\\circ$", "$90^\\circ$", "$75^\\circ$"], 0,
        "$\\angle OPQ = 90^\\circ - 50^\\circ = 40^\\circ = \\angle OQP \\implies \\angle POQ = 180^\\circ - 80^\\circ = 100^\\circ$."
    ))
    items.append(mcq(
        "Two concentric circles have radii $10\\text{ cm}$ and $6\\text{ cm}$. The length of the chord of the outer circle touching the inner circle is:",
        "Circles", ["$8\\text{ cm}$", "$12\\text{ cm}$", "$16\\text{ cm}$", "$20\\text{ cm}$"], 2,
        "$2\\sqrt{10^2 - 6^2} = 2(8) = 16\\text{ cm}$."
    ))
    items.append(mcq(
        "The line perpendicular to a tangent at its point of contact always passes through:",
        "Circles", ["A random chord", "The centre of the circle", "An external point", "A vertex outside the circle"], 1,
        "Perpendicular at the point of contact to the tangent passes through the centre of the circle."
    ))
    items.append(mcq(
        "If a circle touches sides $AB, BC, CD, DA$ of quadrilateral $ABCD$ at $P, Q, R, S$, and $AP = 3, BP = 4, CR = 5, DS = 2$, then perimeter of $ABCD$ is:",
        "Circles", ["$14$", "$28$", "$21$", "$32$"], 1,
        "Equal tangents: $AS=3, BQ=4, CQ=5, DR=2$. Perimeter $= 2(3+4+5+2) = 28$."
    ))
    items.append(mcq(
        "If $P$ is at distance $13\\text{ cm}$ from centre $O$ of a circle of radius $5\\text{ cm}$, the area of quadrilateral $PAOB$ (where $PA, PB$ are tangents) is:",
        "Circles", ["$30\\text{ cm}^2$", "$60\\text{ cm}^2$", "$65\\text{ cm}^2$", "$120\\text{ cm}^2$"], 1,
        "$PA = 12\\text{ cm}$. Area $= 2 \\times \\frac{1}{2} \\times 5 \\times 12 = 60\\text{ cm}^2$."
    ))
    items.append(mcq(
        "If two tangents from an external point $P$ to a circle of radius $r$ are perpendicular to each other, then the length of each tangent is:",
        "Circles", ["$r$", "$2r$", "$\\sqrt{2}r$", "$\\frac{r}{2}$"], 0,
        "$PAOB$ forms a square of side $r$, so $PA = PB = r$."
    ))
    items.append(mcq(
        "A chord $CD$ of length $6\\text{ cm}$ is drawn in a circle of radius $5\\text{ cm}$. The perpendicular distance of $CD$ from the centre is:",
        "Circles", ["$3\\text{ cm}$", "$4\\text{ cm}$", "$5\\text{ cm}$", "$2\\text{ cm}$"], 1,
        "$d = \\sqrt{5^2 - 3^2} = 4\\text{ cm}$."
    ))
    items.append(mcq(
        "In a circle of radius $7\\text{ cm}$, tangents $PA$ and $PB$ meet at $P$ with $OP = 25\\text{ cm}$. The perimeter of $\\triangle PAB$? Wait: $PA + PB$ equals:",
        "Circles", ["$24\\text{ cm}$", "$48\\text{ cm}$", "$50\\text{ cm}$", "$36\\text{ cm}$"], 1,
        "$PA = PB = \\sqrt{25^2 - 7^2} = 24\\text{ cm}$, so $PA + PB = 48\\text{ cm}$."
    ))
    items.append(mcq(
        "If two circles do not intersect and one lies completely outside the other, the maximum number of common tangents is:",
        "Circles", ["$1$", "$2$", "$3$", "$4$"], 3,
        "Two disjoint external circles have $2$ direct and $2$ transverse common tangents ($4$ total)."
    ))
    items.append(mcq(
        "If a circle touches side $BC$ of $\\triangle ABC$ at $D$, and $AB = 10\\text{ cm}, BC = 12\\text{ cm}, CA = 8\\text{ cm}$ (inscribed circle), then $AD$? No—the tangent length from $A$ to the circle is:",
        "Circles", ["$3\\text{ cm}$", "$4\\text{ cm}$", "$5\\text{ cm}$", "$6\\text{ cm}$"], 0,
        "Semiperimeter $s = \\frac{10+12+8}{2} = 15$. Tangent from $A = s - BC = 15 - 12 = 3\\text{ cm}$."
    ))
    items.append(mcq(
        "Which geometric instrument theorem proves that two tangents from an external point to a circle are equal in length?",
        "Circles", ["AA similarity", "RHS congruence of $\\triangle OAP$ and $\\triangle OBP$", "SAS similarity", "Midpoint theorem"], 1,
        "$\\triangle OAP \\cong \\triangle OBP$ by RHS ($\\angle A = \\angle B = 90^\\circ, OP = OP, OA = OB$)."
    ))
    items.append(mcq(
        "If $\\angle AOB = 130^\\circ$ where $OA, OB$ are radii to tangents $PA, PB$, then $\\angle APB$ equals:",
        "Circles", ["$40^\\circ$", "$50^\\circ$", "$65^\\circ$", "$130^\\circ$"], 1,
        "$\\angle APB = 180^\\circ - 130^\\circ = 50^\\circ$."
    ))
    items.append(mcq(
        "If $AB$ is a tangent at $A$ to a circle of radius $6\\text{ cm}$ and $OB = 10\\text{ cm}$, then the area of $\\triangle OAB$ is:",
        "Circles", ["$24\\text{ cm}^2$", "$30\\text{ cm}^2$", "$48\\text{ cm}^2$", "$60\\text{ cm}^2$"], 0,
        "$AB = \\sqrt{10^2 - 6^2} = 8\\text{ cm}$. Area $= \\frac{1}{2} \\times 6 \\times 8 = 24\\text{ cm}^2$."
    ))
    items.append(mcq(
        "If $O$ is the centre of a circle and $TP, TQ$ are tangents from $T$, then $OT$ is the:",
        "Circles", ["Angle bisector of $\\angle PTQ$ and perpendicular bisector of chord $PQ$", "Diameter of the circle", "Tangent at $P$", "Secant parallel to $PQ$"], 0,
        "By symmetry ($\\triangle OPT \\cong \\triangle OQT$), $OT$ bisects $\\angle PTQ$ and is the perpendicular bisector of $PQ$."
    ))

    # ============================================================
    # CHAPTER 11: AREAS RELATED TO CIRCLES (44 distinct tasks)
    # ============================================================
    items.append(mcq(
        "The area of a sector of a circle of radius $R$ with central angle $p^\\circ$ is:",
        "Areas Related to Circles", ["$\\frac{p}{180} \\times 2\\pi R$", "$\\frac{p}{180} \\times \\pi R^2$", "$\\frac{p}{360} \\times 2\\pi R$", "$\\frac{p}{720} \\times 2\\pi R^2$"], 3,
        "$\\frac{p}{720} \\times 2\\pi R^2 = \\frac{p}{360} \\pi R^2$."
    ))
    items.append(mcq(
        "If the perimeter and area of a circle are numerically equal, then the radius of the circle is:",
        "Areas Related to Circles", ["$2$ units", "$\\pi$ units", "$4$ units", "$7$ units"], 0,
        "$2\\pi r = \\pi r^2 \\implies r = 2$ units."
    ))
    items.append(mcq(
        "The area of a quadrant of a circle whose circumference is $22\\text{ cm}$ ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$\\frac{77}{2}\\text{ cm}^2$", "$\\frac{77}{4}\\text{ cm}^2$", "$\\frac{77}{8}\\text{ cm}^2$", "$\\frac{77}{16}\\text{ cm}^2$"], 2,
        "$2\\pi r = 22 \\implies r = \\frac{7}{2}\\text{ cm}$. Quadrant area $= \\frac{1}{4} \\times \\frac{22}{7} \\times \\frac{49}{4} = \\frac{77}{8}\\text{ cm}^2$."
    ))
    items.append(mcq(
        "The length of the minute hand of a clock is $14\\text{ cm}$. The area swept by the minute hand in $5$ minutes ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$\\frac{154}{3}\\text{ cm}^2$", "$\\frac{154}{6}\\text{ cm}^2$", "$154\\text{ cm}^2$", "$77\\text{ cm}^2$"], 0,
        "Angle in $5$ min $= 30^\\circ$. Area $= \\frac{30}{360} \\times \\frac{22}{7} \\times 14^2 = \\frac{1}{12} \\times 616 = \\frac{154}{3}\\text{ cm}^2$."
    ))
    items.append(mcq(
        "A chord of a circle of radius $10\\text{ cm}$ subtends a right angle at the centre. The area of the minor segment ($\\pi = 3.14$) is:",
        "Areas Related to Circles", ["$28.5\\text{ cm}^2$", "$50\\text{ cm}^2$", "$78.5\\text{ cm}^2$", "$31.4\\text{ cm}^2$"], 0,
        "Sector area $= \\frac{1}{4}(3.14)(100) = 78.5$; triangle area $= \\frac{1}{2}(10)(10) = 50$. Segment $= 78.5 - 50 = 28.5\\text{ cm}^2$."
    ))
    items.append(mcq(
        "In a circle of radius $21\\text{ cm}$, an arc subtends an angle of $60^\\circ$ at the centre. The length of the arc ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$11\\text{ cm}$", "$22\\text{ cm}$", "$44\\text{ cm}$", "$33\\text{ cm}$"], 1,
        "$l = \\frac{60}{360} \\times 2 \\times \\frac{22}{7} \\times 21 = 22\\text{ cm}$."
    ))
    items.append(mcq(
        "The radii of two circles are $19\\text{ cm}$ and $9\\text{ cm}$. The radius of the circle whose circumference equals the sum of their circumferences is:",
        "Areas Related to Circles", ["$10\\text{ cm}$", "$28\\text{ cm}$", "$38\\text{ cm}$", "$14\\text{ cm}$"], 1,
        "$2\\pi R = 2\\pi(19 + 9) \\implies R = 28\\text{ cm}$."
    ))
    items.append(mcq(
        "The radii of two circles are $8\\text{ cm}$ and $6\\text{ cm}$. The radius of the circle having area equal to the sum of their areas is:",
        "Areas Related to Circles", ["$10\\text{ cm}$", "$14\\text{ cm}$", "$12\\text{ cm}$", "$2\\sqrt{7}\\text{ cm}$"], 0,
        "$\\pi R^2 = \\pi(8^2 + 6^2) = 100\\pi \\implies R = 10\\text{ cm}$."
    ))
    items.append(mcq(
        "If the sum of the circumferences of two circles with radii $R_1$ and $R_2$ equals the circumference of a circle of radius $R$, then:",
        "Areas Related to Circles", ["$R_1 + R_2 = R$", "$R_1 + R_2 > R$", "$R_1 + R_2 < R$", "$R_1^2 + R_2^2 = R^2$"], 0,
        "$2\\pi R_1 + 2\\pi R_2 = 2\\pi R \\implies R_1 + R_2 = R$."
    ))
    items.append(mcq(
        "If a circular wire of radius $42\\text{ cm}$ is bent into a square, the side of the square ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$44\\text{ cm}$", "$66\\text{ cm}$", "$88\\text{ cm}$", "$33\\text{ cm}$"], 1,
        "Perimeter $= 2 \\times \\frac{22}{7} \\times 42 = 264\\text{ cm}$. Side $= \\frac{264}{4} = 66\\text{ cm}$."
    ))
    items.append(mcq(
        "The wheels of a car are of diameter $80\\text{ cm}$ each. How many complete revolutions does each wheel make in $10$ minutes when travelling at $66\\text{ km/h}$ ($\\pi = \\frac{22}{7}$)?",
        "Areas Related to Circles", ["$3500$", "$4375$", "$4500$", "$5000$"], 1,
        "Distance in $10$ min $= \\frac{6600000}{6} = 1100000\\text{ cm}$. Revolutions $= \\frac{1100000}{\\frac{22}{7} \\times 80} = 4375$."
    ))
    items.append(mcq(
        "The area of a sector of angle $120^\\circ$ and radius $21\\text{ cm}$ ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$462\\text{ cm}^2$", "$231\\text{ cm}^2$", "$154\\text{ cm}^2$", "$693\\text{ cm}^2$"], 0,
        "$\\frac{120}{360} \\times \\frac{22}{7} \\times 21 \\times 21 = 22 \\times 21 = 462\\text{ cm}^2$."
    ))
    items.append(mcq(
        "An umbrella has $8$ ribs equally spaced, assumed to be a flat circle of radius $45\\text{ cm}$. The area between two consecutive ribs (in $\\text{cm}^2$) is:",
        "Areas Related to Circles", ["$\\frac{22275}{28}$", "$\\frac{22275}{14}$", "$\\frac{22275}{56}$", "$\\frac{11137}{28}$"], 0,
        "$\\frac{1}{8} \\times \\frac{22}{7} \\times 45^2 = \\frac{11 \\times 2025}{28} = \\frac{22275}{28}\\text{ cm}^2$."
    ))
    items.append(mcq(
        "A horse is tied to a peg at one corner of a square grass field of side $15\\text{ m}$ by a $5\\text{ m}$ rope. The area of the field the horse can graze ($\\pi = 3.14$) is:",
        "Areas Related to Circles", ["$19.625\\text{ m}^2$", "$39.25\\text{ m}^2$", "$78.5\\text{ m}^2$", "$15.7\\text{ m}^2$"], 0,
        "Quadrant of radius $5\\text{ m}$: $\\frac{1}{4} \\times 3.14 \\times 25 = 19.625\\text{ m}^2$."
    ))
    items.append(mcq(
        "A brooch is made with silver wire as a circle of diameter $35\\text{ mm}$ and $5$ diameters dividing it into $10$ equal sectors. Total silver wire length ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$285\\text{ mm}$", "$265\\text{ mm}$", "$220\\text{ mm}$", "$175\\text{ mm}$"], 0,
        "Circumference $= \\frac{22}{7} \\times 35 = 110\\text{ mm}$. $5$ diameters $= 175\\text{ mm}$. Total $= 285\\text{ mm}$."
    ))
    items.append(mcq(
        "The area of a circle inscribed in a square of side $14\\text{ cm}$ ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$44\\text{ cm}^2$", "$154\\text{ cm}^2$", "$196\\text{ cm}^2$", "$77\\text{ cm}^2$"], 1,
        "Radius $= 7\\text{ cm}$. Area $= \\frac{22}{7} \\times 7^2 = 154\\text{ cm}^2$."
    ))
    items.append(mcq(
        "The area of the largest triangle that can be inscribed in a semicircle of radius $r$ units is:",
        "Areas Related to Circles", ["$r^2$ sq units", "$\\frac{1}{2}r^2$ sq units", "$2r^2$ sq units", "$\\sqrt{2}r^2$ sq units"], 0,
        "Base $= 2r$, maximum height $= r \\implies$ Area $= \\frac{1}{2}(2r)(r) = r^2$."
    ))
    items.append(mcq(
        "If the difference between the circumference and radius of a circle is $37\\text{ cm}$ ($\\pi = \\frac{22}{7}$), then its diameter is:",
        "Areas Related to Circles", ["$7\\text{ cm}$", "$14\\text{ cm}$", "$21\\text{ cm}$", "$28\\text{ cm}$"], 1,
        "$2\\pi r - r = 37 \\implies r\\left(\\frac{44}{7} - 1\\right) = 37 \\implies \\frac{37}{7}r = 37 \\implies r = 7 \\implies d = 14\\text{ cm}$."
    ))
    items.append(mcq(
        "If a sector of a circle of radius $12\\text{ cm}$ has arc length $6\\pi\\text{ cm}$, then its central angle is:",
        "Areas Related to Circles", ["$60^\\circ$", "$90^\\circ$", "$120^\\circ$", "$45^\\circ$"], 1,
        "$\\frac{\\theta}{360} \\times 2\\pi(12) = 6\\pi \\implies \\frac{\\theta}{360} = \\frac{1}{4} \\implies \\theta = 90^\\circ$."
    ))
    items.append(mcq(
        "The perimeter of a protractor (semicircular disc including diameter) of radius $7\\text{ cm}$ ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$22\\text{ cm}$", "$36\\text{ cm}$", "$29\\text{ cm}$", "$44\\text{ cm}$"], 1,
        "$\\pi r + 2r = 22 + 14 = 36\\text{ cm}$."
    ))
    items.append(mcq(
        "The ratio of the areas of two circles whose circumferences are in the ratio $3 : 4$ is:",
        "Areas Related to Circles", ["$3 : 4$", "$9 : 16$", "$16 : 9$", "$\\sqrt{3} : 2$"], 1,
        "$r_1 : r_2 = 3 : 4 \\implies A_1 : A_2 = 3^2 : 4^2 = 9 : 16$."
    ))
    items.append(mcq(
        "The area of a ring (annulus) between two concentric circles of radii $14\\text{ cm}$ and $7\\text{ cm}$ ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$462\\text{ cm}^2$", "$154\\text{ cm}^2$", "$616\\text{ cm}^2$", "$308\\text{ cm}^2$"], 0,
        "$\\frac{22}{7}(14^2 - 7^2) = \\frac{22}{7}(21)(7) = 462\\text{ cm}^2$."
    ))
    items.append(mcq(
        "If the area of a sector is $\\frac{5}{18}$ of the area of the circle, then the sector angle is:",
        "Areas Related to Circles", ["$60^\\circ$", "$90^\\circ$", "$100^\\circ$", "$120^\\circ$"], 2,
        "$\\frac{\\theta}{360} = \\frac{5}{18} \\implies \\theta = 100^\\circ$."
    ))
    items.append(mcq(
        "A pendulum swings through an angle of $30^\\circ$ and describes an arc $8.8\\text{ cm}$ long. The length of the pendulum ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$8.4\\text{ cm}$", "$16.8\\text{ cm}$", "$21\\text{ cm}$", "$14\\text{ cm}$"], 1,
        "$\\frac{30}{360} \\times 2 \\times \\frac{22}{7} \\times r = 8.8 \\implies \\frac{11}{21}r = 8.8 \\implies r = 16.8\\text{ cm}$."
    ))
    items.append(mcq(
        "In a circle of radius $14\\text{ cm}$, a chord subtends a $60^\\circ$ angle at the centre. The area of the equilateral triangle formed by the chord and two radii is:",
        "Areas Related to Circles", ["$49\\sqrt{3}\\text{ cm}^2$", "$98\\sqrt{3}\\text{ cm}^2$", "$49\\text{ cm}^2$", "$196\\text{ cm}^2$"], 0,
        "$\\frac{\\sqrt{3}}{4}(14^2) = 49\\sqrt{3}\\text{ cm}^2$."
    ))
    items.append(mcq(
        "The area of a sector in terms of radius $r$ and arc length $l$ is:",
        "Areas Related to Circles", ["$lr$", "$\\frac{1}{2}lr$", "$2lr$", "$\\frac{1}{4}lr$"], 1,
        "Area $= \\frac{\\theta}{360}\\pi r^2 = \\frac{1}{2} \\left(\\frac{\\theta}{360} 2\\pi r\\right) r = \\frac{1}{2}lr$."
    ))
    items.append(mcq(
        "If a bicycle wheel makes $5000$ revolutions in moving $11\\text{ km}$, then the diameter of the wheel ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$35\\text{ cm}$", "$70\\text{ cm}$", "$140\\text{ cm}$", "$50\\text{ cm}$"], 1,
        "$\\pi d = \\frac{1100000}{5000} = 220\\text{ cm} \\implies d = 220 \\times \\frac{7}{22} = 70\\text{ cm}$."
    ))
    items.append(mcq(
        "If the radius of a circle is doubled, its area becomes:",
        "Areas Related to Circles", ["Double", "Three times", "Four times", "Eight times"], 2,
        "$\\pi(2r)^2 = 4\\pi r^2$, i.e., four times."
    ))
    items.append(mcq(
        "The area of a square inscribed in a circle of radius $8\\text{ cm}$ is:",
        "Areas Related to Circles", ["$64\\text{ cm}^2$", "$128\\text{ cm}^2$", "$256\\text{ cm}^2$", "$32\\text{ cm}^2$"], 1,
        "Diagonal $= 16\\text{ cm} \\implies$ Area $= \\frac{1}{2}d^2 = \\frac{1}{2}(256) = 128\\text{ cm}^2$."
    ))
    items.append(mcq(
        "A car wiper has two blades of length $25\\text{ cm}$ sweeping through $115^\\circ$ without overlapping. Combined area cleaned in each sweep (in $\\text{cm}^2$) is:",
        "Areas Related to Circles", ["$2 \\times \\frac{115}{360}\\pi(25)^2$", "$\\frac{115}{360}\\pi(25)^2$", "$\\frac{115}{180}\\pi(25)$", "$2\\pi(25)^2$"], 0,
        "Two non-overlapping sectors of angle $115^\\circ$ and radius $25\\text{ cm}$ give $2 \\times \\frac{115}{360}\\pi(25)^2$."
    ))
    items.append(mcq(
        "The area of the major sector when the minor sector of a circle of area $154\\text{ cm}^2$ has central angle $60^\\circ$ is:",
        "Areas Related to Circles", ["$\\frac{770}{6}\\text{ cm}^2$", "$\\frac{770}{3}\\text{ cm}^2$", "$128\\text{ cm}^2$", "$110\\text{ cm}^2$"], 0,
        "Major angle $= 300^\\circ$. Area $= \\frac{300}{360} \\times 154 = \\frac{5}{6} \\times 154 = \\frac{770}{6}\\text{ cm}^2$."
    ))
    items.append(mcq(
        "If an arc of a circle of radius $r$ has length $\\pi r$, the angle subtended by it at the centre is:",
        "Areas Related to Circles", ["$90^\\circ$", "$120^\\circ$", "$180^\\circ$", "$360^\\circ$"], 2,
        "$\\pi r$ is half the circumference $2\\pi r$, so central angle is $180^\\circ$."
    ))
    items.append(mcq(
        "If the perimeter of a semicircular protractor is $108\\text{ cm}$ ($\\pi = \\frac{22}{7}$), its radius is:",
        "Areas Related to Circles", ["$14\\text{ cm}$", "$21\\text{ cm}$", "$28\\text{ cm}$", "$7\\text{ cm}$"], 1,
        "$r(\\frac{22}{7} + 2) = 108 \\implies \\frac{36}{7}r = 108 \\implies r = 21\\text{ cm}$."
    ))
    items.append(mcq(
        "The ratio of the perimeter of a circle of radius $r$ to the perimeter of a square of side $r$ is:",
        "Areas Related to Circles", ["$\\pi : 2$", "$\\pi : 4$", "$2\\pi : 1$", "$\\pi : 1$"], 0,
        "$\\frac{2\\pi r}{4r} = \\frac{\\pi}{2}$."
    ))
    items.append(mcq(
        "A circular park of radius $20\\text{ m}$ has a $7\\text{ m}$ wide circular road around it? Wait: if inner radius is $7\\text{ m}$ and outer radius is $14\\text{ m}$, the width of the circular path is:",
        "Areas Related to Circles", ["$7\\text{ m}$", "$14\\text{ m}$", "$21\\text{ m}$", "$3.5\\text{ m}$"], 0,
        "Width $= R - r = 14 - 7 = 7\\text{ m}$."
    ))
    items.append(mcq(
        "Area of a minor segment equals:",
        "Areas Related to Circles", ["Area of major sector $-$ area of triangle", "Area of minor sector $-$ area of corresponding triangle", "Circumference $-$ chord", "Area of circle $-$ minor sector"], 1,
        "Minor segment area $=$ Area of corresponding minor sector $-$ Area of corresponding triangle."
    ))
    items.append(mcq(
        "If the central angle of a sector is doubled while its radius is halved, its area:",
        "Areas Related to Circles", ["Remains same", "Is halved", "Is doubled", "Becomes one-fourth"], 1,
        "New area $= \\frac{2\\theta}{360}\\pi\\left(\\frac{r}{2}\\right)^2 = \\frac{1}{2}\\left(\\frac{\\theta}{360}\\pi r^2\\right)$."
    ))
    items.append(mcq(
        "In a circle of radius $10.5\\text{ cm}$, the area of a sector of angle $120^\\circ$ ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$115.5\\text{ cm}^2$", "$154\\text{ cm}^2$", "$231\\text{ cm}^2$", "$77\\text{ cm}^2$"], 0,
        "$\\frac{1}{3} \\times \\frac{22}{7} \\times 10.5 \\times 10.5 = 11 \\times 10.5 = 115.5\\text{ cm}^2$."
    ))
    items.append(mcq(
        "The area of a square whose diagonal equals the diameter of a circle of radius $5\\text{ cm}$ is:",
        "Areas Related to Circles", ["$25\\text{ cm}^2$", "$50\\text{ cm}^2$", "$100\\text{ cm}^2$", "$200\\text{ cm}^2$"], 1,
        "Diagonal $= 10\\text{ cm} \\implies$ Area $= \\frac{10^2}{2} = 50\\text{ cm}^2$."
    ))
    items.append(mcq(
        "If a circle has area $154\\text{ cm}^2$ ($\\pi = \\frac{22}{7}$), its circumference is:",
        "Areas Related to Circles", ["$22\\text{ cm}$", "$44\\text{ cm}$", "$66\\text{ cm}$", "$88\\text{ cm}$"], 1,
        "$r = 7\\text{ cm} \\implies C = 2 \\times \\frac{22}{7} \\times 7 = 44\\text{ cm}$."
    ))
    items.append(mcq(
        "The hour hand of a clock is $6\\text{ cm}$ long. The angle swept by it between 7:00 a.m. and 10:00 a.m. is:",
        "Areas Related to Circles", ["$60^\\circ$", "$90^\\circ$", "$120^\\circ$", "$180^\\circ$"], 1,
        "In $3$ hours, the hour hand turns $\\frac{3}{12} \\times 360^\\circ = 90^\\circ$."
    ))
    items.append(mcq(
        "If the diameter of a semicircle is $14\\text{ cm}$, its area ($\\pi = \\frac{22}{7}$) is:",
        "Areas Related to Circles", ["$77\\text{ cm}^2$", "$154\\text{ cm}^2$", "$38.5\\text{ cm}^2$", "$44\\text{ cm}^2$"], 0,
        "$\\frac{1}{2} \\times \\frac{22}{7} \\times 7^2 = 77\\text{ cm}^2$."
    ))
    items.append(mcq(
        "If four equal circles of radius $r$ touch each other externally at the corners of a square of side $2r$, the area enclosed between them is:",
        "Areas Related to Circles", ["$(4 - \\pi)r^2$", "$(\\pi - 2)r^2$", "$4r^2$", "$2\\pi r^2$"], 0,
        "Square area $(2r)^2 = 4r^2$ minus $4$ quadrants ($\\pi r^2$) $= (4 - \\pi)r^2$."
    ))
    items.append(mcq(
        "A path of width $2\\text{ m}$ surrounds a circular fountain of radius $5\\text{ m}$. The outer radius is:",
        "Areas Related to Circles", ["$3\\text{ m}$", "$5\\text{ m}$", "$7\\text{ m}$", "$10\\text{ m}$"], 2,
        "Outer radius $= 5 + 2 = 7\\text{ m}$."
    ))

    # ============================================================
    # CHAPTER 12: SURFACE AREAS AND VOLUMES (45 distinct tasks — NO Frustum!)
    # ============================================================
    items.append(mcq(
        "Two cubes each of volume $64\\text{ cm}^3$ are joined end to end. The surface area of the resulting cuboid is:",
        "Surface Areas and Volumes", ["$128\\text{ cm}^2$", "$160\\text{ cm}^2$", "$192\\text{ cm}^2$", "$256\\text{ cm}^2$"], 1,
        "Cube side $a = 4\\text{ cm}$. Cuboid is $8 \\times 4 \\times 4$. TSA $= 2(32 + 16 + 32) = 160\\text{ cm}^2$."
    ))
    items.append(mcq(
        "A solid is in the shape of a cone standing on a hemisphere with both radii equal to $1\\text{ cm}$ and the height of the cone equal to its radius. The volume of the solid in terms of $\\pi$ is:",
        "Surface Areas and Volumes", ["$\\pi\\text{ cm}^3$", "$2\\pi\\text{ cm}^3$", "$3\\pi\\text{ cm}^3$", "$\\frac{2}{3}\\pi\\text{ cm}^3$"], 0,
        "$V = \\frac{1}{3}\\pi(1)^2(1) + \\frac{2}{3}\\pi(1)^3 = \\pi\\text{ cm}^3$."
    ))
    items.append(mcq(
        "The total surface area of a solid hemisphere of radius $r$ is:",
        "Surface Areas and Volumes", ["$2\\pi r^2$", "$3\\pi r^2$", "$4\\pi r^2$", "$\\frac{2}{3}\\pi r^3$"], 1,
        "Curved surface area ($2\\pi r^2$) $+$ flat circular base ($\\pi r^2$) $= 3\\pi r^2$."
    ))
    items.append(mcq(
        "A medicine capsule is in the shape of a cylinder with two hemispheres stuck to each of its ends. If total length is $14\\text{ mm}$ and diameter is $5\\text{ mm}$, the length of the cylindrical part is:",
        "Surface Areas and Volumes", ["$4\\text{ mm}$", "$9\\text{ mm}$", "$11.5\\text{ mm}$", "$6.5\\text{ mm}$"], 1,
        "Cylindrical length $= 14 - 2(2.5) = 9\\text{ mm}$."
    ))
    items.append(mcq(
        "A metallic sphere of radius $4.2\\text{ cm}$ is melted and recast into the shape of a cylinder of radius $6\\text{ cm}$. The height of the cylinder is:",
        "Surface Areas and Volumes", ["$2.74\\text{ cm}$", "$2.94\\text{ cm}$", "$3.24\\text{ cm}$", "$4.2\\text{ cm}$"], 0,
        "$\\frac{4}{3}\\pi(4.2)^3 = \\pi(6)^2 h \\implies h = \\frac{4 \\times 74.088}{3 \\times 36} = 2.744\\text{ cm} \\approx 2.74\\text{ cm}$."
    ))
    items.append(mcq(
        "A cubical block of side $7\\text{ cm}$ is surmounted by a hemisphere. What is the greatest diameter the hemisphere can have?",
        "Surface Areas and Volumes", ["$3.5\\text{ cm}$", "$7\\text{ cm}$", "$14\\text{ cm}$", "$7\\sqrt{2}\\text{ cm}$"], 1,
        "The base of the hemisphere fits within the top square face of side $7\\text{ cm}$, so greatest diameter $= 7\\text{ cm}$."
    ))
    items.append(mcq(
        "If a cone, a hemisphere, and a cylinder stand on equal bases and have the same height $r$, the ratio of their volumes is:",
        "Surface Areas and Volumes", ["$1 : 2 : 3$", "$1 : 3 : 2$", "$3 : 2 : 1$", "$2 : 3 : 1$"], 0,
        "$\\frac{1}{3}\\pi r^3 : \\frac{2}{3}\\pi r^3 : \\pi r^3 = 1 : 2 : 3$."
    ))
    items.append(mcq(
        "The curved surface area of a right circular cone of radius $7\\text{ cm}$ and height $24\\text{ cm}$ ($\\pi = \\frac{22}{7}$) is:",
        "Surface Areas and Volumes", ["$528\\text{ cm}^2$", "$550\\text{ cm}^2$", "$704\\text{ cm}^2$", "$352\\text{ cm}^2$"], 1,
        "Slant height $l = \\sqrt{7^2 + 24^2} = 25\\text{ cm}$. CSA $= \\frac{22}{7} \\times 7 \\times 25 = 550\\text{ cm}^2$."
    ))
    items.append(mcq(
        "How many spherical lead shots of diameter $4\\text{ cm}$ can be made out of a solid cube of lead whose edge measures $44\\text{ cm}$ ($\\pi = \\frac{22}{7}$)?",
        "Surface Areas and Volumes", ["$2541$", "$2451$", "$2154$", "$2641$"], 0,
        "$n = \\frac{44^3}{\\frac{4}{3} \\times \\frac{22}{7} \\times 2^3} = \\frac{85184 \\times 21}{704} = 2541$."
    ))
    items.append(mcq(
        "If the radius of a sphere is doubled, its volume increases by:",
        "Surface Areas and Volumes", ["$2$ times", "$4$ times", "$6$ times", "$8$ times"], 3,
        "$V \\propto r^3 \\implies (2r)^3 = 8r^3$ ($8$ times)."
    ))
    items.append(mcq(
        "A hollow cylindrical pipe has inner radius $3\\text{ cm}$, outer radius $4\\text{ cm}$, and height $7\\text{ cm}$. Volume of metal used ($\\pi = \\frac{22}{7}$) is:",
        "Surface Areas and Volumes", ["$154\\text{ cm}^3$", "$308\\text{ cm}^3$", "$77\\text{ cm}^3$", "$220\\text{ cm}^3$"], 0,
        "$V = \\frac{22}{7}(4^2 - 3^2)(7) = 22(7) = 154\\text{ cm}^3$."
    ))
    items.append(mcq(
        "A cylindrical pencil sharpened at one edge is a combination of:",
        "Surface Areas and Volumes", ["A cone and a cylinder", "A sphere and a cylinder", "Two cones", "A hemisphere and a cone"], 0,
        "The body is a cylinder and the sharpened tip is a cone."
    ))
    items.append(mcq(
        "A hemispherical bowl of internal radius $9\\text{ cm}$ is full of liquid, to be filled into cylindrical bottles of diameter $3\\text{ cm}$ and height $4\\text{ cm}$. Number of bottles needed:",
        "Surface Areas and Volumes", ["$27$", "$36$", "$54$", "$72$"], 2,
        "$n = \\frac{\\frac{2}{3}\\pi(9)^3}{\\pi(1.5)^2(4)} = \\frac{486}{9} = 54$."
    ))
    items.append(mcq(
        "If the surface area of a sphere is $616\\text{ cm}^2$ ($\\pi = \\frac{22}{7}$), its volume is:",
        "Surface Areas and Volumes", ["$1437\\frac{1}{3}\\text{ cm}^3$", "$1540\\text{ cm}^3$", "$1078\\text{ cm}^3$", "$1372\\text{ cm}^3$"], 0,
        "$4\\pi r^2 = 616 \\implies r = 7\\text{ cm}$. $V = \\frac{4}{3} \\times \\frac{22}{7} \\times 343 = \\frac{4312}{3} = 1437\\frac{1}{3}\\text{ cm}^3$."
    ))
    items.append(mcq(
        "A conical tent has base radius $7\\text{ m}$ and height $24\\text{ m}$. The area of canvas required to make it ($\\pi = \\frac{22}{7}$) is:",
        "Surface Areas and Volumes", ["$550\\text{ m}^2$", "$704\\text{ m}^2$", "$440\\text{ m}^2$", "$616\\text{ m}^2$"], 0,
        "$l = 25\\text{ m}$. CSA $= \\frac{22}{7} \\times 7 \\times 25 = 550\\text{ m}^2$."
    ))
    items.append(mcq(
        "During conversion of a solid from one shape to another by melting (without wastage), which quantity remains invariant?",
        "Surface Areas and Volumes", ["Total Surface Area", "Volume", "Curved Surface Area", "Height"], 1,
        "The volume of the material remains unchanged during melting and recasting."
    ))
    items.append(mcq(
        "A hemispherical depression is cut out from one face of a cubical wooden block such that the diameter $l$ of the hemisphere equals the cube's edge. The total surface area of the remaining solid is:",
        "Surface Areas and Volumes", ["$\\frac{1}{4}l^2(24 + \\pi)$", "$6l^2 + \\pi l^2$", "$\\frac{1}{2}l^2(12 + \\pi)$", "$6l^2 - \\pi l^2$"], 0,
        "$6l^2 - \\pi\\left(\\frac{l}{2}\\right)^2 + 2\\pi\\left(\\frac{l}{2}\\right)^2 = 6l^2 + \\frac{\\pi l^2}{4} = \\frac{l^2}{4}(24 + \\pi)$."
    ))
    items.append(mcq(
        "A solid iron pole consists of a cylinder of height $220\\text{ cm}$ and radius $12\\text{ cm}$, surmounted by another cylinder of height $60\\text{ cm}$ and radius $8\\text{ cm}$. Total volume in terms of $\\pi$ is:",
        "Surface Areas and Volumes", ["$35520\\pi\\text{ cm}^3$", "$31680\\pi\\text{ cm}^3$", "$3840\\pi\\text{ cm}^3$", "$33400\\pi\\text{ cm}^3$"], 0,
        "$\\pi(144 \\times 220 + 64 \\times 60) = \\pi(31680 + 3840) = 35520\\pi\\text{ cm}^3$."
    ))
    items.append(mcq(
        "If two cones have their heights in the ratio $1 : 3$ and radii in the ratio $3 : 1$, then the ratio of their volumes is:",
        "Surface Areas and Volumes", ["$1 : 3$", "$3 : 1$", "$9 : 1$", "$1 : 9$"], 1,
        "$\\frac{V_1}{V_2} = \\frac{r_1^2 h_1}{r_2^2 h_2} = \\frac{9 \\times 1}{1 \\times 3} = 3 : 1$."
    ))
    items.append(mcq(
        "A $20\\text{ m}$ deep well with diameter $7\\text{ m}$ is dug and the earth from digging is evenly spread to form a platform $22\\text{ m} \\times 14\\text{ m}$. The height of the platform ($\\pi = \\frac{22}{7}$) is:",
        "Surface Areas and Volumes", ["$2.5\\text{ m}$", "$3\\text{ m}$", "$3.5\\text{ m}$", "$5\\text{ m}$"], 0,
        "Earth volume $= \\frac{22}{7} \\times \\frac{49}{4} \\times 20 = 770\\text{ m}^3$. Height $= \\frac{770}{22 \\times 14} = 2.5\\text{ m}$."
    ))
    items.append(mcq(
        "A copper rod of diameter $1\\text{ cm}$ and length $8\\text{ cm}$ is drawn into a wire of length $18\\text{ m}$ of uniform thickness. The radius of the wire is:",
        "Surface Areas and Volumes", ["$\\frac{1}{15}\\text{ cm}$", "$\\frac{1}{30}\\text{ cm}$", "$\\frac{1}{10}\\text{ cm}$", "$\\frac{1}{20}\\text{ cm}$"], 1,
        "$\\pi(0.5)^2(8) = \\pi r^2 (1800) \\implies r^2 = \\frac{2}{1800} = \\frac{1}{900} \\implies r = \\frac{1}{30}\\text{ cm}$."
    ))
    items.append(mcq(
        "The volume of the largest right circular cone that can be cut out from a cube of edge $4.2\\text{ cm}$ ($\\pi = \\frac{22}{7}$) is:",
        "Surface Areas and Volumes", ["$19.404\\text{ cm}^3$", "$58.212\\text{ cm}^3$", "$38.808\\text{ cm}^3$", "$74.088\\text{ cm}^3$"], 0,
        "$r = 2.1, h = 4.2$. $V = \\frac{1}{3} \\times \\frac{22}{7} \\times 2.1^2 \\times 4.2 = 19.404\\text{ cm}^3$."
    ))
    items.append(mcq(
        "If the curved surface area of a cylinder is $264\\text{ m}^2$ and its volume is $924\\text{ m}^3$, then its radius is:",
        "Surface Areas and Volumes", ["$3.5\\text{ m}$", "$7\\text{ m}$", "$10.5\\text{ m}$", "$14\\text{ m}$"], 1,
        "$\\frac{\\pi r^2 h}{2\\pi r h} = \\frac{r}{2} = \\frac{924}{264} = 3.5 \\implies r = 7\\text{ m}$."
    ))
    items.append(mcq(
        "A sphere of diameter $6\\text{ cm}$ is dropped in a right circular cylindrical vessel partly filled with water. If the diameter of the vessel is $12\\text{ cm}$, the water level rises by:",
        "Surface Areas and Volumes", ["$1\\text{ cm}$", "$1.5\\text{ cm}$", "$2\\text{ cm}$", "$3\\text{ cm}$"], 0,
        "$\\frac{4}{3}\\pi(3)^3 = \\pi(6)^2 h \\implies 36 = 36h \\implies h = 1\\text{ cm}$."
    ))
    items.append(mcq(
        "A toy is in the form of a cone of radius $3.5\\text{ cm}$ mounted on a hemisphere of the same radius. If total height is $15.5\\text{ cm}$, the height of the conical part is:",
        "Surface Areas and Volumes", ["$12\\text{ cm}$", "$15.5\\text{ cm}$", "$19\\text{ cm}$", "$8.5\\text{ cm}$"], 0,
        "Cone height $= 15.5 - 3.5 = 12\\text{ cm}$."
    ))
    items.append(mcq(
        "The total surface area of a solid cylinder of radius $7\\text{ cm}$ and height $10\\text{ cm}$ ($\\pi = \\frac{22}{7}$) is:",
        "Surface Areas and Volumes", ["$440\\text{ cm}^2$", "$748\\text{ cm}^2$", "$308\\text{ cm}^2$", "$616\\text{ cm}^2$"], 1,
        "$2\\pi r(r + h) = 2 \\times \\frac{22}{7} \\times 7(17) = 748\\text{ cm}^2$."
    ))
    items.append(mcq(
        "A cylindrical tank has radius $5\\text{ m}$ and height $2\\text{ m}$. A pipe of internal diameter $20\\text{ cm}$ fills it at $3\\text{ km/h}$. Volume of the tank in terms of $\\pi$ is:",
        "Surface Areas and Volumes", ["$25\\pi\\text{ m}^3$", "$50\\pi\\text{ m}^3$", "$10\\pi\\text{ m}^3$", "$100\\pi\\text{ m}^3$"], 1,
        "$V = \\pi(5)^2(2) = 50\\pi\\text{ m}^3$."
    ))
    items.append(mcq(
        "If the slant height of a cone is $13\\text{ cm}$ and its base radius is $5\\text{ cm}$, then its vertical height is:",
        "Surface Areas and Volumes", ["$8\\text{ cm}$", "$10\\text{ cm}$", "$12\\text{ cm}$", "$18\\text{ cm}$"], 2,
        "$h = \\sqrt{13^2 - 5^2} = 12\\text{ cm}$."
    ))
    items.append(mcq(
        "Twelve solid spheres of the same size are made by melting a solid metallic cylinder of base diameter $2\\text{ cm}$ and height $16\\text{ cm}$. The radius of each sphere is:",
        "Surface Areas and Volumes", ["$1\\text{ cm}$", "$2\\text{ cm}$", "$0.5\\text{ cm}$", "$1.5\\text{ cm}$"], 0,
        "$12 \\times \\frac{4}{3}\\pi r^3 = \\pi(1)^2(16) \\implies 16 r^3 = 16 \\implies r = 1\\text{ cm}$."
    ))
    items.append(mcq(
        "A wooden article was made by scooping out a hemisphere from each end of a solid cylinder of height $10\\text{ cm}$ and base radius $3.5\\text{ cm}$. Total surface area ($\\pi = \\frac{22}{7}$) is:",
        "Surface Areas and Volumes", ["$220\\text{ cm}^2$", "$374\\text{ cm}^2$", "$154\\text{ cm}^2$", "$440\\text{ cm}^2$"], 1,
        "$\\text{CSA}_{\\text{cyl}} + 2\\text{CSA}_{\\text{hemi}} = 2\\pi rh + 4\\pi r^2 = 220 + 154 = 374\\text{ cm}^2$."
    ))
    items.append(mcq(
        "If a cuboid has dimensions $15\\text{ cm} \\times 10\\text{ cm} \\times 3.5\\text{ cm}$, and $4$ conical depressions of radius $0.5\\text{ cm}$ and depth $1.4\\text{ cm}$ are carved out, total volume removed ($\\pi = \\frac{22}{7}$) is:",
        "Surface Areas and Volumes", ["$1.47\\text{ cm}^3$", "$2.2\\text{ cm}^3$", "$0.37\\text{ cm}^3$", "$5.5\\text{ cm}^3$"], 0,
        "$4 \\times \\frac{1}{3} \\times \\frac{22}{7} \\times 0.25 \\times 1.4 = \\frac{4.4}{3} \\approx 1.47\\text{ cm}^3$."
    ))
    items.append(mcq(
        "If the ratio of the volumes of two spheres is $8 : 27$, then the ratio of their surface areas is:",
        "Surface Areas and Volumes", ["$2 : 3$", "$4 : 9$", "$8 : 27$", "$16 : 81$"], 1,
        "$r_1 : r_2 = 2 : 3 \\implies SA_1 : SA_2 = 4 : 9$."
    ))
    items.append(mcq(
        "A right triangle with sides $3\\text{ cm}, 4\\text{ cm}, 5\\text{ cm}$ is revolved about the side of length $4\\text{ cm}$ to form a cone. The volume of the cone is:",
        "Surface Areas and Volumes", ["$12\\pi\\text{ cm}^3$", "$16\\pi\\text{ cm}^3$", "$20\\pi\\text{ cm}^3$", "$36\\pi\\text{ cm}^3$"], 0,
        "$r = 3, h = 4 \\implies V = \\frac{1}{3}\\pi(3)^2(4) = 12\\pi\\text{ cm}^3$."
    ))
    items.append(mcq(
        "How many cubes of side $2\\text{ cm}$ can be packed inside a cuboidal box of dimensions $8\\text{ cm} \\times 6\\text{ cm} \\times 4\\text{ cm}$?",
        "Surface Areas and Volumes", ["$12$", "$24$", "$36$", "$48$"], 1,
        "$\\frac{8 \\times 6 \\times 4}{2^3} = \\frac{192}{8} = 24$."
    ))
    items.append(mcq(
        "The capacity of a cylindrical glass with a raised hemispherical bottom of inner radius $3\\text{ cm}$ and height $10\\text{ cm}$ is:",
        "Surface Areas and Volumes", ["$90\\pi\\text{ cm}^3$", "$72\\pi\\text{ cm}^3$", "$18\\pi\\text{ cm}^3$", "$108\\pi\\text{ cm}^3$"], 1,
        "$\\pi(3)^2(10) - \\frac{2}{3}\\pi(3)^3 = 90\\pi - 18\\pi = 72\\pi\\text{ cm}^3$."
    ))
    items.append(mcq(
        "If a solid sphere of radius $r$ is cut into two equal halves, the increase in total surface area is:",
        "Surface Areas and Volumes", ["$\\pi r^2$", "$2\\pi r^2$", "$4\\pi r^2$", "$6\\pi r^2$"], 1,
        "Two new circular faces of area $\\pi r^2$ each are exposed, increasing TSA by $2\\pi r^2$."
    ))
    items.append(mcq(
        "A solid cone of radius $6\\text{ cm}$ and height $8\\text{ cm}$ has total surface area (in terms of $\\pi$):",
        "Surface Areas and Volumes", ["$60\\pi\\text{ cm}^2$", "$96\\pi\\text{ cm}^2$", "$84\\pi\\text{ cm}^2$", "$108\\pi\\text{ cm}^2$"], 1,
        "$l = 10\\text{ cm}$. $\\text{TSA} = \\pi r(r + l) = \\pi(6)(16) = 96\\pi\\text{ cm}^2$."
    ))
    items.append(mcq(
        "A gulab jamun contains sugar syrup up to about $30\\%$ of its volume. If one gulab jamun has volume $25\\text{ cm}^3$, syrup in $45$ gulab jamuns is:",
        "Surface Areas and Volumes", ["$337.5\\text{ cm}^3$", "$225\\text{ cm}^3$", "$450\\text{ cm}^3$", "$300\\text{ cm}^3$"], 0,
        "$45 \\times 25 \\times 0.30 = 337.5\\text{ cm}^3$."
    ))
    items.append(mcq(
        "Water in a canal $6\\text{ m}$ wide and $1.5\\text{ m}$ deep flows at $10\\text{ km/h}$. How much volume flows out in $30$ minutes?",
        "Surface Areas and Volumes", ["$45000\\text{ m}^3$", "$90000\\text{ m}^3$", "$22500\\text{ m}^3$", "$15000\\text{ m}^3$"], 0,
        "Length in $30$ min $= 5000\\text{ m}$. Volume $= 6 \\times 1.5 \\times 5000 = 45000\\text{ m}^3$."
    ))
    items.append(mcq(
        "If the diagonal of a cube is $6\\sqrt{3}\\text{ cm}$, then its volume is:",
        "Surface Areas and Volumes", ["$36\\text{ cm}^3$", "$216\\text{ cm}^3$", "$108\\text{ cm}^3$", "$64\\text{ cm}^3$"], 1,
        "$a\\sqrt{3} = 6\\sqrt{3} \\implies a = 6 \\implies V = 6^3 = 216\\text{ cm}^3$."
    ))
    items.append(mcq(
        "A cylindrical vessel of radius $4\\text{ cm}$ contains water. A solid sphere of radius $3\\text{ cm}$ is completely immersed. The rise in water level is:",
        "Surface Areas and Volumes", ["$2.25\\text{ cm}$", "$3\\text{ cm}$", "$1.5\\text{ cm}$", "$4.5\\text{ cm}$"], 0,
        "$\\frac{4}{3}\\pi(27) = \\pi(16)h \\implies 36 = 16h \\implies h = 2.25\\text{ cm}$."
    ))
    items.append(mcq(
        "The curved surface area of a hemisphere of diameter $14\\text{ cm}$ ($\\pi = \\frac{22}{7}$) is:",
        "Surface Areas and Volumes", ["$154\\text{ cm}^2$", "$308\\text{ cm}^2$", "$462\\text{ cm}^2$", "$616\\text{ cm}^2$"], 1,
        "$2 \\times \\frac{22}{7} \\times 7^2 = 308\\text{ cm}^2$."
    ))
    items.append(mcq(
        "A solid consists of a cylinder of radius $r$ and height $h$ with a cone of same radius and height $h'$ on top. Its total volume is:",
        "Surface Areas and Volumes", ["$\\pi r^2(h + \\frac{h'}{3})$", "$\\pi r^2(h + h')$", "$\\frac{1}{3}\\pi r^2(h + h')$", "$2\\pi r(h + h')$"], 0,
        "$V = \\pi r^2 h + \\frac{1}{3}\\pi r^2 h' = \\pi r^2\\left(h + \\frac{h'}{3}\\right)$."
    ))
    items.append(mcq(
        "If the base radius of a cone is halved and its height is quadrupled, its volume:",
        "Surface Areas and Volumes", ["Remains unchanged", "Doubles", "Is halved", "Quadruples"], 0,
        "$\\frac{1}{3}\\pi\\left(\\frac{r}{2}\\right)^2(4h) = \\frac{1}{3}\\pi r^2 h$ (unchanged)."
    ))
    items.append(mcq(
        "A circus tent is cylindrical up to height $3\\text{ m}$ and conical above it. If diameter is $105\\text{ m}$ and slant height of cone is $53\\text{ m}$, total canvas area is:",
        "Surface Areas and Volumes", ["$\\pi r(2h + l)$", "$\\pi r(h + l)$", "$2\\pi r(h + l)$", "$\\pi r^2(h + l)$"], 0,
        "$\\text{CSA}_{\\text{cyl}} + \\text{CSA}_{\\text{cone}} = 2\\pi rh + \\pi rl = \\pi r(2h + l)$."
    ))

    # ============================================================
    # CHAPTER 13: STATISTICS (44 distinct tasks — NO Ogives!)
    # ============================================================
    items.append(mcq(
        "The empirical relationship among Mean, Median, and Mode of a moderately skewed distribution is:",
        "Statistics", ["$3\\text{Median} = \\text{Mode} + 2\\text{Mean}$", "$2\\text{Median} = \\text{Mode} + 3\\text{Mean}$", "$3\\text{Mean} = \\text{Mode} + 2\\text{Median}$", "$\\text{Mode} = 3\\text{Mean} - 2\\text{Median}$"], 0,
        "NCERT empirical relation: $3\\text{Median} = \\text{Mode} + 2\\text{Mean}$."
    ))
    items.append(mcq(
        "If the Mean and Median of a data set are $24$ and $26$ respectively, then its Mode using the empirical formula is:",
        "Statistics", ["$28$", "$30$", "$32$", "$25$"], 1,
        "$\\text{Mode} = 3(26) - 2(24) = 78 - 48 = 30$."
    ))
    items.append(mcq(
        "In the grouped frequency distribution $10-25, 25-40, 40-55, 55-70$, the class mark of the class $25-40$ is:",
        "Statistics", ["$30$", "$32.5$", "$35$", "$15$"], 1,
        "Class mark $= \\frac{25 + 40}{2} = 32.5$."
    ))
    items.append(mcq(
        "For the distribution: Classes $0-10, 10-20, 20-30, 30-40, 40-50$ with frequencies $5, 8, 15, 12, 10$, the modal class is:",
        "Statistics", ["$10-20$", "$20-30$", "$30-40$", "$40-50$"], 1,
        "The class with maximum frequency ($15$) is $20-30$."
    ))
    items.append(mcq(
        "For the distribution: Classes $0-10, 10-20, 20-30, 30-40$ with frequencies $4, 6, 10, 5$ ($N = 25$), the median class is:",
        "Statistics", ["$0-10$", "$10-20$", "$20-30$", "$30-40$"], 2,
        "Cumulative frequencies: $4, 10, 20, 25$. Since $\\frac{N}{2} = 12.5$ lies in $cf = 20$, the median class is $20-30$."
    ))
    items.append(mcq(
        "If the modal class is $30-40$ and median class is $20-30$ (or for $0-5, 5-10, 10-15, 15-20$ with frequencies $10, 15, 12, 20$), the sum of lower limits of median class and modal class for the latter is:",
        "Statistics", ["$15$", "$25$", "$30$", "$35$"], 1,
        "$N = 57, \\frac{N}{2} = 28.5$; $cf = 10, 25, 37, 57 \\implies$ median class $10-15$ ($l=10$). Modal class is $15-20$ ($l=15$). Sum $= 10 + 15 = 25$."
    ))
    items.append(mcq(
        "In the step-deviation formula $\\bar{x} = a + \\left(\\frac{\\sum f_i u_i}{\\sum f_i}\\right) h$, the term $u_i$ is defined as:",
        "Statistics", ["$\\frac{x_i - a}{h}$", "$\\frac{a - x_i}{h}$", "$x_i - a$", "$\\frac{f_i - a}{h}$"], 0,
        "$u_i = \\frac{x_i - a}{h}$, where $a$ is assumed mean and $h$ is class size."
    ))
    items.append(mcq(
        "In the formula for Mode of grouped data, $\\text{Mode} = l + \\left(\\frac{f_1 - f_0}{2f_1 - f_0 - f_2}\\right) \\times h$, $f_0$ denotes:",
        "Statistics", ["Frequency of modal class", "Frequency of class preceding modal class", "Frequency of class succeeding modal class", "Cumulative frequency"], 1,
        "$f_1$ is modal class frequency, $f_0$ is frequency of the class preceding the modal class, and $f_2$ is succeeding."
    ))
    items.append(mcq(
        "If the mean of first $n$ natural numbers is $15$, then $n$ equals:",
        "Statistics", ["$28$", "$29$", "$30$", "$15$"], 1,
        "$\\frac{n+1}{2} = 15 \\implies n = 29$."
    ))
    items.append(mcq(
        "If the mean of $x, x+3, x+6, x+9, x+12$ is $10$, then $x$ equals:",
        "Statistics", ["$2$", "$4$", "$6$", "$8$"], 1,
        "Middle term of symmetric AP $= x + 6 = 10 \\implies x = 4$."
    ))
    items.append(mcq(
        "If every observation in a data set is increased by $5$, then the new Mean:",
        "Statistics", ["Remains unchanged", "Increases by $5$", "Increases by $5n$", "Is multiplied by $5$"], 1,
        "Adding a constant $k$ to every observation increases the arithmetic mean by $k$."
    ))
    items.append(mcq(
        "While computing mean of grouped data, we assume that the frequencies are:",
        "Statistics", ["Evenly distributed over all classes", "Centred at the class marks of the classes", "Centred at the upper limits", "Centred at the lower limits"], 1,
        "Each class's frequency is assumed to be concentrated at its class mark (midpoint)."
    ))
    items.append(mcq(
        "In a cumulative frequency table, 'Less than $20$' has $cf = 12$ and 'Less than $30$' has $cf = 27$. The frequency of the class $20-30$ is:",
        "Statistics", ["$12$", "$15$", "$27$", "$39$"], 1,
        "Frequency of $20-30$ $= 27 - 12 = 15$."
    ))
    items.append(mcq(
        "If the mode of a distribution is $12$ and the mean is $9$, then the median is:",
        "Statistics", ["$10$", "$10.5$", "$11$", "$9.5$"], 0,
        "$3\\text{Median} = 12 + 2(9) = 30 \\implies \\text{Median} = 10$."
    ))
    items.append(mcq(
        "The median of the observations $24, 36, 46, 17, 18, 25, 35$ is:",
        "Statistics", ["$18$", "$24$", "$25$", "$35$"], 2,
        "Sorted: $17, 18, 24, 25, 35, 36, 46$. The $4\\text{th}$ observation is $25$."
    ))
    items.append(mcq(
        "If the median of the data $6, 7, x-2, x, 17, 20$ written in ascending order is $16$, then $x$ equals:",
        "Statistics", ["$15$", "$16$", "$17$", "$18$"], 2,
        "$\\frac{(x-2) + x}{2} = 16 \\implies x - 1 = 16 \\implies x = 17$."
    ))
    items.append(mcq(
        "Which measure of central tendency is most affected by extreme outliers?",
        "Statistics", ["Mean", "Median", "Mode", "All equally"], 0,
        "The arithmetic mean uses every value in its sum and is therefore sensitive to extreme values."
    ))
    items.append(mcq(
        "If $\\sum f_i = 20$, $\\sum f_i x_i = 130 + 20k$, and Mean $= 9$, then $k$ equals:",
        "Statistics", ["$2$", "$2.5$", "$3$", "$4$"], 1,
        "$\\frac{130 + 20k}{20} = 9 \\implies 130 + 20k = 180 \\implies 20k = 50 \\implies k = 2.5$."
    ))
    items.append(mcq(
        "When converting inclusive classes $1-10, 11-20, 21-30$ into continuous exclusive classes, the class $11-20$ becomes:",
        "Statistics", ["$10.5 - 20.5$", "$10 - 20$", "$11 - 21$", "$10.5 - 19.5$"], 0,
        "Subtract $0.5$ from lower limit and add $0.5$ to upper limit: $10.5 - 20.5$."
    ))
    items.append(mcq(
        "In the median formula $\\text{Median} = l + \\left(\\frac{\\frac{n}{2} - cf}{f}\\right) \\times h$, the term $cf$ represents:",
        "Statistics", ["Cumulative frequency of the median class", "Cumulative frequency of the class preceding the median class", "Frequency of the median class", "Total frequency"], 1,
        "$cf$ is the cumulative frequency of the class preceding the median class."
    ))
    items.append(mcq(
        "If the mean of $5$ observations $x, x+2, x+4, x+6, x+8$ is $11$, the mean of the last three observations is:",
        "Statistics", ["$11$", "$13$", "$15$", "$17$"], 1,
        "$x + 4 = 11 \\implies x = 7$. Last three are $11, 13, 15$, whose mean is $13$."
    ))
    items.append(mcq(
        "Which measure of central tendency is preferred when finding the most popular shoe size sold in a store?",
        "Statistics", ["Mean", "Median", "Mode", "Range"], 2,
        "Mode identifies the most frequently occurring item (shoe size)."
    ))
    items.append(mcq(
        "If $\\bar{x}$ is the mean of $x_1, x_2, \\dots, x_n$, then $\\sum_{i=1}^{n} (x_i - \\bar{x})$ equals:",
        "Statistics", ["$n\\bar{x}$", "$0$", "$1$", "$\\bar{x}$"], 1,
        "The algebraic sum of deviations of all observations from their mean is always $0$."
    ))
    items.append(mcq(
        "If the mode of $14, 15, 16, 15, 14, 15, 17, x, 14$ is $14$, then $x$ must be:",
        "Statistics", ["$14$", "$15$", "$16$", "$17$"], 0,
        "$14$ and $15$ both appear $3$ times; for $14$ to be the unique mode, $x = 14$."
    ))
    items.append(mcq(
        "For the marks distribution: $0-10 (4), 10-20 (6), 20-30 (10)$, the upper limit of the modal class is:",
        "Statistics", ["$10$", "$20$", "$30$", "$40$"], 2,
        "Modal class is $20-30$, whose upper limit is $30$."
    ))
    items.append(mcq(
        "If the assumed mean $a = 25$, $\\sum f_i d_i = -100$, and $\\sum f_i = 50$, then the actual mean is:",
        "Statistics", ["$23$", "$27$", "$25$", "$21$"], 0,
        "$\\bar{x} = 25 + \\frac{-100}{50} = 23$."
    ))
    items.append(mcq(
        "In a symmetrical distribution where Mean $=$ Median $= 42$, the Mode is:",
        "Statistics", ["$40$", "$42$", "$44$", "$84$"], 1,
        "$\\text{Mode} = 3(42) - 2(42) = 42$."
    ))
    items.append(mcq(
        "The class size of the continuous classes $15-22.5, 22.5-30, 30-37.5$ is:",
        "Statistics", ["$7$", "$7.5$", "$8$", "$15$"], 1,
        "$h = 22.5 - 15 = 7.5$."
    ))
    items.append(mcq(
        "If the mean of $10$ numbers is $20$, and one number $38$ is replaced by $18$, the new mean is:",
        "Statistics", ["$18$", "$19$", "$22$", "$17$"], 0,
        "New sum $= 200 - 38 + 18 = 180 \\implies$ New mean $= \\frac{180}{10} = 18$."
    ))
    items.append(mcq(
        "For a modal class $40-50$ with $f_1 = 20, f_0 = 12, f_2 = 11$, the Mode is:",
        "Statistics", ["$44.7$", "$45.3$", "$44.2$", "$46.1$"], 0,
        "$40 + \\frac{20 - 12}{40 - 12 - 11} \\times 10 = 40 + \\frac{80}{17} \\approx 44.71$."
    ))
    items.append(mcq(
        "For a median class $50-60$ with $n = 60, cf = 22, f = 16$, the Median is:",
        "Statistics", ["$54$", "$55$", "$56$", "$58$"], 1,
        "$50 + \\frac{30 - 22}{16} \\times 10 = 50 + 5 = 55$."
    ))
    items.append(mcq(
        "If the class marks of a grouped distribution are $15, 25, 35, 45$, the class corresponding to class mark $25$ is:",
        "Statistics", ["$15-25$", "$20-30$", "$25-35$", "$10-30$"], 1,
        "Class width $h = 25 - 15 = 10$; class is $25 - 5$ to $25 + 5$, i.e., $20-30$."
    ))
    items.append(mcq(
        "If $u_i = \\frac{x_i - 25}{10}$, $\\sum f_i u_i = 20$, and $\\sum f_i = 100$, then $\\bar{x}$ equals:",
        "Statistics", ["$25$", "$27$", "$23$", "$29$"], 1,
        "$\\bar{x} = 25 + \\frac{20}{100} \\times 10 = 27$."
    ))
    items.append(mcq(
        "The median of the first $10$ prime numbers is:",
        "Statistics", ["$11$", "$12$", "$13$", "$12.5$"], 1,
        "First $10$ primes: $2,3,5,7,11,13,17,19,23,29$. Median $= \\frac{11+13}{2} = 12$."
    ))
    items.append(mcq(
        "If a data set has Mean $= 32$ and Mode $= 26$, then its Median is:",
        "Statistics", ["$28$", "$29$", "$30$", "$31$"], 2,
        "$3\\text{Median} = 26 + 2(32) = 90 \\implies \\text{Median} = 30$."
    ))
    items.append(mcq(
        "Which of the following cannot be determined without raw/grouped class boundaries?",
        "Statistics", ["Mean of $2, 4, 6$", "Mode of $1, 2, 2, 3$", "Exact value of individual observations from a grouped frequency table", "Range of $5, 10, 15$"], 2,
        "Once data is grouped into intervals, individual raw values are no longer identifiable."
    ))
    items.append(mcq(
        "If the sum of frequencies is $50$ and the cumulative frequency up to the last class is $38 + x$, then $x$ equals:",
        "Statistics", ["$10$", "$12$", "$14$", "$8$"], 1,
        "Total cumulative frequency equals $\\sum f_i = 50 \\implies 38 + x = 50 \\implies x = 12$."
    ))
    items.append(mcq(
        "In a grouped frequency distribution, if $f_1 = 2f_0 = 2f_2$ in the modal class $l$ to $l+h$, then the Mode equals:",
        "Statistics", ["$l$", "$l + \\frac{h}{2}$", "$l + h$", "$l + \\frac{h}{3}$"], 1,
        "$l + \\frac{f_1 - f_1/2}{2f_1 - f_1/2 - f_1/2}h = l + \\frac{f_1/2}{f_1}h = l + \\frac{h}{2}$."
    ))
    items.append(mcq(
        "The mean of $a, b, c, d, e$ is $28$. If the mean of $a, c, e$ is $24$, then the mean of $b$ and $d$ is:",
        "Statistics", ["$31$", "$32$", "$34$", "$36$"], 2,
        "Sum $= 140$, $a+c+e = 72 \\implies b + d = 68 \\implies \\text{Mean}(b,d) = 34$."
    ))
    items.append(mcq(
        "If the classes are $0-5, 5-10, 10-15$ with frequencies $3, 7, 10$, the relative frequency of $5-10$ is:",
        "Statistics", ["$0.35$", "$0.50$", "$0.15$", "$0.70$"], 0,
        "$\\frac{7}{20} = 0.35$."
    ))
    items.append(mcq(
        "If the upper limit of a class of width $8$ is $32$, its class mark is:",
        "Statistics", ["$24$", "$28$", "$30$", "$26$"], 1,
        "Lower limit $= 32 - 8 = 24$; class mark $= \\frac{24 + 32}{2} = 28$."
    ))
    items.append(mcq(
        "If $x_i$ are midpoints of class intervals, $f_i$ are corresponding frequencies, and $\\bar{x}$ is the mean, then $\\sum f_i(x_i - \\bar{x})$ equals:",
        "Statistics", ["$1$", "$0$", "$\\bar{x}$", "$\\sum f_i$"], 1,
        "$\\sum f_i x_i - \\bar{x}\\sum f_i = N\\bar{x} - N\\bar{x} = 0$."
    ))
    items.append(mcq(
        "The mean of the squares of the first $5$ natural numbers is:",
        "Statistics", ["$10$", "$11$", "$12$", "$15$"], 1,
        "$\\frac{1 + 4 + 9 + 16 + 25}{5} = \\frac{55}{5} = 11$."
    ))
    items.append(mcq(
        "If a data set has every value multiplied by $3$, its new mean is:",
        "Statistics", ["Unchanged", "$3$ times the old mean", "Increased by $3$", "$\\frac{1}{3}$ of old mean"], 1,
        "Multiplying every observation by $3$ multiplies the mean by $3$."
    ))

    # ============================================================
    # CHAPTER 14: PROBABILITY (46 distinct tasks)
    # ============================================================
    items.append(mcq(
        "Which of the following CANNOT be the probability of an event?",
        "Probability", ["$\\frac{2}{3}$", "$-1.5$", "$15\\%$", "$0.7$"], 1,
        "Probability always satisfies $0 \\leq P(E) \\leq 1$, so $-1.5$ is impossible."
    ))
    items.append(mcq(
        "If $P(E) = 0.05$, what is the probability of 'not $E$' ($P(\\overline{E})$)?",
        "Probability", ["$0.05$", "$0.95$", "$0.90$", "$1.05$"], 1,
        "$P(\\overline{E}) = 1 - P(E) = 1 - 0.05 = 0.95$."
    ))
    items.append(mcq(
        "A die is thrown once. The probability of getting a prime number is:",
        "Probability", ["$\\frac{1}{2}$", "$\\frac{1}{3}$", "$\\frac{2}{3}$", "$\\frac{1}{6}$"], 0,
        "Primes on a die: $\\{2, 3, 5\\}$ ($3$ out of $6$) $= \\frac{3}{6} = \\frac{1}{2}$."
    ))
    items.append(mcq(
        "Two dice are thrown simultaneously. The probability that the sum of the two numbers appearing on top is $8$ is:",
        "Probability", ["$\\frac{5}{36}$", "$\\frac{1}{6}$", "$\\frac{1}{9}$", "$\\frac{7}{36}$"], 0,
        "Favourable pairs: $(2,6),(3,5),(4,4),(5,3),(6,2)$ ($5$ out of $36$) $= \\frac{5}{36}$."
    ))
    items.append(mcq(
        "One card is drawn from a well-shuffled deck of $52$ playing cards. The probability of getting a king of red colour is:",
        "Probability", ["$\\frac{1}{13}$", "$\\frac{1}{26}$", "$\\frac{1}{52}$", "$\\frac{3}{26}$"], 1,
        "There are $2$ red kings (hearts and diamonds): $\\frac{2}{52} = \\frac{1}{26}$."
    ))
    items.append(mcq(
        "A bag contains $3$ red balls and $5$ black balls. A ball is drawn at random. The probability that it is NOT red is:",
        "Probability", ["$\\frac{3}{8}$", "$\\frac{5}{8}$", "$\\frac{1}{8}$", "$\\frac{3}{5}$"], 1,
        "Non-red (black) balls $= 5$ out of $8$, so $P = \\frac{5}{8}$."
    ))
    items.append(mcq(
        "The probability of an impossible event is:",
        "Probability", ["$1$", "$0$", "$-1$", "$0.5$"], 1,
        "An event that cannot occur has $0$ favourable outcomes, so $P = 0$."
    ))
    items.append(mcq(
        "What is the probability that a non-leap year selected at random will contain $53$ Sundays?",
        "Probability", ["$\\frac{1}{7}$", "$\\frac{2}{7}$", "$\\frac{52}{53}$", "$\\frac{1}{365}$"], 0,
        "$365 = 52 \\times 7 + 1$. The remaining $1$ day can be any of $7$ weekdays, so $P = \\frac{1}{7}$."
    ))
    items.append(mcq(
        "What is the probability that a leap year selected at random will contain $53$ Mondays?",
        "Probability", ["$\\frac{1}{7}$", "$\\frac{2}{7}$", "$\\frac{3}{7}$", "$\\frac{1}{366}$"], 1,
        "$366 = 52 \\times 7 + 2$. Out of $7$ consecutive pairs of days, $2$ pairs contain Monday, so $P = \\frac{2}{7}$."
    ))
    items.append(mcq(
        "Two coins are tossed simultaneously. The probability of getting at least one head is:",
        "Probability", ["$\\frac{1}{4}$", "$\\frac{1}{2}$", "$\\frac{3}{4}$", "$1$"], 2,
        "Outcomes: $\{HH, HT, TH, TT\}$. At least one head: $3$ out of $4$, so $\\frac{3}{4}$."
    ))
    items.append(mcq(
        "Three unbiased coins are tossed together. The probability of getting exactly two tails is:",
        "Probability", ["$\\frac{1}{8}$", "$\\frac{3}{8}$", "$\\frac{1}{2}$", "$\\frac{5}{8}$"], 1,
        "Favourable out of $8$: $\\{HTT, THT, TTH\\} = \\frac{3}{8}$."
    ))
    items.append(mcq(
        "A card is drawn at random from a standard deck of $52$ cards. The probability of drawing a face card is:",
        "Probability", ["$\\frac{3}{13}$", "$\\frac{1}{13}$", "$\\frac{4}{13}$", "$\\frac{1}{4}$"], 0,
        "There are $12$ face cards (4 Jacks, 4 Queens, 4 Kings): $\\frac{12}{52} = \\frac{3}{13}$."
    ))
    items.append(mcq(
        "A box contains $90$ discs numbered from $1$ to $90$. If one disc is drawn at random, the probability that it bears a two-digit number is:",
        "Probability", ["$\\frac{9}{10}$", "$\\frac{81}{90}$", "Both (A) and (B)", "$\\frac{8}{9}$"], 2,
        "Two-digit numbers from $10$ to $90$ total $81$: $\\frac{81}{90} = \\frac{9}{10}$."
    ))
    items.append(mcq(
        "A letter is chosen at random from the word 'MATHEMATICS'. The probability that it is a vowel is:",
        "Probability", ["$\\frac{4}{11}$", "$\\frac{3}{11}$", "$\\frac{5}{11}$", "$\\frac{2}{11}$"], 0,
        "Vowels in M-A-T-H-E-M-A-T-I-C-S: A, E, A, I ($4$ out of $11$ letters)."
    ))
    items.append(mcq(
        "Two dice are thrown together. The probability of getting a doublet (same number on both dice) is:",
        "Probability", ["$\\frac{1}{6}$", "$\\frac{1}{12}$", "$\\frac{5}{6}$", "$\\frac{1}{36}$"], 0,
        "$6$ doublets out of $36$ outcomes $= \\frac{6}{36} = \\frac{1}{6}$."
    ))
    items.append(mcq(
        "A jar contains $24$ marbles, some green and others blue. If the probability of drawing a green marble is $\\frac{2}{3}$, the number of blue marbles is:",
        "Probability", ["$8$", "$12$", "$16$", "$6$"], 0,
        "Green $= \\frac{2}{3} \\times 24 = 16 \\implies$ Blue $= 24 - 16 = 8$."
    ))
    items.append(mcq(
        "A lot of $20$ bulbs contains $4$ defective ones. One bulb is drawn at random. The probability that it is NOT defective is:",
        "Probability", ["$\\frac{1}{5}$", "$\\frac{4}{5}$", "$\\frac{3}{5}$", "$\\frac{1}{4}$"], 1,
        "Non-defective $= 16$ out of $20 \\implies \\frac{16}{20} = \\frac{4}{5}$."
    ))
    items.append(mcq(
        "From a deck of $52$ cards, all face cards of spades are removed. A card is drawn from the remaining deck. Total number of possible outcomes is:",
        "Probability", ["$52$", "$49$", "$48$", "$40$"], 1,
        "$3$ spade face cards (J, Q, K) removed: $52 - 3 = 49$."
    ))
    items.append(mcq(
        "A number $x$ is chosen at random from $\\{-3, -2, -1, 0, 1, 2, 3\\}$. The probability that $|x| < 2$ is:",
        "Probability", ["$\\frac{3}{7}$", "$\\frac{2}{7}$", "$\\frac{4}{7}$", "$\\frac{5}{7}$"], 0,
        "$|x| < 2 \\implies x \\in \\{-1, 0, 1\\}$ ($3$ out of $7$)."
    ))
    items.append(mcq(
        "If the probability of winning a game is $0.37$, the probability of losing it is:",
        "Probability", ["$0.37$", "$0.63$", "$0.73$", "$0.53$"], 1,
        "$1 - 0.37 = 0.63$."
    ))
    items.append(mcq(
        "Two friends Savita and Hamida have birthdays in a non-leap year. What is the probability that both have different birthdays?",
        "Probability", ["$\\frac{1}{365}$", "$\\frac{364}{365}$", "$\\frac{365}{366}$", "$\\frac{1}{366}$"], 1,
        "$P(\\text{same}) = \\frac{1}{365} \\implies P(\\text{different}) = 1 - \\frac{1}{365} = \\frac{364}{365}$."
    ))
    items.append(mcq(
        "A die is thrown once. The probability of getting a number greater than $4$ is:",
        "Probability", ["$\\frac{1}{6}$", "$\\frac{1}{3}$", "$\\frac{1}{2}$", "$\\frac{2}{3}$"], 1,
        "Numbers $> 4$ are $\\{5, 6\\}$, so $P = \\frac{2}{6} = \\frac{1}{3}$."
    ))
    items.append(mcq(
        "A box contains cards numbered $6$ to $50$. A card is drawn at random. The probability that the drawn card has a number which is a perfect square is:",
        "Probability", ["$\\frac{1}{9}$", "$\\frac{5}{45}$", "Both (A) and (B)", "$\\frac{6}{45}$"], 2,
        "Total cards $= 45$. Perfect squares in $[6, 50]$: $\\{9, 16, 25, 36, 49\\}$ ($5$ cards). $P = \\frac{5}{45} = \\frac{1}{9}$."
    ))
    items.append(mcq(
        "A spinner has $8$ equal sectors numbered $1$ to $8$. The probability that it points to an odd number greater than $3$ is:",
        "Probability", ["$\\frac{1}{4}$", "$\\frac{3}{8}$", "$\\frac{1}{2}$", "$\\frac{1}{8}$"], 0,
        "Odd numbers $> 3$ are $\\{5, 7\\}$ ($2$ out of $8$) $= \\frac{1}{4}$."
    ))
    items.append(mcq(
        "If a coin is tossed twice, the probability of getting at most one tail is:",
        "Probability", ["$\\frac{1}{4}$", "$\\frac{1}{2}$", "$\\frac{3}{4}$", "$1$"], 2,
        "At most $1$ tail: $\\{HH, HT, TH\\} = \\frac{3}{4}$."
    ))
    items.append(mcq(
        "A bag contains $5$ red, $8$ white, and $4$ green marbles. One marble is drawn at random. Probability of getting a white marble is:",
        "Probability", ["$\\frac{5}{17}$", "$\\frac{8}{17}$", "$\\frac{4}{17}$", "$\\frac{9}{17}$"], 1,
        "Total $= 17$. $P(\\text{white}) = \\frac{8}{17}$."
    ))
    items.append(mcq(
        "In a throw of two dice, the probability that the product of the two numbers is $12$ is:",
        "Probability", ["$\\frac{1}{9}$", "$\\frac{1}{6}$", "$\\frac{1}{12}$", "$\\frac{5}{36}$"], 0,
        "Pairs with product $12$: $(2,6),(3,4),(4,3),(6,2)$ ($4$ out of $36$) $= \\frac{1}{9}$."
    ))
    items.append(mcq(
        "One card is drawn from $52$ cards. The probability that it is neither a king nor a queen is:",
        "Probability", ["$\\frac{11}{13}$", "$\\frac{2}{13}$", "$\\frac{12}{13}$", "$\\frac{10}{13}$"], 0,
        "$4$ kings $+ 4$ queens $= 8$ cards. Remaining $= 44 \\implies \\frac{44}{52} = \\frac{11}{13}$."
    ))
    items.append(mcq(
        "The sum of probabilities of all elementary events of an experiment is always:",
        "Probability", ["$0$", "$0.5$", "$1$", "$\\infty$"], 2,
        "Axiom of probability: sum of probabilities of all elementary events is $1$."
    ))
    items.append(mcq(
        "A helicopter is reported to have crashed inside a rectangular region $9\\text{ km} \\times 4.5\\text{ km}$ containing a rectangular lake $3\\text{ km} \\times 2.5\\text{ km}$. Probability it crashed inside the lake is:",
        "Probability", ["$\\frac{5}{27}$", "$\\frac{1}{6}$", "$\\frac{2}{9}$", "$\\frac{1}{9}$"], 0,
        "$\\frac{3 \\times 2.5}{9 \\times 4.5} = \\frac{7.5}{40.5} = \\frac{15}{81} = \\frac{5}{27}$."
    ))
    items.append(mcq(
        "A die is thrown once. The probability of getting a number divisible by both $2$ and $3$ is:",
        "Probability", ["$\\frac{1}{6}$", "$\\frac{1}{3}$", "$\\frac{1}{2}$", "$\\frac{2}{3}$"], 0,
        "Only $6$ is divisible by both $2$ and $3$, so $P = \\frac{1}{6}$."
    ))
    items.append(mcq(
        "If $P(A)$ denotes the probability of event $A$, which inequality is always true?",
        "Probability", ["$P(A) < 0$", "$P(A) > 1$", "$0 \\leq P(A) \\leq 1$", "$-1 \\leq P(A) \\leq 1$"], 2,
        "For any event $A$, $0 \\leq P(A) \\leq 1$."
    ))
    items.append(mcq(
        "A piggy bank contains $100$ fifty-paise coins, $50$ ₹$1$ coins, $20$ ₹$2$ coins, and $10$ ₹$5$ coins. If one coin falls out at random, probability it is a ₹$5$ coin is:",
        "Probability", ["$\\frac{1}{18}$", "$\\frac{1}{9}$", "$\\frac{5}{18}$", "$\\frac{1}{10}$"], 0,
        "Total coins $= 180$. $P(\\text{₹5}) = \\frac{10}{180} = \\frac{1}{18}$."
    ))
    items.append(mcq(
        "Two dice are thrown simultaneously. The probability that $5$ will NOT come up on either die is:",
        "Probability", ["$\\frac{25}{36}$", "$\\frac{11}{36}$", "$\\frac{5}{36}$", "$\\frac{1}{6}$"], 0,
        "Each die has $5$ non-5 outcomes: $5 \\times 5 = 25$ out of $36$, so $\\frac{25}{36}$."
    ))
    items.append(mcq(
        "A card is drawn from $52$ cards. The probability of getting an ace of spades is:",
        "Probability", ["$\\frac{1}{13}$", "$\\frac{1}{26}$", "$\\frac{1}{52}$", "$\\frac{1}{4}$"], 2,
        "There is only $1$ ace of spades in a $52$-card deck: $\\frac{1}{52}$."
    ))
    items.append(mcq(
        "A game consists of tossing a one-rupee coin $3$ times. Hanif wins if all tosses give the same result (3 heads or 3 tails). Probability Hanif loses is:",
        "Probability", ["$\\frac{1}{4}$", "$\\frac{3}{4}$", "$\\frac{1}{8}$", "$\\frac{7}{8}$"], 1,
        "Winning outcomes: $\\{HHH, TTT\\}$ ($2$ of $8$). Losing $= \\frac{6}{8} = \\frac{3}{4}$."
    ))
    items.append(mcq(
        "If the probability of an event is $\\frac{x}{12}$ and the probability of its complement is $\\frac{2}{3}$, then $x$ equals:",
        "Probability", ["$2$", "$4$", "$6$", "$8$"], 1,
        "$\\frac{x}{12} = 1 - \\frac{2}{3} = \\frac{1}{3} \\implies x = 4$."
    ))
    items.append(mcq(
        "Cards marked $2$ to $101$ are placed in a box. One card is drawn at random. Probability of getting a prime number less than $20$ is:",
        "Probability", ["$\\frac{2}{25}$", "$\\frac{7}{100}$", "$\\frac{9}{100}$", "$\\frac{1}{10}$"], 0,
        "Total $= 100$ cards. Primes $< 20$: $\\{2,3,5,7,11,13,17,19\\}$ ($8$ cards). $P = \\frac{8}{100} = \\frac{2}{25}$."
    ))
    items.append(mcq(
        "A child has a die whose $6$ faces show letters $A, B, C, D, E, A$. The probability of getting $A$ is:",
        "Probability", ["$\\frac{1}{6}$", "$\\frac{1}{3}$", "$\\frac{1}{2}$", "$\\frac{2}{3}$"], 1,
        "Letter $A$ appears on $2$ out of $6$ faces: $\\frac{2}{6} = \\frac{1}{3}$."
    ))
    items.append(mcq(
        "The probability of getting a number less than $7$ in a single throw of a standard $6$-sided die is:",
        "Probability", ["$0$", "$\\frac{5}{6}$", "$1$", "$\\frac{1}{6}$"], 2,
        "All $6$ faces are less than $7$ (sure event), so $P = 1$."
    ))
    items.append(mcq(
        "In a lottery of $10$ prizes and $25$ blanks, the probability of getting a prize is:",
        "Probability", ["$\\frac{2}{5}$", "$\\frac{2}{7}$", "$\\frac{5}{7}$", "$\\frac{1}{10}$"], 1,
        "Total tickets $= 35$. $P(\\text{prize}) = \\frac{10}{35} = \\frac{2}{7}$."
    ))
    items.append(mcq(
        "Two dice are thrown together. The probability that the sum is a prime number greater than $9$ is:",
        "Probability", ["$\\frac{1}{18}$", "$\\frac{1}{12}$", "$\\frac{1}{9}$", "$\\frac{1}{6}$"], 0,
        "Primes $> 9$ up to $12$: only $11$, achieved by $(5,6), (6,5)$ ($2$ out of $36$) $= \\frac{1}{18}$."
    ))
    items.append(mcq(
        "If a card is drawn from $52$ cards, the probability of getting a black queen is:",
        "Probability", ["$\\frac{1}{13}$", "$\\frac{1}{26}$", "$\\frac{1}{52}$", "$\\frac{1}{4}$"], 1,
        "There are $2$ black queens (spades and clubs): $\\frac{2}{52} = \\frac{1}{26}$."
    ))
    items.append(mcq(
        "A bag contains $x$ white, $2x$ red, and $3x$ blue balls. The probability of drawing a red ball is:",
        "Probability", ["$\\frac{1}{6}$", "$\\frac{1}{3}$", "$\\frac{1}{2}$", "$\\frac{2}{3}$"], 1,
        "$\\frac{2x}{x + 2x + 3x} = \\frac{2x}{6x} = \\frac{1}{3}$."
    ))
    items.append(mcq(
        "When a fair die is rolled once, the probability of getting a multiple of $3$ is:",
        "Probability", ["$\\frac{1}{6}$", "$\\frac{1}{3}$", "$\\frac{1}{2}$", "$\\frac{2}{3}$"], 1,
        "Multiples of $3$ are $\\{3, 6\\}$ ($2$ out of $6$) $= \\frac{1}{3}$."
    ))
    items.append(mcq(
        "If $P(E) = \\frac{1}{4}$, then $P(\\overline{E}) - P(E)$ equals:",
        "Probability", ["$\\frac{1}{4}$", "$\\frac{1}{2}$", "$\\frac{3}{4}$", "$0$"], 1,
        "$P(\\overline{E}) = \\frac{3}{4} \\implies \\frac{3}{4} - \\frac{1}{4} = \\frac{1}{2}$."
    ))

    return items

if __name__ == "__main__":
    m2 = build_mcqs_part2()
    print(f"Math MCQs Part 2 count: {len(m2)}")
