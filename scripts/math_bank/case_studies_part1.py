from math_bank.math_helpers import case_q

def get_case_studies_part1():
    items = []

    # Chapter 1: Real Numbers (8 Case Studies)
    items.append(case_q(
        "School Annual Day Parade", "Real Numbers",
        "A school is organising its Annual Day march-past. There are $252$ boys and $180$ girls participating. The sports teacher wants to arrange them in equal rows such that each row has either only boys or only girls, and every row has the same number of students.",
        "Find the prime factorisation of $252$ and $180$.", r"$252 = 2^2 \times 3^2 \times 7$, $180 = 2^2 \times 3^2 \times 5$",
        r"$252 = 4 \times 63 = 2^2 \times 3^2 \times 7$; $180 = 4 \times 45 = 2^2 \times 3^2 \times 5$.",
        "What is the maximum number of students that can be placed in each row?", r"$36$ students",
        r"Maximum students per row $= \text{HCF}(252, 180) = 2^2 \times 3^2 = 36$.",
        "How many total rows will be formed, and what is $\text{LCM}(252, 180)$?", r"$12$ rows; $\text{LCM} = 1260$",
        r"Boys' rows $= 252 / 36 = 7$; Girls' rows $= 180 / 36 = 5$; Total rows $= 7 + 5 = 12$. $\text{LCM}(252, 180) = \frac{252 \times 180}{36} = 1260$.",
        "HCF and LCM", "Easy"
    ))
    items.append(case_q(
        "Automated Metro Signalling", "Real Numbers",
        "Three metro lines cross a central interchange station. Trains on Line A, Line B, and Line C arrive at the station every $8$ minutes, $12$ minutes, and $15$ minutes respectively. All three trains arrive together at $7:00\text{ AM}$.",
        "Express $8, 12,$ and $15$ as products of their prime factors.", r"$8 = 2^3$, $12 = 2^2 \times 3$, $15 = 3 \times 5$",
        r"Prime factorisations: $8 = 2^3$, $12 = 2^2 \times 3$, $15 = 3 \times 5$.",
        "After how many minutes will all three trains arrive together again?", r"$120$ minutes ($2$ hours)",
        r"$\text{LCM}(8, 12, 15) = 2^3 \times 3 \times 5 = 120$ minutes.",
        "At what time will they next arrive together, and how many times will they meet together between $7:00\text{ AM}$ and $1:30\text{ PM}$ (excluding $7:00\text{ AM}$)?", r"$9:00\text{ AM}$; $3$ times ($9:00, 11:00, 1:00$)",
        r"$7:00\text{ AM} + 2\text{ hours} = 9:00\text{ AM}$. Subsequent meetings occur at $11:00\text{ AM}$ and $1:00\text{ PM}$, so $3$ times.",
        "HCF and LCM", "Easy"
    ))
    items.append(case_q(
        "Digital Security Keys", "Real Numbers",
        "An encryption module generates two composite keys $X = 2^4 \times 3^2 \times 5$ and $Y = 2^2 \times 3^3 \times 7$ from prime factors.",
        "Find the numerical values of $X$ and $Y$.", r"$X = 720$, $Y = 756$",
        r"$X = 16 \times 9 \times 5 = 720$; $Y = 4 \times 27 \times 7 = 756$.",
        "Find $\text{HCF}(X, Y)$.", r"$36$",
        r"$\text{HCF}(X, Y) = 2^2 \times 3^2 = 4 \times 9 = 36$.",
        "Find $\text{LCM}(X, Y)$ and check whether $X^n$ can ever end with the digit $0$ for $n \ge 1$.", r"$\text{LCM} = 15120$; Yes, $X^n$ always ends with $0$",
        r"$\text{LCM} = 2^4 \times 3^3 \times 5 \times 7 = 16 \times 27 \times 35 = 15120$. Since $X$ has both $2$ and $5$ as prime factors ($X = 720$), $X^n$ always ends with $0$ for every $n \ge 1$.",
        "Fundamental Theorem of Arithmetic", "Medium"
    ))
    items.append(case_q(
        "Tile Laying in a Courtyard", "Real Numbers",
        "A rectangular courtyard is $18\text{ m } 72\text{ cm}$ long and $13\text{ m } 20\text{ cm}$ wide. A contractor wants to pave it completely using identical square tiles of the largest possible side length without cutting any tile.",
        "Convert the length and breadth into centimetres.", r"$1872\text{ cm}$ and $1320\text{ cm}$",
        r"Length $= 18 \times 100 + 72 = 1872\text{ cm}$; Breadth $= 13 \times 100 + 20 = 1320\text{ cm}$.",
        "Find the side length of the largest square tile that can be used.", r"$24\text{ cm}$",
        r"$1872 = 2^4 \times 3^2 \times 13$ and $1320 = 2^3 \times 3 \times 5 \times 11$. $\text{HCF}(1872, 1320) = 2^3 \times 3 = 24\text{ cm}$.",
        "Calculate the minimum number of square tiles required to pave the entire courtyard.", r"$4290$ tiles",
        r"Number of tiles $= \frac{1872 \times 1320}{24 \times 24} = 78 \times 55 = 4290$.",
        "HCF and LCM", "Medium"
    ))
    items.append(case_q(
        "Irrational Lengths in Architecture", "Real Numbers",
        "An architect designs a square garden of side $10\text{ m}$ and lays a diagonal stone path across it. The length of the diagonal is $10\sqrt{2}\text{ m}$, and a fountain border has length $(6 + \sqrt{2})\text{ m}$.",
        "Is $10\sqrt{2}$ rational or irrational? State the reason.", r"Irrational",
        r"Since $\sqrt{2}$ is irrational and the product of a non-zero rational number ($10$) and an irrational number ($\sqrt{2}$) is irrational, $10\sqrt{2}$ is irrational.",
        "Find the product of $(6 + \sqrt{2})$ and $(6 - \sqrt{2})$, and state whether it is rational or irrational.", r"$34$ (rational)",
        r"$(6 + \sqrt{2})(6 - \sqrt{2}) = 36 - 2 = 34$, which is a rational number.",
        "Prove that $6 + \sqrt{2}$ is irrational, given that $\sqrt{2}$ is irrational.", r"Proof by contradiction.",
        r"Assume $6 + \sqrt{2} = r$ is rational. Then $\sqrt{2} = r - 6$, which is rational because the difference of two rationals is rational. This contradicts the irrationality of $\sqrt{2}$. Hence $6 + \sqrt{2}$ is irrational.",
        "Irrational Numbers", "Easy"
    ))
    items.append(case_q(
        "Book Distribution Drive", "Real Numbers",
        "An NGO has $199$ notebooks and $148$ pens to distribute equally among students in a village school. After equal distribution among the students, $7$ notebooks and $4$ pens remain undistributed.",
        "How many notebooks and pens are actually distributed?", r"$192$ notebooks and $144$ pens",
        r"Distributed notebooks $= 199 - 7 = 192$; distributed pens $= 148 - 4 = 144$.",
        "Find the maximum number of students who can receive these items equally.", r"$48$ students",
        r"$192 = 2^6 \times 3$, $144 = 2^4 \times 3^2$. $\text{HCF}(192, 144) = 2^4 \times 3 = 48$.",
        "How many notebooks and pens does each student get if there are $48$ students?", r"$4$ notebooks and $3$ pens",
        r"Notebooks per student $= 192 / 48 = 4$; Pens per student $= 144 / 48 = 3$.",
        "HCF and LCM", "Medium"
    ))
    items.append(case_q(
        "Circular Jogging Track", "Real Numbers",
        "Arjun and Meera start jogging from the same point on a circular track in the same direction. Arjun takes $18$ minutes to complete one round, while Meera takes $24$ minutes.",
        "Write the prime factorisation of $18$ and $24$.", r"$18 = 2 \times 3^2$, $24 = 2^3 \times 3$",
        r"$18 = 2 \times 3^2$ and $24 = 2^3 \times 3$.",
        "After how many minutes will they meet again at the starting point?", r"$72$ minutes",
        r"$\text{LCM}(18, 24) = 2^3 \times 3^2 = 72$ minutes.",
        "How many rounds will each of them have completed by the time they meet again at the starting point?", r"Arjun: $4$ rounds, Meera: $3$ rounds",
        r"Arjun's rounds $= 72 / 18 = 4$; Meera's rounds $= 72 / 24 = 3$.",
        "HCF and LCM", "Easy"
    ))
    items.append(case_q(
        "Science Exhibition Teams", "Real Numbers",
        "In a regional science fair, there are $78$ participants from Class 9, $104$ from Class 10, and $130$ from Class 11. All participants are to be seated in rooms such that each room has the same number of students from the same class only.",
        "Find the prime factorisation of $78, 104,$ and $130$.", r"$78 = 2 \times 3 \times 13$, $104 = 2^3 \times 13$, $130 = 2 \times 5 \times 13$",
        r"$78 = 2 \times 3 \times 13$, $104 = 2^3 \times 13$, $130 = 2 \times 5 \times 13$.",
        "What is the maximum number of students that can be seated in each room?", r"$26$ students",
        r"$\text{HCF}(78, 104, 130) = 2 \times 13 = 26$.",
        "Find the minimum number of rooms required to seat all participants.", r"$12$ rooms",
        r"Rooms needed $= \frac{78}{26} + \frac{104}{26} + \frac{130}{26} = 3 + 4 + 5 = 12$ rooms.",
        "HCF and LCM", "Easy"
    ))

    # Chapter 2: Polynomials (8 Case Studies)
    items.append(case_q(
        "Suspension Bridge Cable", "Polynomials",
        "The parabolic shape of a small pedestrian suspension bridge cable is modelled by the polynomial $p(x) = x^2 - 8x + 12$, where $x$ is the horizontal distance in metres and $p(x)$ is the height above the deck in metres.",
        "How many real zeroes does $p(x)$ have?", r"$2$ real zeroes",
        r"Discriminant $D = (-8)^2 - 4(1)(12) = 64 - 48 = 16 > 0$, so $p(x)$ has $2$ distinct real zeroes.",
        "Find the zeroes of $p(x)$.", r"$x = 2$ and $x = 6$",
        r"$x^2 - 8x + 12 = (x - 2)(x - 6) = 0 \implies x = 2, 6$.",
        "Verify the relationship between the zeroes and the coefficients of $p(x)$.", r"Sum $= 8$, Product $= 12$",
        r"Sum of zeroes $= 2 + 6 = 8 = -\frac{-8}{1} = -\frac{b}{a}$. Product of zeroes $= 2 \times 6 = 12 = \frac{12}{1} = \frac{c}{a}$.",
        "Relationship between Zeroes and Coefficients", "Easy"
    ))
    items.append(case_q(
        "Water Fountain Trajectory", "Polynomials",
        "A decorative water jet follows a parabolic path given by $h(t) = -5t^2 + 15t + 20$, where $t$ is time in seconds and $h(t)$ is height in centimetres above a reference line.",
        "What is the height of the water jet at $t = 0$?", r"$20\text{ cm}$",
        r"$h(0) = -5(0)^2 + 15(0) + 20 = 20\text{ cm}$.",
        "Find the zeroes of the polynomial $h(t)$.", r"$t = 4$ and $t = -1$",
        r"$-5(t^2 - 3t - 4) = -5(t - 4)(t + 1) = 0 \implies t = 4, -1$.",
        "If $\alpha$ and $\beta$ are the zeroes of $h(t)$, find the value of $\alpha^2 + \beta^2$.", r"$17$",
        r"$\alpha + \beta = 3$, $\alpha\beta = -4$. $\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = 9 - 2(-4) = 17$.",
        "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(case_q(
        "Revenue Modelling", "Polynomials",
        "A tech startup models its monthly profit (in ₹ thousands) by $P(x) = -2x^2 + 14x - 20$, where $x$ is the unit price in ₹ hundreds.",
        "Find the sum and product of the zeroes of $P(x)$ without solving.", r"Sum $= 7$, Product $= 10$",
        r"Here $a = -2, b = 14, c = -20$. Sum $= -\frac{14}{-2} = 7$; Product $= \frac{-20}{-2} = 10$.",
        "Find the break-even prices (zeroes of $P(x)$).", r"$x = 2$ and $x = 5$ (₹$200$ and ₹$500$)",
        r"$-2(x^2 - 7x + 10) = -2(x - 2)(x - 5) = 0 \implies x = 2, 5$.",
        "Form a quadratic polynomial whose zeroes are $\frac{1}{\alpha}$ and $\frac{1}{\beta}$, where $\alpha, \beta$ are the zeroes of $P(x)$.", r"$10x^2 - 7x + 1$",
        r"New sum $= \frac{1}{2} + \frac{1}{5} = \frac{7}{10}$; new product $= \frac{1}{10}$. Polynomial: $10x^2 - 7x + 1$.",
        "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(case_q(
        "Roller Coaster Track", "Polynomials",
        "A section of a roller coaster track is represented by the polynomial $f(x) = 3x^2 - 10x + k$, where $\alpha$ and $\beta$ are its zeroes.",
        "What is the degree of $f(x)$, and what shape does its graph represent?", r"Degree $2$; Parabola opening upwards",
        r"The highest power of $x$ is $2$ (degree $2$). Since the leading coefficient $3 > 0$, the graph is a parabola opening upwards.",
        "If one zero of $f(x)$ is the reciprocal of the other, find the value of $k$.", r"$k = 3$",
        r"Product of zeroes $= \frac{k}{3} = 1 \implies k = 3$.",
        "For $k = 3$, find the zeroes of $f(x)$ and the value of $\alpha^3 + \beta^3$.", r"Zeroes: $3, \frac{1}{3}$; $\alpha^3 + \beta^3 = \frac{730}{27}$",
        r"$3x^2 - 10x + 3 = (3x - 1)(x - 3) = 0 \implies x = 3, \frac{1}{3}$. $\alpha^3 + \beta^3 = 3^3 + \left(\frac{1}{3}\right)^3 = 27 + \frac{1}{27} = \frac{730}{27}$.",
        "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(case_q(
        "Garden Border Design", "Polynomials",
        "A landscape architect designs a parabolic arch whose equation is $y = x^2 - 2x - 15$.",
        "At what point does the parabola intersect the $y$-axis?", r"$(0, -15)$",
        r"Putting $x = 0$ gives $y = -15$, so the $y$-intercept is $(0, -15)$.",
        "Find the points where the parabola intersects the $x$-axis.", r"$(5, 0)$ and $(-3, 0)$",
        r"$x^2 - 2x - 15 = (x - 5)(x + 3) = 0 \implies x = 5, -3$. Points are $(5, 0)$ and $(-3, 0)$.",
        "Form a quadratic polynomial whose zeroes are $2\alpha + 1$ and $2\beta + 1$, where $\alpha, \beta$ are the zeroes of $x^2 - 2x - 15$.", r"$x^2 - 6x - 55$",
        r"$\alpha + \beta = 2, \alpha\beta = -15$. New sum $= 2(\alpha+\beta) + 2 = 6$. New product $= 4\alpha\beta + 2(\alpha+\beta) + 1 = -60 + 4 + 1 = -55$. Polynomial: $x^2 - 6x - 55$.",
        "Geometrical Meaning of Zeroes", "Hard"
    ))
    items.append(case_q(
        "Basketball Shot Arc", "Polynomials",
        "The height of a basketball after being thrown is modelled by $p(t) = -4t^2 + 12t + 7$, where $t$ is in seconds.",
        "Find the sum and product of the zeroes of $p(t)$.", r"Sum $= 3$, Product $= -\frac{7}{4}$",
        r"Sum $= -\frac{12}{-4} = 3$; Product $= \frac{7}{-4} = -\frac{7}{4}$.",
        "If $\alpha$ and $\beta$ are the zeroes of $p(t)$, evaluate $\frac{1}{\alpha} + \frac{1}{\beta}$.", r"$\frac{12}{7}$",
        r"$\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{3}{-7/4} = -\frac{12}{7}$.",
        "Find the zeroes of $p(t) = -4t^2 + 12t + 7$.", r"$t = \frac{7}{2}$ and $t = -\frac{1}{2}$",
        r"$-(4t^2 - 12t - 7) = -(2t - 7)(2t + 1) = 0 \implies t = \frac{7}{2}, -\frac{1}{2}$.",
        "Relationship between Zeroes and Coefficients", "Medium"
    ))
    items.append(case_q(
        "Tunnel Arch Clearance", "Polynomials",
        "An engineer inspects a parabolic tunnel arch represented by $p(x) = x^2 - 9x + 18$.",
        "Factorise $p(x)$ completely.", r"$(x - 3)(x - 6)$",
        r"$x^2 - 9x + 18 = (x - 3)(x - 6)$.",
        "What is the distance between the two $x$-intercepts of the graph of $y = p(x)$?", r"$3$ units",
        r"Zeroes are $x = 3$ and $x = 6$, so distance $= 6 - 3 = 3$ units.",
        "If $\alpha$ and $\beta$ are the zeroes of $p(x)$, find the value of $(\alpha - \beta)^2$ and $\frac{\alpha}{\beta} + \frac{\beta}{\alpha}$.", r"$(\alpha - \beta)^2 = 9$; $\frac{\alpha}{\beta} + \frac{\beta}{\alpha} = \frac{5}{2}$",
        r"$(\alpha - \beta)^2 = (\alpha+\beta)^2 - 4\alpha\beta = 81 - 72 = 9$. $\frac{\alpha}{\beta} + \frac{\beta}{\alpha} = \frac{3}{6} + \frac{6}{3} = \frac{1}{2} + 2 = \frac{5}{2}$.",
        "Relationship between Zeroes and Coefficients", "Easy"
    ))
    items.append(case_q(
        "Polynomial Signal Filter", "Polynomials",
        "In a signal filter, the response curve is given by $q(x) = 2x^2 + 3x + k$.",
        "For what value of $k$ is $x = -2$ a zero of $q(x)$?", r"$k = -2$",
        r"$q(-2) = 2(4) + 3(-2) + k = 8 - 6 + k = 0 \implies k = -2$.",
        "For $k = -2$, find the other zero of $q(x)$.", r"$\frac{1}{2}$",
        r"Sum of zeroes $= -\frac{3}{2} \implies -2 + \beta = -\frac{3}{2} \implies \beta = \frac{1}{2}$.",
        "Write a quadratic polynomial whose zeroes are $4$ and $-\frac{3}{2}$ with integer coefficients.", r"$2x^2 - 5x - 12$",
        r"Sum $= 4 - \frac{3}{2} = \frac{5}{2}$; Product $= -6$. Polynomial $= 2\left(x^2 - \frac{5}{2}x - 6\right) = 2x^2 - 5x - 12$.",
        "Zeroes of a Polynomial", "Easy"
    ))

    # Chapter 3: Pair of Linear Equations in Two Variables (8 Case Studies)
    items.append(case_q(
        "City Cab Fare System", "Pair of Linear Equations in Two Variables",
        "A city cab service charges a fixed booking fee plus a charge per kilometre travelled. For a $10\text{ km}$ ride, a passenger pays ₹$105$, and for a $15\text{ km}$ ride, the passenger pays ₹$155$.",
        "Represent the situation as a pair of linear equations in $x$ (fixed fee) and $y$ (rate per km).", r"$x + 10y = 105$ and $x + 15y = 155$",
        r"Total fare $=$ fixed fee $+ (\text{distance} \times \text{rate/km})$, giving $x + 10y = 105$ and $x + 15y = 155$.",
        "Find the fixed booking fee and the charge per kilometre.", r"Fixed fee $= ₹5$, Rate $= ₹10/\text{km}$",
        r"Subtracting: $5y = 50 \implies y = 10$. Then $x = 105 - 100 = 5$.",
        "How much will a passenger have to pay for a $25\text{ km}$ journey?", r"₹$255$",
        r"Fare $= 5 + 25(10) = 5 + 250 = ₹255$.",
        "Word Problems", "Easy"
    ))
    items.append(case_q(
        "Bookstore Discount Bundles", "Pair of Linear Equations in Two Variables",
        "A bookstore sells two types of study kits. Kit A contains $3$ notebooks and $2$ pens for ₹$190$. Kit B contains $2$ notebooks and $4$ pens for ₹$180$.",
        "Write the linear equations for the cost of one notebook ($x$) and one pen ($y$).", r"$3x + 2y = 190$ and $2x + 4y = 180$",
        r"From Kit A: $3x + 2y = 190$. From Kit B: $2x + 4y = 180$ (or $x + 2y = 90$).",
        "Check whether the system has a unique solution without solving it.", r"Yes, unique solution since $\frac{3}{2} \neq \frac{2}{4}$.",
        r"$\frac{a_1}{a_2} = \frac{3}{2}$ and $\frac{b_1}{b_2} = \frac{2}{4} = \frac{1}{2}$. Since $\frac{a_1}{a_2} \neq \frac{b_1}{b_2}$, the system has a unique solution.",
        "Find the cost of one notebook and one pen, and the total cost of $5$ notebooks and $3$ pens.", r"Notebook $= ₹50$, Pen $= ₹20$; Total $= ₹310$",
        r"Subtracting $x + 2y = 90$ from $3x + 2y = 190$ gives $2x = 100 \implies x = 50$, and $y = 20$. Total $= 5(50) + 3(20) = 250 + 60 = ₹310$.",
        "Word Problems", "Easy"
    ))
    items.append(case_q(
        "Hostel Mess Monthly Charges", "Pair of Linear Equations in Two Variables",
        "A student hostel charges a fixed monthly maintenance fee and a daily food charge based on the number of days a student eats in the mess. Student A takes food for $20$ days and pays ₹$3000$, while Student B takes food for $26$ days and pays ₹$3600$.",
        "Frame the two linear equations using $x$ for fixed charge and $y$ for daily food cost.", r"$x + 20y = 3000$ and $x + 26y = 3600$",
        r"Student A: $x + 20y = 3000$. Student B: $x + 26y = 3600$.",
        "Find the cost of food per day.", r"₹$100/\text{day}$",
        r"Subtracting gives $6y = 600 \implies y = 100$.",
        "Find the fixed monthly charge and the total bill for a student who eats for $15$ days.", r"Fixed $= ₹1000$; $15$-day bill $= ₹2500$",
        r"$x = 3000 - 20(100) = ₹1000$. Bill for $15$ days $= 1000 + 15(100) = ₹2500$.",
        "Word Problems", "Easy"
    ))
    items.append(case_q(
        "Competitive Exam Scoring", "Pair of Linear Equations in Two Variables",
        "In an entrance test, Yash scored $40$ marks, getting $3$ marks for each right answer and losing $1$ mark for each wrong answer. Had $4$ marks been awarded for each correct answer and $2$ marks been deducted for each incorrect answer, Yash would have scored $50$ marks.",
        "Form the linear equations where $x$ is the number of right answers and $y$ is the number of wrong answers.", r"$3x - y = 40$ and $4x - 2y = 50$",
        r"Case 1: $3x - y = 40$. Case 2: $4x - 2y = 50$ (or $2x - y = 25$).",
        "Find the number of right answers and wrong answers.", r"$x = 15$ right, $y = 5$ wrong",
        r"Subtracting $2x - y = 25$ from $3x - y = 40$ gives $x = 15$, and $y = 3(15) - 40 = 5$.",
        "How many total questions were there in the test if Yash attempted all of them?", r"$20$ questions",
        r"Total questions $= x + y = 15 + 5 = 20$.",
        "Word Problems", "Medium"
    ))
    items.append(case_q(
        "Parallel Tracks in a Warehouse", "Pair of Linear Equations in Two Variables",
        "Two robotic trolleys move along linear paths given by $2x + 3y = 8$ and $4x + ky = 16$ on a warehouse coordinate grid.",
        "For what value of $k$ will the two paths be coincident (identical)?", r"$k = 6$",
        r"For coincident lines, $\frac{2}{4} = \frac{3}{k} = \frac{8}{16} = \frac{1}{2} \implies k = 6$.",
        "If the second equation is changed to $4x + 6y = 20$, what kind of lines do they represent?", r"Parallel lines (no solution)",
        r"$\frac{2}{4} = \frac{3}{6} = \frac{1}{2} \neq \frac{8}{20} = \frac{2}{5}$, so the lines are parallel and inconsistent.",
        "For $k = 5$, find the unique intersection point of $2x + 3y = 8$ and $4x + 5y = 16$.", r"$(4, 0)$",
        r"Multiply first by $2$: $4x + 6y = 16$. Subtracting $4x + 5y = 16$ gives $y = 0$, and $2x = 8 \implies x = 4$. Intersection is $(4, 0)$.",
        "Graphical Method and Consistency", "Medium"
    ))
    items.append(case_q(
        "Community Garden Fencing", "Pair of Linear Equations in Two Variables",
        "A rectangular community garden has a perimeter of $72\text{ m}$. If its length is $6\text{ m}$ more than twice its breadth, the committee plans to divide it into herb and flower beds.",
        "Write two linear equations in length $l$ and breadth $b$.", r"$2(l + b) = 72$ and $l = 2b + 6$",
        r"$l + b = 36$ and $l - 2b = 6$.",
        "Find the length and breadth of the garden.", r"$l = 26\text{ m}$, $b = 10\text{ m}$",
        r"Subtracting $l - 2b = 6$ from $l + b = 36$ gives $3b = 30 \implies b = 10\text{ m}$, and $l = 26\text{ m}$.",
        "Calculate the area of the garden and the cost of levelling it at ₹$50\text{ per m}^2$.", r"Area $= 260\text{ m}^2$, Cost $= ₹13000$",
        r"Area $= 26 \times 10 = 260\text{ m}^2$. Cost $= 260 \times 50 = ₹13000$.",
        "Word Problems", "Easy"
    ))
    items.append(case_q(
        "Boat Trip on a River", "Pair of Linear Equations in Two Variables",
        "A sightseeing boat goes $20\text{ km}$ downstream in $2$ hours and $4\text{ km}$ upstream in $2$ hours.",
        "Express the downstream and upstream speeds in terms of the boat's speed $x$ in still water and the stream's speed $y$.", r"Downstream $= x + y$, Upstream $= x - y$",
        r"Downstream speed $= x + y$; Upstream speed $= x - y$.",
        "Form the two linear equations for $x$ and $y$.", r"$x + y = 10$ and $x - y = 2$",
        r"$\frac{20}{x+y} = 2 \implies x + y = 10$; $\frac{4}{x-y} = 2 \implies x - y = 2$.",
        "Find the speed of the boat in still water and the speed of the current.", r"Boat $= 6\text{ km/h}$, Current $= 4\text{ km/h}$",
        r"Adding gives $2x = 12 \implies x = 6\text{ km/h}$, and $y = 10 - 6 = 4\text{ km/h}$.",
        "Word Problems", "Easy"
    ))
    items.append(case_q(
        "Museum Ticket Sales", "Pair of Linear Equations in Two Variables",
        "A science museum sold $150$ tickets on a Sunday, collecting ₹$3750$ in total. An adult ticket costs ₹$30$ and a student ticket costs ₹$20$.",
        "Write the pair of linear equations where $x$ is the number of adult tickets and $y$ is the number of student tickets.", r"$x + y = 150$ and $30x + 20y = 3750$",
        r"$x + y = 150$ and $3x + 2y = 375$.",
        "Find the number of adult tickets and student tickets sold.", r"$75$ adult tickets and $75$ student tickets",
        r"Subtracting $2x + 2y = 300$ from $3x + 2y = 375$ gives $x = 75$, so $y = 75$.",
        "If the museum wants to collect ₹$4000$ from $150$ visitors at the same ticket prices, how many adult tickets must be sold?", r"$100$ adult tickets",
        r"$3x + 2(150 - x) = 400 \implies x + 300 = 400 \implies x = 100$.",
        "Word Problems", "Easy"
    ))

    # Chapter 4: Quadratic Equations (8 Case Studies)
    items.append(case_q(
        "Solar Panel Array Layout", "Quadratic Equations",
        "An engineer plans a rectangular solar panel array of area $300\text{ m}^2$. The length of the array is $1\text{ m}$ more than twice its breadth.",
        "If the breadth is $x\text{ m}$, write the quadratic equation representing the area.", r"$2x^2 + x - 300 = 0$",
        r"Length $= 2x + 1$. Area $= x(2x + 1) = 300 \implies 2x^2 + x - 300 = 0$.",
        "Find the discriminant of this quadratic equation.", r"$2401$",
        r"$D = 1^2 - 4(2)(-300) = 1 + 2400 = 2401$.",
        "Find the breadth and length of the solar panel array.", r"Breadth $= 12\text{ m}$, Length $= 25\text{ m}$",
        r"$x = \frac{-1 + \sqrt{2401}}{4} = \frac{-1 + 49}{4} = 12\text{ m}$ (rejecting negative root). Length $= 2(12) + 1 = 25\text{ m}$.",
        "Word Problems", "Medium"
    ))
    items.append(case_q(
        "Drone Delivery Speed", "Quadratic Equations",
        "A delivery drone covers a distance of $180\text{ km}$ at a uniform speed. Due to a tailwind, its speed increases by $15\text{ km/h}$, reducing the flight time by $1$ hour.",
        "If the original speed is $v\text{ km/h}$, express the time difference as an equation.", r"$\frac{180}{v} - \frac{180}{v + 15} = 1$",
        r"Original time $= \frac{180}{v}$, new time $= \frac{180}{v + 15}$. Difference $= 1$ hour.",
        "Reduce the equation to standard quadratic form $av^2 + bv + c = 0$.", r"$v^2 + 15v - 2700 = 0$",
        r"$180(15) = v(v + 15) \implies v^2 + 15v - 2700 = 0$.",
        "Find the original speed of the drone and the original flight time.", r"Speed $= 45\text{ km/h}$, Time $= 4$ hours",
        r"$(v + 60)(v - 45) = 0 \implies v = 45\text{ km/h}$. Original time $= \frac{180}{45} = 4$ hours.",
        "Word Problems", "Medium"
    ))
    items.append(case_q(
        "Auditorium Seating Arrangement", "Quadratic Equations",
        "In a school auditorium, the number of rows equals the number of seats in each row. When the number of rows is doubled and the number of seats in each row is reduced by $10$, the total number of seats increases by $300$.",
        "If the original number of rows is $x$, write an expression for the new total number of seats.", r"$2x(x - 10)$",
        r"New rows $= 2x$, new seats per row $= x - 10$, total $= 2x(x - 10)$.",
        "Form the quadratic equation in $x$.", r"$x^2 - 20x - 300 = 0$",
        r"$2x(x - 10) = x^2 + 300 \implies 2x^2 - 20x = x^2 + 300 \implies x^2 - 20x - 300 = 0$.",
        "Find the original number of rows and the original total seating capacity.", r"$30$ rows; $900$ seats",
        r"$(x - 30)(x + 10) = 0 \implies x = 30$. Original capacity $= 30^2 = 900$ seats.",
        "Word Problems", "Medium"
    ))
    items.append(case_q(
        "Picture Frame Border", "Quadratic Equations",
        "A rectangular photograph of dimensions $12\text{ cm} \times 8\text{ cm}$ is surrounded by a wooden frame of uniform width $x\text{ cm}$. The area of the frame itself (excluding the photograph) is $96\text{ cm}^2$.",
        "Write the outer dimensions of the frame in terms of $x$.", r"$(12 + 2x)\text{ cm}$ and $(8 + 2x)\text{ cm}$",
        r"Adding width $x$ on both sides gives $(12 + 2x)$ and $(8 + 2x)$.",
        "Form the quadratic equation for $x$ in standard form.", r"$x^2 + 10x - 24 = 0$",
        r"$(12 + 2x)(8 + 2x) - 96 = 96 \implies 4x^2 + 40x - 96 = 0 \implies x^2 + 10x - 24 = 0$.",
        "Find the width of the frame and its outer perimeter.", r"Width $= 2\text{ cm}$, Outer perimeter $= 56\text{ cm}$",
        r"$(x + 12)(x - 2) = 0 \implies x = 2\text{ cm}$. Outer dimensions: $16\text{ cm} \times 12\text{ cm}$, perimeter $= 2(16 + 12) = 56\text{ cm}$.",
        "Word Problems", "Medium"
    ))
    items.append(case_q(
        "Bridge Arch Support", "Quadratic Equations",
        "The load-bearing capacity of a parabolic arch is related to the roots of $kx^2 - 12x + 9 = 0$.",
        "Write the discriminant $D$ of the equation in terms of $k$.", r"$144 - 36k$",
        r"$D = (-12)^2 - 4(k)(9) = 144 - 36k$.",
        "For what value of $k$ does the equation have two equal real roots?", r"$k = 4$",
        r"$144 - 36k = 0 \implies k = 4$.",
        "Find the roots when $k = 4$, and also state the values of $k$ ($k \neq 0$) for which the equation has two distinct real roots.", r"Roots: $\frac{3}{2}, \frac{3}{2}$; Distinct roots for $k < 4, k \neq 0$",
        r"For $k = 4$: $4x^2 - 12x + 9 = (2x - 3)^2 = 0 \implies x = \frac{3}{2}$. Distinct real roots require $D > 0 \implies 144 - 36k > 0 \implies k < 4$ ($k \neq 0$).",
        "Nature of Roots", "Medium"
    ))
    items.append(case_q(
        "Water Reservoir Filling", "Quadratic Equations",
        "Two pipes together can fill a community water tank in $6$ hours. The smaller pipe alone takes $5$ hours more than the larger pipe to fill the tank.",
        "If the larger pipe takes $x$ hours alone, what fraction of the tank do both pipes fill in $1$ hour?", r"$\frac{1}{x} + \frac{1}{x + 5}$",
        r"Larger pipe fills $\frac{1}{x}$ per hour and smaller fills $\frac{1}{x + 5}$ per hour.",
        "Set up the quadratic equation in $x$.", r"$x^2 - 7x - 30 = 0$",
        r"$\frac{1}{x} + \frac{1}{x + 5} = \frac{1}{6} \implies 6(2x + 5) = x(x + 5) \implies x^2 - 7x - 30 = 0$.",
        "Find the time taken by each pipe separately to fill the tank.", r"Larger: $10$ hours, Smaller: $15$ hours",
        r"$(x - 10)(x + 3) = 0 \implies x = 10$ hours. Smaller pipe $= 10 + 5 = 15$ hours.",
        "Word Problems", "Medium"
    ))
    items.append(case_q(
        "Right-Angled Triangular Sail", "Quadratic Equations",
        "A boat's triangular sail is right-angled with a hypotenuse of $25\text{ m}$. The base of the sail is $17\text{ m}$ shorter than the hypotenuse? No, let's say the height is $17\text{ m}$ more than the base.",
        "If the base is $x\text{ m}$, write the Pythagoras equation for the sail.", r"$x^2 + (x + 17)^2 = 25^2$",
        r"Height $= x + 17$, hypotenuse $= 25$, so $x^2 + (x + 17)^2 = 625$.",
        "Simplify this into standard quadratic form.", r"$x^2 + 17x - 168 = 0$",
        r"$2x^2 + 34x + 289 = 625 \implies 2x^2 + 34x - 336 = 0 \implies x^2 + 17x - 168 = 0$.",
        "Find the base, height, and area of the triangular sail.", r"Base $= 7\text{ m}$, Height $= 24\text{ m}$, Area $= 84\text{ m}^2$",
        r"$(x + 24)(x - 7) = 0 \implies x = 7\text{ m}$. Height $= 24\text{ m}$. Area $= \frac{1}{2} \times 7 \times 24 = 84\text{ m}^2$.",
        "Word Problems", "Easy"
    ))
    items.append(case_q(
        "Student Charity Collection", "Quadratic Equations",
        "A group of students collected ₹$720$ equally for a flood relief fund. If there had been $4$ more students in the group, each student would have contributed ₹$2$ less.",
        "If $n$ is the original number of students, express the contribution per student before and after adding $4$ students.", r"$\frac{720}{n}$ and $\frac{720}{n + 4}$",
        r"Original share $= \frac{720}{n}$; new share $= \frac{720}{n + 4}$.",
        "Form the quadratic equation in $n$.", r"$n^2 + 4n - 1440 = 0$",
        r"$\frac{720}{n} - \frac{720}{n + 4} = 2 \implies 720(4) = 2n(n + 4) \implies n^2 + 4n - 1440 = 0$.",
        "Find the original number of students and each student's original contribution.", r"$36$ students; ₹$20$ each",
        r"$(n + 40)(n - 36) = 0 \implies n = 36$ students. Original contribution $= \frac{720}{36} = ₹20$.",
        "Word Problems", "Medium"
    ))

    # Chapter 5: Arithmetic Progressions (8 Case Studies)
    items.append(case_q(
        "Stadium Tiered Seating", "Arithmetic Progressions",
        "A sports stadium has $30$ rows of seats in a stand. The first row has $20$ seats, the second row has $24$ seats, the third row has $28$ seats, and so on.",
        "Find the first term $a$ and common difference $d$ of this AP.", r"$a = 20, d = 4$",
        r"$24 - 20 = 4$ and $28 - 24 = 4$, so $a = 20, d = 4$.",
        "How many seats are there in the $15^{\text{th}}$ row?", r"$76$ seats",
        r"$a_{15} = 20 + (15 - 1)(4) = 20 + 56 = 76$.",
        "Find the total number of seats in all $30$ rows of the stand.", r"$2340$ seats",
        r"$S_{30} = \frac{30}{2}[2(20) + 29(4)] = 15[40 + 116] = 15 \times 156 = 2340$.",
        "Sum of First n Terms", "Easy"
    ))
    items.append(case_q(
        "Monthly Salary Increments", "Arithmetic Progressions",
        "Priya starts a job with a monthly salary of ₹$25000$ in the first year and receives a fixed annual increment of ₹$1800$ per month each subsequent year.",
        "What will be her monthly salary in the $5^{\text{th}}$ year?", r"₹$32200$",
        r"$a_5 = 25000 + 4(1800) = 25000 + 7200 = ₹32200$.",
        "In which year will her monthly salary reach ₹$41200$?", r"$10^{\text{th}}$ year",
        r"$25000 + (n - 1)1800 = 41200 \implies 1800(n - 1) = 16200 \implies n - 1 = 9 \implies n = 10$.",
        "Calculate the total amount she earns in the first $10$ years (remember $12$ months per year).", r"₹$3972000$",
        r"Sum of monthly salaries for $10$ years $= \frac{10}{2}(25000 + 41200) = 5 \times 66200 = ₹331000$. Multiply by $12$ months: $331000 \times 12 = ₹3972000$.",
        "Sum of First n Terms", "Medium"
    ))
    items.append(case_q(
        "Potato Race Fitness Drill", "Arithmetic Progressions",
        "In a fitness drill, cones are placed in a straight line. The first cone is $5\text{ m}$ from the starting line, and subsequent cones are placed $3\text{ m}$ apart. A runner starts at the line, picks up the first cone, brings it back to the line, then runs to the second cone and brings it back, and so on for $10$ cones.",
        "Write the distances covered for the first three cones (round-trip).", r"$10\text{ m}, 16\text{ m}, 22\text{ m}$",
        r"Round-trip distances: $2(5) = 10\text{ m}$, $2(8) = 16\text{ m}$, $2(11) = 22\text{ m}$.",
        "How far does the runner run to pick up and return the $10^{\text{th}}$ cone?", r"$64\text{ m}$",
        r"$a_{10} = 10 + 9(6) = 64\text{ m}$.",
        "Find the total distance covered by the runner for all $10$ cones.", r"$370\text{ m}$",
        r"$S_{10} = \frac{10}{2}(10 + 64) = 5 \times 74 = 370\text{ m}$.",
        "Sum of First n Terms", "Medium"
    ))
    items.append(case_q(
        "Stacking Wooden Logs", "Arithmetic Progressions",
        "In a timber yard, $200$ logs are stacked in rows such that there are $20$ logs in the bottom row, $19$ in the next row, $18$ in the row above it, and so on.",
        "Write the AP representing the number of logs from bottom to top.", r"$20, 19, 18, \dots$",
        r"First term $a = 20$, common difference $d = -1$.",
        "How many rows are needed to stack all $200$ logs?", r"$16$ rows",
        r"$\frac{n}{2}[40 + (n - 1)(-1)] = 200 \implies n(41 - n) = 400 \implies n^2 - 41n + 400 = 0 \implies (n - 16)(n - 25) = 0$. Since $a_{25} = 20 - 24 = -4$ (impossible), $n = 16$.",
        "How many logs are in the top row?", r"$5$ logs",
        r"$a_{16} = 20 + 15(-1) = 5$ logs.",
        "Sum of First n Terms", "Medium"
    ))
    items.append(case_q(
        "Eco-Club Tree Plantation", "Arithmetic Progressions",
        "Students of a school planted trees in and around the school to reduce air pollution. It was decided that the number of trees each section of each class will plant is double the class number (e.g., Class 1 plants $2$ trees per section, Class 2 plants $4$ trees per section, up to Class 12). There are $3$ sections of each class.",
        "How many trees are planted by all sections of Class 1 and Class 2?", r"Class 1: $6$ trees, Class 2: $12$ trees",
        r"Class 1: $3 \times 2 = 6$ trees; Class 2: $3 \times 4 = 12$ trees.",
        "Write the AP for the total number of trees planted by Classes 1 to 12.", r"$6, 12, 18, \dots, 72$",
        r"First term $a = 6$, $d = 6$, $a_{12} = 3 \times 24 = 72$.",
        "Find the total number of trees planted by the entire school.", r"$468$ trees",
        r"$S_{12} = \frac{12}{2}(6 + 72) = 6 \times 78 = 468$ trees.",
        "Sum of First n Terms", "Easy"
    ))
    items.append(case_q(
        "Bicycle Production Target", "Arithmetic Progressions",
        "A bicycle factory increases its monthly production uniformly each month. It produced $1800$ bicycles in the $4^{\text{th}}$ month and $2600$ bicycles in the $8^{\text{th}}$ month.",
        "Find the monthly increase in production ($d$).", r"$200$ bicycles/month",
        r"$a + 7d - (a + 3d) = 2600 - 1800 \implies 4d = 800 \implies d = 200$.",
        "Find the production in the $1^{\text{st}}$ month.", r"$1200$ bicycles",
        r"$a + 3(200) = 1800 \implies a = 1200$.",
        "Find the total number of bicycles produced in the first $12$ months.", r"$27600$ bicycles",
        r"$S_{12} = \frac{12}{2}[2(1200) + 11(200)] = 6[2400 + 2200] = 6 \times 4600 = 27600$.",
        "Sum of First n Terms", "Easy"
    ))
    items.append(case_q(
        "Saving for a Laptop", "Arithmetic Progressions",
        "Rohan saves ₹$500$ in the first week and increases his weekly savings by ₹$150$ every subsequent week.",
        "How much does he save in the $12^{\text{th}}$ week?", r"₹$2150$",
        r"$a_{12} = 500 + 11(150) = 500 + 1650 = ₹2150$.",
        "In which week will his weekly saving be ₹$3500$?", r"$21^{\text{st}}$ week",
        r"$500 + (n - 1)150 = 3500 \implies 150(n - 1) = 3000 \implies n = 21$.",
        "What is his total savings at the end of $20$ weeks?", r"₹$38500$",
        r"$S_{20} = \frac{20}{2}[2(500) + 19(150)] = 10[1000 + 2850] = ₹38500$.",
        "Sum of First n Terms", "Easy"
    ))
    items.append(case_q(
        "Bridge Ladder Rungs", "Arithmetic Progressions",
        "A tapered ladder has $11$ rungs placed at equal intervals. The bottom rung is $45\text{ cm}$ long and the top rung is $25\text{ cm}$ long, with lengths decreasing uniformly.",
        "Find the common difference in the lengths of consecutive rungs from bottom to top.", r"$-2\text{ cm}$",
        r"$a = 45, a_{11} = 25 \implies 45 + 10d = 25 \implies 10d = -20 \implies d = -2\text{ cm}$.",
        "Find the length of the middle ($6^{\text{th}}$) rung.", r"$35\text{ cm}$",
        r"$a_6 = 45 + 5(-2) = 35\text{ cm}$.",
        "Find the total length of wood required for all $11$ rungs.", r"$385\text{ cm}$",
        r"$S_{11} = \frac{11}{2}(45 + 25) = \frac{11}{2}(70) = 385\text{ cm}$.",
        "Sum of First n Terms", "Easy"
    ))

    # Chapter 6: Triangles (8 Case Studies)
    items.append(case_q(
        "Scale Model of a Monument", "Triangles",
        "An architectural studio builds a $1 : 50$ scale model of a triangular glass facade $\triangle ABC$, forming a smaller similar triangle $\triangle PQR$. In the model, $PQ = 12\text{ cm}$, $QR = 16\text{ cm}$, and $PR = 20\text{ cm}$.",
        "Which similarity criterion guarantees $\triangle PQR \sim \triangle ABC$ when all side ratios are $1 : 50$?", r"SSS similarity criterion",
        r"Since all three pairs of corresponding sides are in the same ratio ($1:50$), SSS similarity applies.",
        "Find the lengths of the sides of the actual facade $\triangle ABC$ in metres.", r"$AB = 6\text{ m}$, $BC = 8\text{ m}$, $AC = 10\text{ m}$",
        r"$AB = 12 \times 50 = 600\text{ cm} = 6\text{ m}$; $BC = 16 \times 50 = 8\text{ m}$; $AC = 20 \times 50 = 10\text{ m}$.",
        "Find the perimeter of the actual facade $\triangle ABC$, and check whether $\triangle ABC$ is right-angled.", r"Perimeter $= 24\text{ m}$; Yes, right-angled at $B$",
        r"Perimeter $= 6 + 8 + 10 = 24\text{ m}$. Since $6^2 + 8^2 = 36 + 64 = 100 = 10^2$, $\angle B = 90^\circ$.",
        "Criteria for Similarity", "Easy"
    ))
    items.append(case_q(
        "Dividing a Triangular Plot", "Triangles",
        "A farmer has a triangular field $ABC$. He constructs a straight irrigation channel $DE$ parallel to side $BC$, where $D$ is on $AB$ and $E$ is on $AC$, such that $AD = 24\text{ m}$, $DB = 36\text{ m}$, and $AE = 20\text{ m}$.",
        "State the theorem used to relate $AD, DB, AE,$ and $EC$.", r"Basic Proportionality Theorem (Thales's Theorem)",
        r"A line drawn parallel to one side of a triangle divides the other two sides in the same ratio.",
        "Find the length $EC$ and total length $AC$.", r"$EC = 30\text{ m}$, $AC = 50\text{ m}$",
        r"$\frac{24}{36} = \frac{20}{EC} \implies \frac{2}{3} = \frac{20}{EC} \implies EC = 30\text{ m}$. Total $AC = 20 + 30 = 50\text{ m}$.",
        "If the channel $DE$ has length $18\text{ m}$, find the length of side $BC$.", r"$45\text{ m}$",
        r"$\triangle ADE \sim \triangle ABC$ (AA) $\implies \frac{DE}{BC} = \frac{AD}{AB} = \frac{24}{60} = \frac{2}{5} \implies \frac{18}{BC} = \frac{2}{5} \implies BC = 45\text{ m}$.",
        "Basic Proportionality Theorem", "Medium"
    ))
    items.append(case_q(
        "Shadow Measurement of a Flagpole", "Triangles",
        "At $4:00\text{ PM}$, a $1.6\text{ m}$ tall student casts a $2.4\text{ m}$ shadow on level ground. At the exact same moment, a nearby school flagpole casts a $15\text{ m}$ shadow.",
        "Why are the right triangles formed by the student and the flagpole with their shadows similar?", r"By AA similarity (both have a $90^\circ$ angle and equal sun elevation angles).",
        r"Both stand vertically ($90^\circ$ to ground) and the sun's rays hit at the same angle at the same time, so AA similarity holds.",
        "Find the height of the flagpole.", r"$10\text{ m}$",
        r"$\frac{H}{1.6} = \frac{15}{2.4} \implies H = \frac{15 \times 1.6}{2.4} = 10\text{ m}$.",
        "If a tree nearby is $12.5\text{ m}$ tall, what will be the length of its shadow at that same instant?", r"$18.75\text{ m}$",
        r"$\frac{12.5}{s} = \frac{1.6}{2.4} = \frac{2}{3} \implies s = \frac{37.5}{2} = 18.75\text{ m}$.",
        "Similarity of Triangles", "Easy"
    ))
    items.append(case_q(
        "Trapezium Bridge Truss", "Triangles",
        "A bridge truss is shaped as a trapezium $PQRS$ with $PQ \parallel SR$. Its diagonals $PR$ and $QS$ intersect at $O$, with $PQ = 18\text{ m}$ and $SR = 12\text{ m}$.",
        "Name two triangles in the truss that are similar and state the similarity criterion.", r"$\triangle POQ \sim \triangle ROS$ by AA similarity",
        r"$\angle OPQ = \angle ORS$ and $\angle OQP = \angle OSR$ (alternate interior angles since $PQ \parallel SR$), so $\triangle POQ \sim \triangle ROS$ (AA).",
        "If $OQ = 9\text{ m}$, find $OS$.", r"$6\text{ m}$",
        r"$\frac{OQ}{OS} = \frac{PQ}{SR} \implies \frac{9}{OS} = \frac{18}{12} = \frac{3}{2} \implies OS = 6\text{ m}$.",
        "If $OP = (x + 5)\text{ m}$ and $OR = (x + 1)\text{ m}$, find $x$ and $PR$.", r"$x = 7$; $PR = 20\text{ m}$",
        r"$\frac{x + 5}{x + 1} = \frac{3}{2} \implies 2x + 10 = 3x + 3 \implies x = 7$. Then $OP = 12\text{ m}, OR = 8\text{ m}$, so $PR = 20\text{ m}$.",
        "Criteria for Similarity", "Medium"
    ))
    items.append(case_q(
        "Mirror Height Measurement", "Triangles",
        "To measure the height of a clock tower, Meera places a small flat mirror horizontally on the ground $24\text{ m}$ away from the base of the tower. She steps back $2\text{ m}$ from the mirror until she can see the top of the tower reflected in the mirror. Her eye level is $1.5\text{ m}$ above the ground.",
        "By the law of reflection, which two angles are equal in the two triangles formed on either side of the mirror?", r"Angle of incidence equals angle of reflection (equal angles with the horizontal ground).",
        r"The angles made by the incident and reflected rays with the horizontal ground at the mirror are equal.",
        "Prove that the triangle formed by Meera and the mirror is similar to the triangle formed by the tower and the mirror.", r"AA similarity criterion",
        r"Both triangles have a $90^\circ$ angle (Meera and tower are vertical) and equal angles at the mirror, hence they are similar by AA.",
        "Calculate the height of the clock tower.", r"$18\text{ m}$",
        r"$\frac{H}{1.5} = \frac{24}{2} = 12 \implies H = 12 \times 1.5 = 18\text{ m}$.",
        "Criteria for Similarity", "Medium"
    ))
    items.append(case_q(
        "Roof Truss Support Beams", "Triangles",
        "In a triangular roof truss $\triangle ABC$, $D$ is a point on $BC$ such that $\angle ADC = \angle BAC$, $CA = 12\text{ m}$, and $CD = 8\text{ m}$.",
        "Show that $\triangle BAC \sim \triangle ADC$.", r"AA similarity ($\angle BAC = \angle ADC$ and $\angle C$ common)",
        r"$\angle BAC = \angle ADC$ (given) and $\angle C = \angle C$ (common). By AA similarity, $\triangle BAC \sim \triangle ADC$.",
        "Write the ratio of corresponding sides and express $CA^2$ in terms of $CB$ and $CD$.", r"$CA^2 = CB \cdot CD$",
        r"$\frac{CA}{CD} = \frac{CB}{CA} \implies CA^2 = CB \cdot CD$.",
        "Find the lengths $CB$ and $BD$.", r"$CB = 18\text{ m}$, $BD = 10\text{ m}$",
        r"$12^2 = CB \times 8 \implies CB = \frac{144}{8} = 18\text{ m}$. Hence $BD = CB - CD = 18 - 8 = 10\text{ m}$.",
        "Criteria for Similarity", "Medium"
    ))
    items.append(case_q(
        "Parallel Wire Brace", "Triangles",
        "In a kite frame $\triangle PQR$, a cross-brace $ST$ is attached with $S$ on $PQ$ and $T$ on $PR$. Measurements show $PS = 4.5\text{ cm}$, $SQ = 3\text{ cm}$, $PT = 6\text{ cm}$, and $TR = 4\text{ cm}$.",
        "Compute the ratios $\frac{PS}{SQ}$ and $\frac{PT}{TR}$.", r"Both equal $\frac{3}{2}$",
        r"$\frac{PS}{SQ} = \frac{4.5}{3} = \frac{3}{2}$ and $\frac{PT}{TR} = \frac{6}{4} = \frac{3}{2}$.",
        "Is $ST \parallel QR$? Name the theorem that justifies your answer.", r"Yes, by Converse of BPT",
        r"Since $\frac{PS}{SQ} = \frac{PT}{TR}$, by the Converse of Basic Proportionality Theorem, $ST \parallel QR$.",
        "If $QR = 12.5\text{ cm}$, find the length of the cross-brace $ST$.", r"$7.5\text{ cm}$",
        r"$\triangle PST \sim \triangle PQR$ (AA) $\implies \frac{ST}{QR} = \frac{PS}{PQ} = \frac{4.5}{7.5} = \frac{3}{5} \implies ST = \frac{3}{5} \times 12.5 = 7.5\text{ cm}$.",
        "Basic Proportionality Theorem", "Easy"
    ))
    items.append(case_q(
        "Dual-Pole Cable Crossing", "Triangles",
        "Two vertical poles $AB$ and $CD$ of heights $6\text{ m}$ and $12\text{ m}$ stand $18\text{ m}$ apart on level ground. Cables are stretched from $A$ to $D$ and from $C$ to $B$, intersecting at point $P$.",
        "Prove that $\triangle APB \sim \triangle DPC$.", r"AA similarity",
        r"Since $AB \parallel CD$, $\angle PAB = \angle PDC$ and $\angle PBA = \angle PCD$ (alternate interior angles), so $\triangle APB \sim \triangle DPC$ (AA).",
        "Find the ratio $AP : PD$.", r"$1 : 2$",
        r"$\frac{AP}{PD} = \frac{AB}{CD} = \frac{6}{12} = \frac{1}{2}$.",
        "Find the height of the intersection point $P$ above the ground.", r"$4\text{ m}$",
        r"Using $h = \frac{ab}{a + b}$ (from BPT/similarity): $h = \frac{6 \times 12}{6 + 12} = \frac{72}{18} = 4\text{ m}$.",
        "Criteria for Similarity", "Hard"
    ))

    # Chapter 7: Coordinate Geometry (8 Case Studies)
    items.append(case_q(
        "Campus Map Coordinates", "Coordinate Geometry",
        "On a school campus coordinate grid (1 unit = $10\text{ m}$), the Library is at $L(2, 3)$, the Science Lab is at $S(8, 3)$, and the Sports Complex is at $C(5, 7)$.",
        "Find the distance between the Library and the Science Lab in metres.", r"$60\text{ m}$",
        r"$LS = \sqrt{(8 - 2)^2 + (3 - 3)^2} = 6$ units $= 60\text{ m}$.",
        "Find the distance $LC$ and $SC$ in grid units, and classify $\triangle LSC$.", r"$LC = 5, SC = 5$; Isosceles triangle",
        r"$LC = \sqrt{(5 - 2)^2 + (7 - 3)^2} = \sqrt{9 + 16} = 5$; $SC = \sqrt{(5 - 8)^2 + (7 - 3)^2} = 5$. Since $LC = SC$, $\triangle LSC$ is isosceles.",
        "A drinking water kiosk is placed at the midpoint of $LS$, and a bench is placed at the point dividing $LC$ in the ratio $2 : 3$. Find both coordinates.", r"Kiosk $(5, 3)$, Bench $(3.2, 4.6)$",
        r"Midpoint of $LS = \left(\frac{2+8}{2}, 3\right) = (5, 3)$. Bench $= \left(\frac{2(5)+3(2)}{5}, \frac{2(7)+3(3)}{5}\right) = \left(\frac{16}{5}, \frac{23}{5}\right) = (3.2, 4.6)$.",
        "Distance and Section Formula", "Easy"
    ))
    items.append(case_q(
        "Drone Delivery Waypoints", "Coordinate Geometry",
        "A delivery drone flies in a straight line from Warehouse $A(-4, 2)$ to Drop-off Zone $B(6, 7)$.",
        "Find the coordinates of the midpoint $M$ of the flight path $AB$.", r"$(1, 4.5)$",
        r"$M = \left(\frac{-4 + 6}{2}, \frac{2 + 7}{2}\right) = (1, 4.5)$.",
        "In what ratio does the $y$-axis divide the segment $AB$?", r"$2 : 3$",
        r"On the $y$-axis, $x = 0$. $\frac{6k - 4}{k + 1} = 0 \implies k = \frac{4}{6} = \frac{2}{3}$, so ratio is $2 : 3$.",
        "Find the coordinates of the point $P$ on $AB$ such that $AP = \frac{3}{5}AB$.", r"$(2, 5)$",
        r"$AP : PB = 3 : 2$. $P = \left(\frac{3(6) + 2(-4)}{5}, \frac{3(7) + 2(2)}{5}\right) = \left(\frac{10}{5}, \frac{25}{5}\right) = (2, 5)$.",
        "Section Formula", "Medium"
    ))
    items.append(case_q(
        "Emergency Relay Tower", "Coordinate Geometry",
        "A telecom company wants to place a relay tower $T(x, 0)$ along a straight highway (represented by the $x$-axis) so that it is equidistant from two villages at $A(2, -5)$ and $B(-2, 9)$.",
        "Write the equation equating $TA^2$ and $TB^2$.", r"$(x - 2)^2 + 25 = (x + 2)^2 + 81$",
        r"$TA^2 = (x - 2)^2 + (0 + 5)^2$ and $TB^2 = (x + 2)^2 + (0 - 9)^2$.",
        "Find the coordinates of the relay tower $T$.", r"$(-7, 0)$",
        r"$x^2 - 4x + 29 = x^2 + 4x + 85 \implies -8x = 56 \implies x = -7$. Tower is at $(-7, 0)$.",
        "Calculate the distance from the relay tower $T$ to village $A$.", r"$\sqrt{106}$ units",
        r"$TA = \sqrt{(-7 - 2)^2 + (0 + 5)^2} = \sqrt{81 + 25} = \sqrt{106}$ units.",
        "Distance Formula", "Medium"
    ))
    items.append(case_q(
        "Quadrilateral Park Planning", "Coordinate Geometry",
        "Four corner lampposts of a park are located at $P(1, 2)$, $Q(4, 2)$, $R(6, 5)$, and $S(3, 5)$.",
        "Find the midpoints of diagonals $PR$ and $QS$.", r"Both are $(3.5, 3.5)$",
        r"Midpoint of $PR = \left(\frac{1+6}{2}, \frac{2+5}{2}\right) = (3.5, 3.5)$. Midpoint of $QS = \left(\frac{4+3}{2}, \frac{2+5}{2}\right) = (3.5, 3.5)$.",
        "What type of quadrilateral is $PQRS$ based on the midpoints of its diagonals?", r"Parallelogram",
        r"Since the diagonals bisect each other, $PQRS$ is a parallelogram.",
        "Check whether $PQRS$ is a rhombus or a rectangle by comparing side lengths and diagonal lengths.", r"Neither (sides $3$ and $\sqrt{13}$; diagonals $\sqrt{34}$ and $\sqrt{10}$)",
        r"$PQ = 3$, $QR = \sqrt{2^2 + 3^2} = \sqrt{13}$ (not equal, so not rhombus). $PR = \sqrt{5^2 + 3^2} = \sqrt{34}$, $QS = \sqrt{(-1)^2 + 3^2} = \sqrt{10}$ (not equal, so not rectangle).",
        "Distance and Section Formula", "Medium"
    ))
    items.append(case_q(
        "Circular Ferris Wheel", "Coordinate Geometry",
        "On a fairground map, the centre of a Ferris wheel's vertical projection is at $O(2, -3)$. One end of a diameter is at $A(5, 1)$.",
        "Find the radius of the Ferris wheel.", r"$5$ units",
        r"$r = OA = \sqrt{(5 - 2)^2 + (1 + 3)^2} = \sqrt{9 + 16} = 5$ units.",
        "Find the coordinates of the opposite end $B$ of the diameter $AB$.", r"$(-1, -7)$",
        r"Since $O(2, -3)$ is the midpoint of $AB$: $\frac{5 + x}{2} = 2 \implies x = -1$; $\frac{1 + y}{2} = -3 \implies y = -7$.",
        "Check whether the point $C(6, 0)$ lies inside, on, or outside the circle.", r"On the circle ($OC = 5$)",
        r"$OC = \sqrt{(6 - 2)^2 + (0 + 3)^2} = \sqrt{16 + 9} = 5 = r$, so $C$ lies on the circle.",
        "Distance and Section Formula", "Easy"
    ))
    items.append(case_q(
        "Trisection of a Cable Line", "Coordinate Geometry",
        "An underground fibre-optic cable runs straight from Junction $A(5, -6)$ to Junction $B(-1, 3)$. Two booster boxes $P$ and $Q$ are installed to divide $AB$ into three equal parts.",
        "Find the total length of the cable $AB$.", r"$3\sqrt{13}$ units",
        r"$AB = \sqrt{(-1 - 5)^2 + (3 + 6)^2} = \sqrt{36 + 81} = \sqrt{117} = 3\sqrt{13}$ units.",
        "Find the coordinates of the first booster box $P$ (closer to $A$).", r"$(3, -3)$",
        r"$P$ divides $AB$ in ratio $1 : 2$: $P = \left(\frac{1(-1) + 2(5)}{3}, \frac{1(3) + 2(-6)}{3}\right) = (3, -3)$.",
        "Find the coordinates of the second booster box $Q$, and find the ratio in which the $x$-axis divides $AB$.", r"$Q(1, 0)$; $x$-axis divides $AB$ in ratio $2 : 1$ (at $Q$)",
        r"$Q$ divides $AB$ in ratio $2 : 1$: $Q = \left(\frac{2(-1) + 5}{3}, \frac{2(3) - 6}{3}\right) = (1, 0)$. Since $Q$ has $y = 0$, the $x$-axis passes through $Q$ and divides $AB$ in ratio $2 : 1$.",
        "Section Formula", "Medium"
    ))
    items.append(case_q(
        "Right-Angled Courtyard", "Coordinate Geometry",
        "Three trees in a garden stand at $A(1, 1)$, $B(5, 1)$, and $C(1, 4)$.",
        "Find the lengths $AB, BC,$ and $AC$.", r"$AB = 4, BC = 5, AC = 3$",
        r"$AB = 5 - 1 = 4$; $AC = 4 - 1 = 3$; $BC = \sqrt{(5 - 1)^2 + (1 - 4)^2} = 5$.",
        "Verify that $\triangle ABC$ is a right-angled triangle.", r"Right-angled at $A$ since $AB^2 + AC^2 = BC^2$",
        r"$AB^2 + AC^2 = 16 + 9 = 25 = BC^2$, so by the converse of Pythagoras theorem, $\angle A = 90^\circ$.",
        "Find the area of $\triangle ABC$ and the coordinates of the midpoint of the hypotenuse $BC$.", r"Area $= 6$ sq. units; Midpoint $= (3, 2.5)$",
        r"Area $= \frac{1}{2} \times 4 \times 3 = 6$ sq. units. Midpoint of $BC = \left(\frac{5+1}{2}, \frac{1+4}{2}\right) = (3, 2.5)$.",
        "Distance Formula", "Easy"
    ))
    items.append(case_q(
        "Rhombus Kite Design", "Coordinate Geometry",
        "A kite frame is designed on a coordinate grid with vertices $A(3, 0)$, $B(6, 4)$, $C(3, 8)$, and $D(0, 4)$.",
        "Find the lengths of the four sides $AB, BC, CD,$ and $DA$.", r"All four sides equal $5$ units",
        r"$AB = \sqrt{3^2 + 4^2} = 5$, $BC = \sqrt{(-3)^2 + 4^2} = 5$, $CD = \sqrt{(-3)^2 + (-4)^2} = 5$, $DA = \sqrt{3^2 + (-4)^2} = 5$.",
        "Find the lengths of the diagonals $AC$ and $BD$.", r"$AC = 8$ units, $BD = 6$ units",
        r"$AC = 8 - 0 = 8$ units; $BD = 6 - 0 = 6$ units.",
        "Calculate the area of the kite $ABCD$ and the intersection point of its diagonals.", r"Area $= 24$ sq. units; Intersection $= (3, 4)$",
        r"Area of rhombus $= \frac{1}{2} \times AC \times BD = \frac{1}{2} \times 8 \times 6 = 24$ sq. units. Midpoint of $AC$ and $BD = (3, 4)$.",
        "Distance Formula", "Easy"
    ))

    return items

if __name__ == "__main__":
    cs1 = get_case_studies_part1()
    print("Case Studies Part 1 count:", len(cs1))
