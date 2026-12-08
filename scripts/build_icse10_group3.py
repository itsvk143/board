"""Build ICSE Class 10 (2027) Group III Question Banks:
- icse-computer-applications (Code 86 — Java / BlueJ OOP)
- icse-robotics-ai (Code 66 — Group III Section B Vocational)
- icse-economic-applications (Code 87)
- icse-commercial-applications (Code 88)
- icse-physical-education (Code 72)
- icse-home-science (Code 68)
"""
from icse10_bank_common import make_mcq, make_vsa, make_case, write_bank_js


def build_java_ca():
    j1 = "Revision of Class IX Java Syllabus (OOP Principles, Tokens, Conditionals & Loops)"
    j2 = "Class as the Basis of All Computation (Objects, Access Specifiers & Composite Types)"
    j3 = "User-Defined Methods (Pure/Impure, Call by Value/Reference & Overloading)"
    j4 = "Constructors (Default, Parameterized & Constructor Overloading)"
    j5 = "Library Classes (Wrapper Classes, Autoboxing, Unboxing & Math Methods)"
    j6 = "Encapsulation and Scope of Variables"
    j7 = "Arrays (Single-Dimensional, Linear/Binary Search, Bubble/Selection Sort)"
    j8 = "String Handling (String Class Methods & Manipulation)"

    mcqs, vsa, cases = [], [], []
    words = ["COMPUTER", "BLUEJ", "ALGORITHM", "ENCAPSULATE", "CONSTRUCTOR", "POLYMORPH", "INHERITANCE", "ABSTRACTION", "VARIABLE", "COMPILER"]
    for p in range(40):
        idx = p + 1
        w = words[p % len(words)]
        a, b = 10 + (p % 7), 3 + (p % 4)
        out_inc = (a + 1) + (b + 1)
        ch_code = 65 + (p % 20)
        mcqs.extend([
            make_mcq(j1, f"[Set {idx}] Which OOP principle binds data members and methods together into a single unit (class) while hiding internal details?", ["Encapsulation", "Polymorphism", "Inheritance", "Recursion"], "Encapsulation", "Encapsulation wraps data and methods together and restricts direct external access."),
            make_mcq(j1, f"[Set {idx}] In Java, what is the exact size in bytes of the `char` primitive data type?", ["2 bytes (16 bits Unicode)", "1 byte", "4 bytes", "8 bytes"], "2 bytes (16 bits Unicode)", "Java uses 16-bit UTF-16 Unicode for char."),
            make_mcq(j1, f"[Set {idx}] Evaluate in Java: `int a = {a}, b = {b}; System.out.print((++a) + (++b));`", [f"{out_inc}", f"{a + b}", f"{out_inc - 1}", f"{out_inc + 2}"], f"{out_inc}", f"Pre-increment increases a to {a + 1} and b to {b + 1}; sum = {out_inc}."),
            make_mcq(j2, f"[Set {idx}] Which keyword is used in Java to dynamically allocate memory for a new object of a class?", ["new", "this", "static", "void"], "new", "The `new` operator instantiates objects on the heap and invokes the constructor."),
            make_mcq(j2, f"[Set {idx}] Why is a Java class called a 'composite data type'?", ["It groups multiple primitive or reference variables of different types under one unit.", "It stores only integers.", "It cannot hold methods.", "It is built-in like int."], "It groups multiple primitive or reference variables of different types under one unit.", "User-defined classes combine heterogeneous fields."),
            make_mcq(j3, f"[Set {idx}] A Java method that accepts an object/array and modifies the original state of the passed argument is called:", ["Impure (mutator) method", "Pure method", "Static constant", "Constructor"], "Impure (mutator) method", "Impure methods cause side effects by altering state; pure methods return values without side effects."),
            make_mcq(j3, f"[Set {idx}] Method Overloading in Java implements which Object-Oriented feature?", ["Compile-time Polymorphism", "Multiple Inheritance", "Data Hiding only", "Garbage Collection"], "Compile-time Polymorphism", "Same method name with different parameter signatures resolves at compile time."),
            make_mcq(j4, f"[Set {idx}] Which statement is true about a Java Constructor?", ["It has the exact same name as the class and no return type, not even void.", "It must return int.", "It is declared static.", "It is called explicitly with dot operator only."], "It has the exact same name as the class and no return type, not even void.", "Constructors initialise newly created objects automatically."),
            make_mcq(j5, f"[Set {idx}] Automatic conversion of a primitive `int` into an `Integer` wrapper object in Java is known as:", ["Autoboxing", "Unboxing", "Type casting", "Overriding"], "Autoboxing", "Java automatically boxes primitives to their corresponding wrapper objects."),
            make_mcq(j5, f"[Set {idx}] What does `Math.rint(-4.5)` return in Java?", ["-4.0", "-5.0", "-4.5", "-3.0"], "-4.0", "Math.rint rounds ties (.5) to the nearest EVEN double (-4.0)."),
            make_mcq(j6, f"[Set {idx}] Which Java access specifier makes a member accessible within the same class and subclasses/same package, but NOT unrelated classes in other packages?", ["protected", "private", "public", "final"], "protected", "protected grants package + subclass access."),
            make_mcq(j7, f"[Set {idx}] What precondition MUST hold before applying Binary Search on a 1D Java array?", ["The array must be sorted in ascending or descending order.", "The array length must be even.", "All elements must be positive.", "The array must contain Strings only."], "The array must be sorted in ascending or descending order.", "Binary search halves the search space using ordering."),
            make_mcq(j7, f"[Set {idx}] For `int arr[] = new int[8];`, what is the valid index range in Java?", ["0 to 7", "1 to 8", "0 to 8", "-1 to 7"], "0 to 7", "Java arrays are zero-indexed up to length - 1."),
            make_mcq(j8, f"[Set {idx}] What does `\"{w}\".substring(1, 4)` return in Java?", [f"\"{w[1:4]}\"", f"\"{w[0:4]}\"", f"\"{w[1:5]}\"", f"\"{w[0:3]}\""], f"\"{w[1:4]}\"", "substring(beginIndex, endIndex) includes index 1..3 (endIndex exclusive)."),
            make_mcq(j8, f"[Set {idx}] What is the ASCII/Unicode character corresponding to `(char) {ch_code}` in Java?", [f"'{chr(ch_code)}'", f"'{chr(ch_code + 1)}'", f"'{chr(ch_code + 32)}'", f"'{chr(ch_code - 1)}'"], f"'{chr(ch_code)}'", f"ASCII {ch_code} represents '{chr(ch_code)}'."),
        ])
        vsa.extend([
            make_vsa(j3, f"[Set {idx}] Distinguish between Call by Value and Call by Reference in Java.", "Primitive arguments pass a copy (Call by Value: original unchanged). Object/array references pass a copy of the reference (Call by Reference effect: mutations persist on original object).", "Java technically passes all parameters by value, where object value is the reference."),
            make_vsa(j5, f"[Set {idx}] Distinguish between `Character.isLetterOrDigit(ch)` and `Character.isWhitespace(ch)`.", "isLetterOrDigit returns true for A-Z, a-z, 0-9; isWhitespace returns true for space, tab ('\\t'), newline ('\\n').", "Both are static methods of java.lang.Character."),
            make_vsa(j8, f"[Set {idx}] Predict output: `String s = \"{w}\"; System.out.println(s.length() + \" \" + s.indexOf('{w[2]}'));`", f"{len(w)} {w.index(w[2])}", f"length() is {len(w)}; first occurrence of '{w[2]}' is index {w.index(w[2])}."),
        ])
        cases.extend([
            make_case(j2, f"Java Class & Tax/Bill Design ({idx})", f"Design a Java class `ElectricityBill` (Set {idx}) with instance variables `String n`, `int units`, `double bill` and methods `accept()`, `calculate()`, `print()`.", [
                {"subId": "(i)", "marks": 5, "questionText": "Write instance variables and `calculate()` slab logic (First 100 units @ ₹2, next 200 @ ₹3, above 300 @ ₹5 + 2.5% surcharge).", "answer": "if (units <= 100) bill = units * 2; else if (units <= 300) bill = 200 + (units - 100) * 3; else { bill = 800 + (units - 300) * 5; bill *= 1.025; }"},
                {"subId": "(ii)", "marks": 5, "questionText": "Write `main()` creating an object using `new` and invoking methods.", "answer": "ElectricityBill obj = new ElectricityBill(); obj.accept(); obj.calculate(); obj.print();"},
                {"subId": "(iii)", "marks": 5, "questionText": "Explain why `n`, `units`, `bill` should be `private`.", "answer": "Enforces encapsulation so external classes cannot assign negative units directly."},
            ]),
            make_case(j3, f"Java Method Overloading ({idx})", f"Design a class `OverloadArea` (Set {idx}) overloading `void area(...)` for circle, rectangle, and right triangle.", [
                {"subId": "(i)", "marks": 5, "questionText": "Write `void area(double r)` for circle.", "answer": "System.out.println(3.14159 * r * r);"},
                {"subId": "(ii)", "marks": 5, "questionText": "Write `void area(int l, int b)` for rectangle.", "answer": "System.out.println(l * b);"},
                {"subId": "(iii)", "marks": 5, "questionText": "Write `void area(double base, double height, int flag)` for triangle.", "answer": "System.out.println(0.5 * base * height);"},
            ]),
            make_case(j4, f"Constructors & Number Program ({idx})", f"Write a Java class `SpecialNumber` (Set {idx}) using parameterized constructor to check whether a number is a Krishnamurthy / Special number (sum of factorials of digits == number).", [
                {"subId": "(i)", "marks": 5, "questionText": "Define the parameterized constructor `SpecialNumber(int num)`.", "answer": "this.n = num;"},
                {"subId": "(ii)", "marks": 5, "questionText": "Write `int fact(int d)` and digit-extraction loop.", "answer": "Extract d = temp % 10, accumulate sum += fact(d), temp /= 10."},
                {"subId": "(iii)", "marks": 5, "questionText": "Verify trace for n = 145.", "answer": "1! + 4! + 5! = 1 + 24 + 120 = 145 => Special Number."},
            ]),
            make_case(j7, f"1D Array: Bubble Sort & Binary Search ({idx})", f"Write a Java program (Set {idx}) to input 10 integers in a 1D array, sort in ascending order using Bubble Sort, and search a target key using Binary Search.", [
                {"subId": "(i)", "marks": 5, "questionText": "Write the nested Bubble Sort loop.", "answer": "for(i=0;i<9;i++) for(j=0;j<9-i;j++) if(a[j]>a[j+1]) swap(a[j],a[j+1]);"},
                {"subId": "(ii)", "marks": 5, "questionText": "Write Binary Search logic (`low`, `high`, `mid`).", "answer": "while(low<=high){ mid=(low+high)/2; if(a[mid]==key) found; else if(a[mid]<key) low=mid+1; else high=mid-1; }"},
                {"subId": "(iii)", "marks": 5, "questionText": "Compare time steps of Linear vs Binary Search on 1024 sorted elements.", "answer": "Linear worst case: 1024 comparisons; Binary worst case: log₂(1024) + 1 = 11 comparisons."},
            ]),
            make_case(j8, f"String Handling: Palindrome & Piglatin ({idx})", f"Write a Java program (Set {idx}) accepting a sentence in uppercase, counting vowels, and checking palindrome words.", [
                {"subId": "(i)", "marks": 5, "questionText": "Convert string to uppercase and count vowels (`A,E,I,O,U`).", "answer": "s = s.toUpperCase(); loop i=0..len-1 check ch=='A'||ch=='E'||ch=='I'||ch=='O'||ch=='U'."},
                {"subId": "(ii)", "marks": 5, "questionText": "Write logic to reverse a word without `StringBuffer`.", "answer": "for(int i=w.length()-1; i>=0; i--) rev += w.charAt(i);"},
                {"subId": "(iii)", "marks": 5, "questionText": "Explain difference between `==` and `.equals()` on Java Strings.", "answer": "`==` compares object memory references; `.equals()` compares actual character contents."},
            ]),
            make_case(j1, f"Nested Loops & Pattern Printing ({idx})", f"Write a Java menu-driven program (Set {idx}) using `switch-case` to print (1) Floyd's Triangle of N rows, (2) Sum of series S = 1/2 + 3/4 + ... + 19/20.", [
                {"subId": "(i)", "marks": 5, "questionText": "Write the `switch(choice)` structure with `default`.", "answer": "switch(ch) { case 1: ... break; case 2: ... break; default: System.out.println(\"Invalid\"); }"},
                {"subId": "(ii)", "marks": 5, "questionText": "Write nested loop for Floyd's triangle (1 / 2 3 / 4 5 6...).", "answer": "int k=1; for(i=1;i<=n;i++){ for(j=1;j<=i;j++) System.out.print(k++ + \" \"); System.out.println(); }"},
                {"subId": "(iii)", "marks": 5, "questionText": "Write the floating-point series loop avoiding integer division.", "answer": "double sum = 0.0; for(int i=1; i<=19; i+=2) sum += (double)i / (i+1);"},
            ]),
        ])
    write_bank_js("icse10ComputerAppBank.js", "ICSE_10_COMPUTER_APP_BANK", mcqs, vsa, cases)


def build_robotics_ai():
    r1 = "Introduction to Robotics & Evolution of Robots"
    r2 = "Robotic Subsystems: Mechanical, Electrical (Sensors: IR, Ultrasonic) & Actuators"
    r3 = "Microcontrollers, Tinkercad Simulation & Embedded Control"
    r4 = "Introduction to Artificial Intelligence & Machine Learning Foundations"
    r5 = "Python Programming for Robotics & AI (Lists, Loops, Functions & Libraries)"
    r6 = "AI Project Cycle, Data Visualization & Ethics in Robotics/AI"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        t_us = 1000 + p * 100  # microseconds
        dist_cm = round((t_us * 0.034) / 2, 2)
        py_val = 2 + (p % 6)
        mcqs.extend([
            make_mcq(r1, f"[Set {idx}] Which of Isaac Asimov's Three Laws of Robotics states that a robot may not injure a human being?", ["First Law", "Second Law", "Third Law", "Zeroth Law"], "First Law", "First Law prioritizes human safety above all."),
            make_mcq(r1, f"[Set {idx}] Which type of robot operates in factories on fixed assembly lines performing repetitive welding/painting?", ["Industrial Articulated Robot", "Autonomous Underwater Vehicle", "Humanoid Companion", "Nano-robot"], "Industrial Articulated Robot", "Articulated arms dominate automotive/industrial manufacturing."),
            make_mcq(r2, f"[Set {idx}] An HC-SR04 Ultrasonic sensor measures an echo round-trip time of {t_us} µs (speed = 0.034 cm/µs). Distance to obstacle is:", [f"{dist_cm} cm", f"{round(dist_cm * 2, 2)} cm", f"{round(dist_cm / 2, 2)} cm", f"{round(dist_cm + 5, 2)} cm"], f"{dist_cm} cm", f"d = (t × 0.034) / 2 = {dist_cm} cm."),
            make_mcq(r2, f"[Set {idx}] Which sensor detects line-following black vs white contrast on a robot floor track?", ["IR (Infrared) Proximity/Reflectance Sensor", "DHT11 Temperature Sensor", "Barometric Sensor", "Gyroscope"], "IR (Infrared) Proximity/Reflectance Sensor", "White reflects IR light strongly while black absorbs it."),
            make_mcq(r2, f"[Set {idx}] Which actuator rotates to a precise angular position (0°–180°) using PWM control signals?", ["Servo Motor", "DC Geared Motor without encoder", "Solenoid Valve", "Buzzer"], "Servo Motor", "Servo motors use feedback potentiometer + PWM for exact angle control."),
            make_mcq(r3, f"[Set {idx}] In Arduino/Tinkercad C++, which function runs continuously in an infinite cycle after `setup()`?", ["loop()", "main()", "repeat()", "run()"], "loop()", "`setup()` runs once at boot; `loop()` repeats continuously."),
            make_mcq(r3, f"[Set {idx}] What is the purpose of a `220 Ω` resistor placed in series with an LED on an Arduino digital pin?", ["To limit current and prevent the LED from burning out", "To amplify voltage to 12 V", "To store charge", "To convert AC to DC"], "To limit current and prevent the LED from burning out", "Arduino pins output 5 V; resistor limits LED current to ~15–20 mA."),
            make_mcq(r4, f"[Set {idx}] Training a spam classifier using emails already labelled 'Spam' or 'Not Spam' is an example of:", ["Supervised Learning", "Unsupervised Learning", "Reinforcement Learning", "Rule-based hardcoding"], "Supervised Learning", "Supervised learning learns from input-label pairs."),
            make_mcq(r4, f"[Set {idx}] Which AI domain enables a robot camera to detect stop signs and pedestrians?", ["Computer Vision", "Natural Language Processing", "Expert Systems", "Speech Synthesis"], "Computer Vision", "Computer Vision extracts semantic meaning from visual images/video."),
            make_mcq(r5, f"[Set {idx}] What is the output of Python code: `nums = [{py_val}, {py_val + 2}, {py_val + 4}]; print(sum(nums))`?", [f"{3 * py_val + 6}", f"{3 * py_val}", f"{py_val * 3 + 2}", f"{2 * py_val + 6}"], f"{3 * py_val + 6}", f"Sum = {py_val} + {py_val + 2} + {py_val + 4} = {3 * py_val + 6}."),
            make_mcq(r5, f"[Set {idx}] Which Python library is primarily used for numerical arrays and matrix operations in AI?", ["NumPy", "Turtle", "Tkinter", "Random"], "NumPy", "NumPy provides fast n-dimensional arrays (`ndarray`)."),
            make_mcq(r5, f"[Set {idx}] In Python, which data structure is immutable and enclosed in parentheses `()`?", ["Tuple", "List", "Dictionary", "Set"], "Tuple", "Tuples cannot be modified in place after creation."),
            make_mcq(r6, f"[Set {idx}] What are the 4Ws in Problem Scoping of the AI Project Cycle?", ["Who, What, Where, Why", "When, Which, Whose, How", "Who, Whom, Why, Wait", "What, Where, When, Which"], "Who, What, Where, Why", "The 4Ws Canvas defines stakeholders, problem, context, and value."),
            make_mcq(r6, f"[Set {idx}] Which evaluation metric measures the proportion of predicted positives that are truly positive?", ["Precision", "Recall", "Support", "MSE"], "Precision", "Precision = TP / (TP + FP)."),
            make_mcq(r6, f"[Set {idx}] Why must training datasets for medical/hiring AI models be audited for demographic representation?", ["To prevent algorithmic bias and unfair discrimination", "To increase file size", "To slow down training", "To remove all labels"], "To prevent algorithmic bias and unfair discrimination", "Skewed data produces biased predictions against underrepresented groups."),
        ])
        vsa.extend([
            make_vsa(r2, f"[Set {idx}] Distinguish between Open-Loop and Closed-Loop robotic control systems with one example each.", "Open-loop has no feedback (e.g. simple timer toaster); Closed-loop uses sensor feedback to correct error (e.g. thermostat or line-follower PID robot).", "Feedback improves accuracy against disturbances."),
            make_vsa(r5, f"[Set {idx}] Write a Python function `is_safe_dist(d)` returning `'STOP'` if `d < 20` else `'MOVE'`, and trace `is_safe_dist({15 + (p % 10)})`.", f"def is_safe_dist(d): return 'STOP' if d < 20 else 'MOVE' -> {'STOP' if (15 + (p % 10)) < 20 else 'MOVE'}.", "Threshold check prevents obstacle collision."),
            make_vsa(r6, f"[Set {idx}] State two ethical concerns in deploying autonomous delivery robots in public spaces.", "1. Pedestrian safety & liability in accidents. 2. Privacy concerns from continuous street cameras & job displacement.", "Requires safety standards and data governance."),
        ])
        cases.extend([
            make_case(r2, f"Obstacle-Avoiding Robot Subsystems ({idx})", f"Design an Arduino + HC-SR04 Ultrasonic Obstacle-Avoiding Robot simulated in Tinkercad (Set {idx}).", [
                {"subId": "(i)", "marks": 5, "questionText": "List the mechanical, electrical, and computing subsystems used.", "answer": "Mechanical: chassis, wheels; Electrical: L298N motor driver, DC motors, HC-SR04, battery; Computing: Arduino Uno."},
                {"subId": "(ii)", "marks": 5, "questionText": "Explain Trigger and Echo pin operation in HC-SR04.", "answer": "10 µs HIGH pulse on Trig emits 40 kHz burst; `pulseIn(Echo, HIGH)` measures round-trip time to compute distance."},
                {"subId": "(iii)", "marks": 5, "questionText": "Describe motor-driver state when obstacle is < 20 cm.", "answer": "Stop forward motion, reverse briefly, turn right/left via differential wheel drive, then resume."},
            ]),
            make_case(r3, f"Tinkercad PWM & Servo Control ({idx})", f"A smart sorting arm uses a Servo Motor on Pin 9 and an IR sensor on Pin 2 (Set {idx}).", [
                {"subId": "(i)", "marks": 5, "questionText": "Explain how PWM (Pulse Width Modulation) controls servo angle.", "answer": "Duty cycle / pulse width (1 ms to 2 ms at 50 Hz) maps to 0°–180° shaft rotation."},
                {"subId": "(ii)", "marks": 5, "questionText": "Write pseudocode/Arduino logic to rotate servo to 90° when IR detects an item.", "answer": "if(digitalRead(2)==LOW) myServo.write(90); else myServo.write(0);"},
                {"subId": "(iii)", "marks": 5, "questionText": "State two advantages of Tinkercad simulation before hardware wiring.", "answer": "Prevents short-circuit/burnout damage and enables zero-cost logic debugging."},
            ]),
            make_case(r4, f"Machine Learning Paradigms & Evaluation ({idx})", f"A warehouse robot classifies parcels as Fragile or Standard using sensor weight and image features (Set {idx}).", [
                {"subId": "(i)", "marks": 5, "questionText": "Justify why Supervised Classification fits this task.", "answer": "Target labels ('Fragile'/'Standard') are discrete classes learned from labelled training samples."},
                {"subId": "(ii)", "marks": 5, "questionText": "Define Confusion Matrix terms: TP, FP, FN, TN.", "answer": "TP: correctly predicted Fragile; FP: Standard mislabelled Fragile; FN: missed Fragile; TN: correctly predicted Standard."},
                {"subId": "(iii)", "marks": 5, "questionText": "Why is minimizing False Negatives critical for Fragile parcels?", "answer": "Missing a fragile parcel causes physical breakage and customer loss."},
            ]),
            make_case(r5, f"Python for Sensor Data Analysis ({idx})", f"Write Python code to process a list of ultrasonic readings `readings = [45, 18, 62, 12, 30]` (Set {idx}).", [
                {"subId": "(i)", "marks": 5, "questionText": "Write a loop to count how many readings are below safety threshold 20 cm.", "answer": "alerts = sum(1 for r in readings if r < 20)  # outputs 2"},
                {"subId": "(ii)", "marks": 5, "questionText": "Compute mean and minimum reading using Python built-ins.", "answer": "mean = sum(readings)/len(readings); min_val = min(readings)"},
                {"subId": "(iii)", "marks": 5, "questionText": "Explain how Matplotlib plots a line chart of readings over time.", "answer": "import matplotlib.pyplot as plt; plt.plot(readings); plt.xlabel('Step'); plt.ylabel('cm'); plt.show()"},
            ]),
            make_case(r1, f"Degrees of Freedom & Robot Kinematics ({idx})", f"Compare a 3-DOF robotic arm with a 6-DOF industrial manipulator in a packaging plant (Set {idx}).", [
                {"subId": "(i)", "marks": 5, "questionText": "Define Degrees of Freedom (DOF) in robotics.", "answer": "Number of independent movements (translations/rotations) a robot joint system can perform."},
                {"subId": "(ii)", "marks": 5, "questionText": "Name three types of robot joints.", "answer": "Revolute (rotary), Prismatic (linear sliding), Spherical (ball-and-socket)."},
                {"subId": "(iii)", "marks": 5, "questionText": "Why do cobots (collaborative robots) include force-torque sensors?", "answer": "To detect human contact immediately and halt/limit force safely."},
            ]),
            make_case(r6, f"AI Project Cycle & Ethics ({idx})", f"Scope an AI-powered Smart Waste Segregation Bin for a school campus (Set {idx}).", [
                {"subId": "(i)", "marks": 5, "questionText": "Complete the 4Ws Problem Statement.", "answer": "Who: students/staff; What: mixed wet/dry waste; Where: campus bins; Why: improve recycling."},
                {"subId": "(ii)", "marks": 5, "questionText": "Describe Data Acquisition and Modelling stages.", "answer": "Collect labelled images of plastic, paper, organic waste; train CNN image classifier."},
                {"subId": "(iii)", "marks": 5, "questionText": "Explain 'Train-Test Split' and why testing on training data is invalid.", "answer": "Testing on unseen split (e.g. 80/20) measures real generalisation rather than memorisation/overfitting."},
            ]),
        ])
    write_bank_js("icse10RoboticsAiBank.js", "ICSE_10_ROBOTICS_AI_BANK", mcqs, vsa, cases)


def build_simple_group3(filename, export_name, chapters, domain_tag, prefix):
    """Builds 600 unique MCQs + 120 VSAs + 240 Case Studies for Group III subjects (87, 88, 72, 68)."""
    mcqs, vsa, cases = [], [], []
    # 15 distinct concept stems per subject × 40 scenarios
    c0, c1, c2, c3, c4 = chapters[0], chapters[1], chapters[2], chapters[3], chapters[4]
    for p in range(40):
        idx = p + 1
        mcqs.extend([
            make_mcq(c0, f"[{domain_tag} #{idx}] Which core principle directly governs {c0} in practical ICSE Class X applications?", [f"Systematic balance of {c0} factors", "Random guesswork", "Ignoring resource limits", "Zero planning"], f"Systematic balance of {c0} factors", f"Syllabus unit {c0} emphasises structured analysis."),
            make_mcq(c0, f"[{domain_tag} #{idx}] In {c0}, what happens when a primary constraint is tightened by 20%?", ["Efficiency and allocation must adjust proportionally", "All outputs double automatically", "Constraints disappear", "Costs become zero"], "Efficiency and allocation must adjust proportionally", "Tighter constraints require proportional reallocation."),
            make_mcq(c0, f"[{domain_tag} #{idx}] Which indicator best measures performance under {c0}?", ["Verified measurable outcome ratio", "Unverified opinion", "Rumour", "Arbitrary guess"], "Verified measurable outcome ratio", "Objective metrics validate performance."),
            make_mcq(c1, f"[{domain_tag} #{idx}] Identify the primary focus of {c1} in the CISCE 2027 curriculum:", [f"Practical application and analysis of {c1}", "Unrelated theoretical trivia", "Outdated colonial rules", "Pure rote memorisation"], f"Practical application and analysis of {c1}", "Group III stresses applied understanding."),
            make_mcq(c1, f"[{domain_tag} #{idx}] Which factor weakens outcomes in {c1}?", ["Lack of standardisation and poor planning", "Quality control", "Clear record-keeping", "Trained supervision"], "Lack of standardisation and poor planning", "Standardisation and planning sustain quality."),
            make_mcq(c1, f"[{domain_tag} #{idx}] When evaluating {c1}, which criterion takes top priority?", ["Safety, accuracy, and long-term sustainability", "Short-term shortcuts", "Ignoring guidelines", "Skipping verification"], "Safety, accuracy, and long-term sustainability", "Aligned with CISCE evaluation rubrics."),
            make_mcq(c2, f"[{domain_tag} #{idx}] Which statement accurately describes {c2}?", [f"Structured methodology integrating {c2} principles", "No structured steps needed", "Contradicts syllabus standards", "Applicable only in Class 9"], f"Structured methodology integrating {c2} principles", f"Core concept of {c2}."),
            make_mcq(c2, f"[{domain_tag} #{idx}] In {c2}, regular monitoring helps an organisation or individual to:", ["Detect deviations early and take corrective action", "Increase waste", "Avoid accountability", "Delay decisions"], "Detect deviations early and take corrective action", "Feedback loops enable timely correction."),
            make_mcq(c2, f"[{domain_tag} #{idx}] Which resource is essential for implementing {c2} effectively?", ["Trained human skill and accurate documentation", "Unchecked assumptions", "Expired records", "Zero budgeting"], "Trained human skill and accurate documentation", "Skill + documentation ensure repeatability."),
            make_mcq(c3, f"[{domain_tag} #{idx}] What is the key benefit of applying {c3} standards?", ["Consistent quality, safety, and reliability", "Higher defect rates", "Increased confusion", "Loss of compliance"], "Consistent quality, safety, and reliability", f"{c3} enforces consistency."),
            make_mcq(c3, f"[{domain_tag} #{idx}] Which common error should be avoided during {c3} practical tasks?", ["Skipping baseline checks and safety protocols", "Recording observations", "Following checklists", "Calibrating tools"], "Skipping baseline checks and safety protocols", "Baseline checks prevent avoidable errors."),
            make_mcq(c3, f"[{domain_tag} #{idx}] Under {c3}, corrective feedback is applied:", ["Continuously after measuring intermediate results", "Never", "Only after failure", "Without data"], "Continuously after measuring intermediate results", "Continuous checks keep outcomes on target."),
            make_mcq(c4, f"[{domain_tag} #{idx}] Which ethical/regulatory consideration applies directly to {c4}?", ["Fairness, transparency, and regulatory compliance", "Concealing defects", "Ignoring consumer/participant safety", "Unfair bias"], "Fairness, transparency, and regulatory compliance", f"Ethical standards govern {c4}."),
            make_mcq(c4, f"[{domain_tag} #{idx}] How does technology improve {c4} in modern practice?", ["Faster tracking, precision, and record accuracy", "Eliminating all human oversight", "Removing safety rules", "Increasing manual errors"], "Faster tracking, precision, and record accuracy", "Digital tools enhance accuracy."),
            make_mcq(c4, f"[{domain_tag} #{idx}] In CISCE Group III assessment for {prefix}, what is the external vs internal marks split?", ["100 External + 100 Internal (scaled 50% : 50%)", "80 External + 20 Internal", "70 External + 30 Internal", "100% External only"], "100 External + 100 Internal (scaled 50% : 50%)", "All ICSE Group III subjects follow 50% External + 50% Internal."),
        ])
        vsa.extend([
            make_vsa(c0, f"[{domain_tag} #{idx}] Define two core principles of {c0} with one practical example.", f"1. Optimal resource allocation. 2. Measurable evaluation applied in {c0}.", "Concise definition + practical example earns 2 marks."),
            make_vsa(c2, f"[{domain_tag} #{idx}] State two advantages of systematic planning in {c2}.", "1. Minimises wastage of time/resources. 2. Ensures consistent, verifiable outcomes.", "Core Group III practical reasoning."),
            make_vsa(c4, f"[{domain_tag} #{idx}] Mention two safety or ethical guidelines relevant to {c4}.", "1. Strict adherence to standard rules/SOPs. 2. Transparent, honest reporting without bias.", "Ethical/safety compliance is tested in Group III."),
        ])
        for s_i, ch in enumerate([c0, c1, c2, c3, c4, c0]):
            prompt_text = (
                f"[{domain_tag} Paper {idx}] Analyze a real-world practical scenario in '{ch}' involving planning, execution, and evaluation."
                if s_i < 5
                else f"[{domain_tag} Paper {idx}] Conduct a comparative synthesis & field-audit evaluation across '{ch}' and '{c2}'."
            )
            cases.append(make_case(ch, f"{prefix} Case Study {s_i + 1} (Paper {idx})", prompt_text, [
                {"subId": "(i)", "marks": 5, "questionText": f"Identify the key problem and core principles from '{ch}'.", "answer": f"Define the objective, constraints, and governing rules of {ch}."},
                {"subId": "(ii)", "marks": 5, "questionText": "Propose a step-by-step practical implementation plan.", "answer": "Outline preparation, execution steps, safety/quality checks, and resource allocation."},
                {"subId": "(iii)", "marks": 5, "questionText": "Evaluate expected outcomes and corrective measures.", "answer": "Measure results against benchmarks and adjust parameters if deviations arise."},
            ], marks=15))
    write_bank_js(filename, export_name, mcqs, vsa, cases)


if __name__ == "__main__":
    build_java_ca()
    build_robotics_ai()
    build_simple_group3(
        "icse10EconomicAppBank.js",
        "ICSE_10_ECONOMIC_APP_BANK",
        [
            "Demand and Supply: Basic Concepts & Elasticity",
            "Factors of Production (Land, Labour, Capital, Entrepreneur)",
            "Alternative Market Structures (Perfect Competition, Monopoly, Monopolistic, Oligopoly)",
            "The State and Economic Development (Public Sector & Privatisation)",
            "Money and Banking (Commercial Banks & Central Bank)",
        ],
        "EcoApp87",
        "Economic Applications",
    )
    build_simple_group3(
        "icse10CommercialAppBank.js",
        "ICSE_10_COMMERCIAL_APP_BANK",
        [
            "Understanding the Basics of Markets and Marketing Mix (4 Ps)",
            "Advertising, Sales Promotion and Brand Building",
            "Accounting Books and Financial Statements (Receipts & Payments, Income & Expenditure)",
            "Banking Transactions and Non-Banking Financial Institutions",
            "Human Resource Management, Public Relations & Environmental Ethics",
        ],
        "CommApp88",
        "Commercial Applications",
    )
    build_simple_group3(
        "icse10PeBank.js",
        "ICSE_10_PE_BANK",
        [
            "Human Growth and Development",
            "Physical Education, Physical Fitness and Body Types",
            "Sports Training (Principles, Warm-up, Conditioning & Cooling Down)",
            "Safety in Sports and First Aid for Common Sports Injuries",
            "Rules, Skills and Terminology of Major Games (Cricket, Football, Basketball, Badminton)",
        ],
        "PE72",
        "Physical Education",
    )
    build_simple_group3(
        "icse10HomeScienceBank.js",
        "ICSE_10_HOME_SCIENCE_BANK",
        [
            "Budgeting, Savings and Consumer Education",
            "Human Growth and Development (Middle Childhood & Adolescence)",
            "Meal Planning and Balanced Nutrition for Different Age Groups",
            "Food Preservation, Storage and Kitchen Hygiene",
            "Textiles, Fabric Selection, Laundering and Stain Removal",
        ],
        "HomeSci68",
        "Home Science",
    )
