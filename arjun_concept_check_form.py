"""Math 3 Friday Concept Check — Unit 1 I–V, Unit 6 VI, Unit 7 VII, Unit 8 VIII.

Seeds are the actual problems from Arjun's CC1–CC8 papers (plus Scientific
Notation items from a later school form, because CC1–CC5 did not include V),
the Concept IV + V Review WS, the Unit 6 packets VI-1 Representing Patterns,
VI-2 Using Patterns, and VI-3 Solving Linear Equations with Models, Unit 7
packets VII-1 Multi-Step Equations, VII-2 No / Infinite Solutions, VII-3 Clear
Decimals/Fractions, VII-4 Word Problems, VII-5 Solve for y, and VII-R Algebra
Review, and Unit 8 packets VIII-1 Graphing Linear Equations, VIII-2 Slope,
VIII-2P Slope Practice, VIII-3 Graph Proportional Relationships, VIII-4P
Graph Slope-Intercept Form, and VIII-5 Graphing in Standard Form. CC6 (Oct 25) Unit IV is weighted: Arjun
scored 2 after adding inside a power of a power and subtracting on (aᵐ)ˣ = aⁿ.
CC8 (the OCHO) covers IV–VII. CC9 (11/6) is V Try 4, VI Try 3, VII Try 2.
CC10 (11/19 Thursday) is VI Try 4 and VII Try 3; Unit 8 is not on that paper.
CC11 (12/4) is VII Try 4 and VIII Try 1. CC12 (12/10) is VIII Try 2.
Unit 8 has only two tries this semester; none are dropped. Semester Exam
is a 10-question mixed paper from the BFP review (Units 1–8).
"""

from __future__ import annotations

SECTIONS: dict[str, dict] = {
    "I": {
        "id": "I",
        "roman": "I",
        "title": "Numerical Relationships",
        "short": "Fractions, mixed numbers, sequences",
        "note_files": [
            "activity_1_investigating_patterns.md",
            "activity_2_operations_with_fractions.md",
        ],
        "session_count": 5,
        "emoji": "🔢",
        "color": "#2563eb",
        "unit_id": 1,
    },
    "II": {
        "id": "II",
        "roman": "II",
        "title": "Powers and Roots",
        "short": "Squares, cubes, order of operations",
        "note_files": ["activity_3_powers_and_roots.md"],
        "session_count": 5,
        "emoji": "⬜",
        "color": "#7c3aed",
        "unit_id": 1,
    },
    "III": {
        "id": "III",
        "roman": "III",
        "title": "Rational and Irrational Numbers",
        "short": "Convert, estimate roots, repeating decimals",
        "note_files": [
            "activity_4_rational_numbers.md",
            "activity_5_rational_irrational_numbers.md",
        ],
        "session_count": 5,
        "emoji": "√",
        "color": "#059669",
        "unit_id": 1,
    },
    "IV": {
        "id": "IV",
        "roman": "IV",
        "title": "Exponent Properties",
        "short": "Product, quotient, power rules; positive exponents",
        "note_files": [
            "activity_6_properties_of_exponents.md",
            "activity_iv_v_review.md",
        ],
        "session_count": 5,
        "emoji": "𝑥ⁿ",
        "color": "#d97706",
        "unit_id": 1,
    },
    "V": {
        "id": "V",
        "roman": "V",
        "title": "Scientific Notation",
        "short": "Convert, multiply, subtract in scientific notation",
        "note_files": [
            "activity_7_scientific_notation.md",
            "activity_8_operations_scientific_notation.md",
            "activity_iv_v_review.md",
        ],
        "session_count": 5,
        "emoji": "🔬",
        "color": "#db2777",
        "unit_id": 1,
    },
    "VI": {
        "id": "VI",
        "roman": "VI",
        "title": "Unit 6 — Patterns and Modeling",
        "short": "Tables, square/rect/triangle, bags and cubes",
        "note_files": [
            "activity_1_representing_patterns.md",
            "activity_2_using_patterns_expressions.md",
            "activity_3_solving_equations_with_models.md",
        ],
        "session_count": 5,
        "emoji": "⬛",
        "color": "#0f766e",
        "unit_id": 6,
    },
    "VII": {
        "id": "VII",
        "roman": "VII",
        "title": "Unit 7 — Solving Linear Equations",
        "short": "Multi-step, clear decimals, word problems, solve for y",
        "note_files": [
            "activity_1_multistep_equations.md",
            "activity_2_infinite_no_solutions.md",
            "activity_5_clear_decimals_fractions.md",
            "activity_3_word_problems.md",
            "activity_6_solve_for_y.md",
            "activity_4_algebra_review.md",
        ],
        "session_count": 5,
        "emoji": "⚖️",
        "color": "#7c2d12",
        "unit_id": 7,
    },
    "VIII": {
        "id": "VIII",
        "roman": "VIII",
        "title": "Unit 8 — Slope and Linear Equations",
        "short": "Graph lines, slope, proportional, y = mx + b, intercepts",
        "note_files": [
            "activity_1_graphing_linear_equations.md",
            "activity_2_slope.md",
            "activity_3_slope_practice.md",
            "activity_6_graph_proportional.md",
            "activity_4_slope_intercept.md",
            "activity_5_standard_form.md",
        ],
        "session_count": 5,
        "emoji": "📈",
        "color": "#1d4ed8",
        "unit_id": 8,
    },
    "IX": {
        "id": "IX",
        "roman": "IX",
        "title": "Semester Exam",
        "short": "Mixed I–VIII from the BFP exam review",
        "note_files": ["activity_1_semester_exam_bfp.md"],
        "session_count": 10,
        "emoji": "📝",
        "color": "#be185d",
        "unit_id": 9,
    },
}


def _q(
    qid: str,
    section: str,
    paper: str,
    stem: str,
    question: str,
    options: list[str],
    answer: int,
    explanation: str,
) -> dict:
    return {
        "id": qid,
        "section": section,
        "paper": paper,
        "stem": stem,
        "question": question,
        "options": options,
        "answer": answer,
        "explanation": explanation,
        "source": "concept_check_form",
        "category_label": stem.replace("_", " ").title(),
    }


FORM_SEED_QUESTIONS: list[dict] = [
    # ── I  Numerical Relationships (CC1, CC2, CC4) ──
    _q(
        "cc_i_cc1_1", "I", "CC1",
        "evaluate_mixed",
        "Evaluate. Write the answer in simplest form.\n5¼ − ⅔",
        ["4 7/12", "4 1/12", "5 1/12", "3 7/12"],
        0,
        "5¼=21/4=63/12 and ⅔=8/12. 63/12−8/12=55/12=4 7/12.",
    ),
    _q(
        "cc_i_cc1_2", "I", "CC1",
        "division_how_many_fit",
        "Bella has a guitar-pick display case 40½ cm long. Each pick is 2¼ cm wide. "
        "How many picks will fit in the case?",
        ["18", "38¼", "16", "90"],
        0,
        "40½÷2¼ = 81/2 ÷ 9/4 = 81/2 × 4/9 = 18.",
    ),
    _q(
        "cc_i_cc1_3", "I", "CC1",
        "order_absolute_value",
        "Arrange these terms to create a DECREASING sequence.\n|−100 − 8|    ·    |5 − 9|    ·    |3| · |−4|",
        ["108, 12, 4", "108, 4, 12", "4, 12, 108", "12, 108, 4"],
        0,
        "|−108|=108, |−4|=4, 3×4=12. Decreasing: 108, 12, 4.",
    ),
    _q(
        "cc_i_cc1_4", "I", "CC1",
        "describe_sequence",
        "The sequence is 6⅓, 7, 7⅔, 8⅓, … Describe the pattern.",
        [
            "Each term is ⅔ more than the previous term",
            "Each term is ⅓ more than the previous term",
            "Each term is twice the previous term",
            "The terms alternate even and odd",
        ],
        0,
        "7 − 6⅓ = ⅔, and each later step is also ⅔.",
    ),
    _q(
        "cc_i_cc1_5", "I", "CC1",
        "next_term",
        "The sequence is 6⅓, 7, 7⅔, 8⅓, … What is the next term?",
        ["9", "8⅔", "9⅓", "10"],
        0,
        "8⅓ + ⅔ = 9.",
    ),
    _q(
        "cc_i_cc2_1", "I", "CC2",
        "multi_step_mixed",
        "Mason had 10¼ lb of sinigang for a party. At the party 6⅔ lb were eaten. "
        "Then his cousin took 2½ lb home. How many pounds are left?",
        ["1 1/12 lb", "1 1/4 lb", "2 1/12 lb", "13/4 lb"],
        0,
        "10¼−6⅔−2½ = 41/4 − 20/3 − 5/2. LCD 12: 123/12 − 80/12 − 30/12 = 13/12 = 1 1/12.",
    ),
    _q(
        "cc_i_cc2_2", "I", "CC2",
        "nested_of",
        "Enaya’s burrito club: ⅔ of the burritos have pinto beans; the rest have black beans. "
        "Of the black-bean burritos, ⅛ have pico de gallo. What portion of all burritos "
        "have black beans and pico de gallo?",
        ["1/24", "1/8", "1/3", "2/24"],
        0,
        "Black beans are 1/3 of the burritos. (1/3)×(1/8)=1/24.",
    ),
    _q(
        "cc_i_cc2_3", "I", "CC2",
        "evaluate_mixed",
        "Evaluate. Write the answer in simplest form.\n4 8/9 ÷ 1 4/7",
        ["3 1/9", "3 1/7", "4 1/9", "28/11"],
        0,
        "44/9 ÷ 11/7 = 44/9 × 7/11 = 28/9 = 3 1/9.",
    ),
    _q(
        "cc_i_cc4_1", "I", "CC4",
        "evaluate_mixed",
        "Evaluate. Write the answer in simplest form.\n15⅔ − 11⅝",
        ["4 1/24", "4 1/8", "3 23/24", "31/24"],
        0,
        "15⅔=47/3=376/24 and 11⅝=93/8=279/24. 376/24−279/24=97/24=4 1/24.",
    ),
    _q(
        "cc_i_cc4_2", "I", "CC4",
        "evaluate_mixed",
        "Evaluate. Write the answer in simplest form.\n3 4/5 ÷ 5 1/20",
        ["76/101", "19/101", "76/20", "4"],
        0,
        "19/5 ÷ 101/20 = 19/5 × 20/101 = 76/101.",
    ),
    _q(
        "cc_i_cc4_3", "I", "CC4",
        "nested_of",
        "Duncan is baking cakes. Of all the cakes, ⅛ are chocolate and the rest are vanilla. "
        "Of the vanilla cakes, he hid 4/9 from his sister Emma. What fraction of all cakes "
        "were vanilla and hidden from Emma?",
        ["7/18", "4/9", "7/8", "4/72"],
        0,
        "Vanilla is 7/8. (7/8)×(4/9)=28/72=7/18.",
    ),
    _q(
        "cc_i_cc4_4", "I", "CC4",
        "sequence_conjecture",
        "Figure 1 is 1 small up-triangle. Figure 2 is a large triangle made of 4 small triangles. "
        "Write a conjecture for the number of small triangles in Figure 3.",
        [
            "Figure n has n² small triangles, so Figure 3 has 9",
            "Add 3 each time, so Figure 3 has 7",
            "Double each time, so Figure 3 has 8",
            "Figure 3 has 4 small triangles",
        ],
        0,
        "1, 4, 9, … are square numbers. Figure 3 has 3²=9 small triangles.",
    ),
    # ── II  Powers and Roots (CC2, CC4, CC5) ──
    _q(
        "cc_ii_cc2_5", "II", "CC2",
        "solve_square",
        "Solve for x.\nx² = 121",
        ["x = 11 or x = −11", "x = 11 only", "x = 60.5", "x = √11"],
        0,
        "11²=121 and (−11)²=121.",
    ),
    _q(
        "cc_ii_cc2_6", "II", "CC2",
        "cube_edge",
        "A cube has volume 343 cubic ft. What is the length of an edge?",
        ["7 ft", "11 ft", "171.5 ft", "√343 ft"],
        0,
        "7³=343, so the edge is 7 ft.",
    ),
    _q(
        "cc_ii_cc2_7", "II", "CC2",
        "error_perimeter_area",
        "Kevin has 36 feet of fencing. He wants a perfect-square pen. He says that if he uses "
        "all 36 feet, each side will be 6 ft. Describe Kevin’s error.",
        [
            "36 ft is the perimeter, so each side is 36÷4=9 ft, not √36=6 ft",
            "He should use 36² for the side",
            "A square cannot have perimeter 36",
            "He is correct: side = √36 = 6",
        ],
        0,
        "Fencing is perimeter. Side = 36/4 = 9 ft. Kevin treated 36 as area.",
    ),
    _q(
        "cc_ii_cc2_8", "II", "CC2",
        "order_of_ops",
        "Evaluate.\n8² ÷ (5 + 3) · 6 − 10 + 2",
        ["40", "7", "−10", "48"],
        0,
        "8²=64, 5+3=8, 64÷8=8, 8·6=48, 48−10+2=40.",
    ),
    _q(
        "cc_ii_cc2_9", "II", "CC2",
        "error_order_of_ops",
        "Jung and Kook both start with 70 ÷ 2(4 + 1).\n"
        "Jung: 70 ÷ 2(5) = 70 ÷ 10 = 7.\n"
        "Kook: 70 ÷ 2 × 5 = 35 × 5 = 175.\n"
        "Who solved it incorrectly, and why?",
        [
            "Jung — multiply and divide left to right, so 70÷2×5=175",
            "Kook — parentheses force 2(5)=10 first",
            "Both are wrong",
            "Both are right; the expression has two values",
        ],
        0,
        "Parentheses first: 4+1=5. Then ÷ and × left to right: 70÷2×5=175. Jung grouped 2(5) as one step.",
    ),
    _q(
        "cc_ii_cc4_5", "II", "CC4",
        "solve_cube",
        "Solve for x.\nx³ = 729",
        ["x = 9", "x = 27", "x = ±9", "x = 243"],
        0,
        "9×9×9=729. One real cube root.",
    ),
    _q(
        "cc_ii_cc4_6", "II", "CC4",
        "evaluate_square",
        "Evaluate 7².",
        ["49", "14", "21", "7"],
        0,
        "7×7=49.",
    ),
    _q(
        "cc_ii_cc4_7", "II", "CC4",
        "cube_fraction_height",
        "A cubical snake tank has volume 216 cubic inches. The sand is ⅓ the height of the tank. "
        "How high is the sand?",
        ["2 in", "6 in", "72 in", "3 in"],
        0,
        "Edge = ∛216 = 6 in. Sand height = (1/3)×6 = 2 in.",
    ),
    _q(
        "cc_ii_cc4_8", "II", "CC4",
        "order_of_ops",
        "Evaluate.\n10 · 4 − 2(4² + 8) ÷ 2 · 3 + 1",
        ["−31", "35", "5", "−11"],
        0,
        "4²+8=24, 2×24=48, 10×4=40, 48÷2=24, 24×3=72, 40−72+1=−31.",
    ),
    _q(
        "cc_ii_cc5_1", "II", "CC5",
        "perimeter_to_area",
        "Saleem is making enough BBQ to fit on a square plate with perimeter 24 cm. "
        "How much area does Saleem have to work with?",
        ["36 cm²", "24 cm²", "6 cm²", "96 cm²"],
        0,
        "Side = 24/4 = 6 cm. Area = 6² = 36 cm².",
    ),
    _q(
        "cc_ii_cc5_2", "II", "CC5",
        "cube_compare_height",
        "The biggest Rubik’s cube in the world has volume 343 ft³. If Cris is 5 ft tall, "
        "how much taller is this Rubik’s cube than Cris?",
        ["2 ft", "7 ft", "338 ft", "12 ft"],
        0,
        "Edge = ∛343 = 7 ft. 7 − 5 = 2 ft taller.",
    ),
    _q(
        "cc_ii_cc5_3", "II", "CC5",
        "order_of_ops",
        "Simplify.\n1 − 4(3 + 12)",
        ["−59", "−47", "61", "−15"],
        0,
        "3+12=15, 4×15=60, 1−60=−59.",
    ),
    _q(
        "cc_ii_cc5_4", "II", "CC5",
        "order_of_ops",
        "Simplify.\n24 ÷ 4 − 5 · 7 + 9² ÷ 3",
        ["−2", "27", "52", "6"],
        0,
        "24÷4=6, 5·7=35, 9²=81, 81÷3=27. 6−35+27=−2.",
    ),
    # ── III  Rational and Irrational (CC4, CC5) ──
    _q(
        "cc_iii_cc4_9", "III", "CC4",
        "between_perfect_squares",
        "Which of the following is between 8 and 9?",
        ["√65", "√60", "√85", "√20"],
        0,
        "8²=64 and 9²=81, so √65 is between 8 and 9.",
    ),
    _q(
        "cc_iii_cc4_10", "III", "CC4",
        "identify_irrational",
        "Which of these is an irrational number?",
        ["√20", "√16", "0.24 with a bar over 24", "0.242424…"],
        0,
        "√16=4 is rational. Repeating decimals are rational. √20 is not a perfect square.",
    ),
    _q(
        "cc_iii_cc4_11", "III", "CC4",
        "fraction_to_percent_method",
        "Explain how to convert a fraction to a percentage.",
        [
            "Divide numerator by denominator, then multiply by 100",
            "Add 100 to the numerator",
            "Multiply numerator and denominator by 100, then add them",
            "Flip the fraction and multiply by 10",
        ],
        0,
        "a/b = a÷b. Then ×100 to make a percent. (Or ×100 first, then divide by b.)",
    ),
    _q(
        "cc_iii_cc4_12", "III", "CC4",
        "estimate_root",
        "Estimate √10 to the nearest tenth.",
        ["3.2", "3.1", "3.0", "3.3"],
        0,
        "3.1²=9.61 and 3.2²=10.24. 10 is closer to 10.24, so √10≈3.2.",
    ),
    _q(
        "cc_iii_cc4_13", "III", "CC4",
        "repeating_to_fraction",
        "USING THE METHOD SHOWN IN CLASS. Write 0.24 with the bar ONLY over the 4 as a fraction "
        "in simplest form. (That is 0.2444…)",
        ["11/45", "24/99", "6/25", "22/90"],
        0,
        "Let x=0.2444…. 10x=2.444…, 100x=24.444…. Subtract: 90x=22, x=22/90=11/45.",
    ),
    _q(
        "cc_iii_cc6_1", "III", "CC6",
        "identify_rational_set",
        "Which of the following are rational? You may need more than one.\n"
        "2.879458134,  1.345 with a bar over 345,  17/8,  √64,  ∛64,  ∛25",
        [
            "2.879458134, 1.345̅, 17/8, √64, and ∛64",
            "√64 and 17/8 only",
            "All six numbers",
            "∛25, √64, and 17/8",
        ],
        0,
        "Terminating 2.879458134, repeating 1.345̅, 17/8, √64=8, and ∛64=4 are rational. "
        "∛25 is not a perfect cube, so it is irrational.",
    ),
    _q(
        "cc_iii_cc6_2", "III", "CC6",
        "estimate_root",
        "Estimate √140 to the nearest tenth.",
        ["11.8", "11.9", "12.0", "11.0"],
        0,
        "11.8²=139.24 and 11.9²=141.61. 140 is closer to 139.24, so √140≈11.8.",
    ),
    _q(
        "cc_iii_cc6_3", "III", "CC6",
        "repeating_to_fraction",
        "USING THE METHOD SHOWN IN CLASS. Write 0.07 with the bar ONLY over the 7 as a fraction "
        "in simplest form. (That is 0.0777…)",
        ["7/90", "7/99", "7/9", "77/990"],
        0,
        "x=0.0777…. 10x=0.777…, 100x=7.777…. Subtract: 90x=7, x=7/90.",
    ),
    _q(
        "cc_iii_cc5_5", "III", "CC5",
        "identify_rational_set",
        "Which of the following are rational? You may need more than one.\n"
        "4.8 with a bar over 8,  √65,  √64,  π,  7/8,  ∛125",
        [
            "4.8̅, √64, 7/8, and ∛125",
            "√65 and π only",
            "All six numbers",
            "√64 and 7/8 only",
        ],
        0,
        "Repeating 4.8, √64=8, 7/8, and ∛125=5 are rational. √65 and π are irrational.",
    ),
    _q(
        "cc_iii_cc5_6", "III", "CC5",
        "estimate_root",
        "Estimate √70 to the nearest tenth.",
        ["8.4", "8.3", "8.0", "9.0"],
        0,
        "8.3²=68.89 and 8.4²=70.56. 70 is closer to 70.56, so √70≈8.4.",
    ),
    _q(
        "cc_iii_cc5_7", "III", "CC5",
        "repeating_to_fraction",
        "USING THE METHOD SHOWN IN CLASS. Write 0.012 with the bar ONLY over the 12 as a fraction "
        "in simplest form. (That is 0.0121212…)",
        ["2/165", "12/999", "12/990", "1/83"],
        0,
        "x=0.0121212…. 100x=1.21212…, 100x−x=1.2, 99x=1.2, x=12/990=2/165.",
    ),
    # ── IV  Exponent Properties (CC6 misses first, then CC5 + later form) ──
    _q(
        "cc_iv_cc6_5", "IV", "CC6",
        "power_of_power_product",
        "Simplify. Write the final answer with only positive exponents.\n(x⁵)⁴ · x¹²",
        ["x³²", "x²¹", "x⁹", "x¹⁶"],
        0,
        "Power of a power multiplies: (x⁵)⁴ = x²⁰. Then x²⁰ · x¹² = x³². "
        "Do not add 5+4 (that wrongly gives x⁹ · x¹² = x²¹). CC6 #5 miss.",
    ),
    _q(
        "cc_iv_cc6_5_slip", "IV", "CC6",
        "power_of_power_slip",
        "Arjun simplified (x⁵)⁴ · x¹² by adding 5+4, then 9+12, and got x²¹. "
        "What is the correct simplification?",
        ["x³²", "x²¹", "x⁹", "x⁶⁰"],
        0,
        "CC6 #5 miss: (x⁵)⁴ means 5×4=20, not 5+4. Then x²⁰ · x¹² = x³².",
    ),
    _q(
        "cc_iv_cc6_5b", "IV", "CC6",
        "power_of_power_product",
        "Simplify. Write the final answer with only positive exponents.\n(x³)⁵ · x⁴",
        ["x¹⁹", "x¹²", "x⁸", "x⁶⁰"],
        0,
        "Multiply first: (x³)⁵ = x¹⁵. Then x¹⁵ · x⁴ = x¹⁹. Adding 3+5 would wrongly give x¹².",
    ),
    _q(
        "cc_iv_cc6_8", "IV", "CC6",
        "power_of_power_solve",
        "Solve for x.\n(10¹²)ˣ = 10²⁰",
        ["x = 5/3", "x = 8", "x = 20", "x = 12/20"],
        0,
        "(10¹²)ˣ = 10¹²ˣ. So 12x = 20 and x = 20/12 = 5/3. "
        "Do not subtract 20−12 (that wrongly gives x=8). CC6 #8 miss.",
    ),
    _q(
        "cc_iv_cc6_8_slip", "IV", "CC6",
        "power_equation_slip",
        "Arjun solved (10¹²)ˣ = 10²⁰ by doing 20 − 12 and got x = 8. "
        "What should he have done instead?",
        [
            "Set 12x = 20, so x = 5/3",
            "Subtract: x = 20 − 12 = 8",
            "Add: x = 20 + 12 = 32",
            "Set 12x = 20, so x = 12/20",
        ],
        0,
        "CC6 #8 miss: power of a power multiplies, so 12x = 20. x = 5/3, not 8.",
    ),
    _q(
        "cc_iv_cc6_8b", "IV", "CC6",
        "power_of_power_solve",
        "Solve for x.\n(5⁸)ˣ = 5²⁴",
        ["x = 3", "x = 16", "x = 24", "x = 8"],
        0,
        "(5⁸)ˣ = 5⁸ˣ. So 8x = 24 and x = 3. Subtracting 24−8 wrongly gives 16.",
    ),
    _q(
        "cc_iv_cc6_6", "IV", "CC6",
        "quotient_negative",
        "Simplify. Write the final answer with only positive exponents.\n(a² b¹⁰) / (a⁴ b⁻⁶⁰)",
        ["b⁷⁰ / a²", "b⁵⁰ / a²", "1 / (a² b⁵⁰)", "a² b⁷⁰"],
        0,
        "a²⁻⁴ = a⁻² and b¹⁰⁻(⁻⁶⁰) = b⁷⁰. Positive exponents: b⁷⁰ / a². "
        "Subtracting a negative exponent adds. CC6 #6.",
    ),
    _q(
        "cc_iv_cc6_6b", "IV", "CC6",
        "quotient_negative",
        "Simplify. Write the final answer with only positive exponents.\n(m³ n⁸) / (m⁵ n⁻⁴)",
        ["n¹² / m²", "n⁴ / m²", "1 / (m² n⁴)", "m² n¹²"],
        0,
        "m³⁻⁵ = m⁻² and n⁸⁻(⁻⁴) = n¹², so n¹² / m².",
    ),
    _q(
        "cc_iv_cc6_4", "IV", "CC6",
        "zero_exponent",
        "Simplify.\n1,456,789,874,500⁰",
        ["1", "0", "1,456,789,874,500", "undefined"],
        0,
        "Any nonzero number to the 0 power is 1.",
    ),
    _q(
        "cc_iv_cc6_7", "IV", "CC6",
        "triple_same_base",
        "If you triple 3⁹⁹, what is your result?",
        ["3¹⁰⁰", "9⁹⁹", "3²⁹⁷", "3⁹⁶"],
        0,
        "Triple means multiply by 3: 3 · 3⁹⁹ = 3¹⁺⁹⁹ = 3¹⁰⁰.",
    ),
    _q(
        "cc_iv_cc5_8", "IV", "CC5",
        "product_same_base",
        "Express with only positive exponents.\n8⁻¹⁰ · 8⁸",
        ["1/8²", "8⁻²", "8¹⁸", "1/8¹⁸"],
        0,
        "Add exponents: 8⁻¹⁰⁺⁸=8⁻²=1/8².",
    ),
    _q(
        "cc_iv_cc5_9", "IV", "CC5",
        "quotient_variables",
        "Express with only positive exponents.\n(x¹² y⁹) / (x⁻¹⁸ y)",
        ["x³⁰ y⁸", "x⁻⁶ y⁸", "x³⁰ / y¹⁰", "x⁶ y⁸"],
        0,
        "x¹²⁻(⁻¹⁸)=x³⁰ and y⁹⁻¹=y⁸.",
    ),
    _q(
        "cc_iv_cc5_10", "IV", "CC5",
        "power_of_power_solve",
        "Solve for x.\n(7ˣ)⁵ = 7¹⁰⁰",
        ["x = 20", "x = 5", "x = 95", "x = 500"],
        0,
        "(7ˣ)⁵=7⁵ˣ. So 5x=100 and x=20.",
    ),
    _q(
        "cc_iv_later_1", "IV", "later form",
        "product_of_powers",
        "Simplify. Write the final answer with only positive exponents.\n(6x⁶y⁷)(7x⁴y)",
        ["42 x¹⁰ y⁸", "13 x¹⁰ y⁸", "42 x²⁴ y⁷", "42 x² y⁶"],
        0,
        "6×7=42, x⁶x⁴=x¹⁰, y⁷y=y⁸.",
    ),
    _q(
        "cc_iv_later_2", "IV", "later form",
        "quotient_negative",
        "Simplify. Write the final answer with only positive exponents.\n(60 x⁴ y⁻⁵) / (4 x¹⁰ y²⁰)",
        ["15 / (x⁶ y²⁵)", "15 x⁶ / y²⁵", "15 x¹⁴ y⁻²⁵", "64 / (x⁶ y²⁵)"],
        0,
        "60/4=15, x⁴⁻¹⁰=x⁻⁶, y⁻⁵⁻²⁰=y⁻²⁵, so 15/(x⁶ y²⁵).",
    ),
    _q(
        "cc_iv_later_3", "IV", "later form",
        "negative_to_reciprocal",
        "Simplify. Write the final answer with only positive exponents.\n5x⁻⁴ / (9 y¹⁰)",
        ["5 / (9 x⁴ y¹⁰)", "5 x⁴ / (9 y¹⁰)", "45 / (x⁴ y¹⁰)", "5x⁴ y¹⁰ / 9"],
        0,
        "x⁻⁴ = 1/x⁴, so 5/(9 x⁴ y¹⁰).",
    ),
    _q(
        "cc_iv_cc8_1", "IV", "CC8",
        "product_same_base",
        "Simplify. Write the final answer with only positive exponents.\n(x⁶)(x⁴)",
        ["x¹⁰", "x²⁴", "x²", "x⁶⁺⁴x"],
        0,
        "Add exponents: x⁶⁺⁴ = x¹⁰.",
    ),
    _q(
        "cc_iv_cc8_2", "IV", "CC8",
        "quotient_same_base",
        "Simplify. Write the final answer with only positive exponents.\nx⁴⁰ / x⁵",
        ["x³⁵", "x⁸", "x⁴⁵", "1/x³⁵"],
        0,
        "Subtract exponents: x⁴⁰⁻⁵ = x³⁵.",
    ),
    _q(
        "cc_iv_cc8_3", "IV", "CC8",
        "power_of_power_product",
        "Simplify. Write the final answer with only positive exponents.\n(x⁷)¹⁰ · x¹⁴",
        ["x⁸⁴", "x³¹", "x⁷⁰", "x¹⁴⁰"],
        0,
        "Power of a power multiplies: (x⁷)¹⁰ = x⁷⁰. Then x⁷⁰ · x¹⁴ = x⁸⁴.",
    ),
    _q(
        "cc_iv_cc8_4", "IV", "CC8",
        "quotient_negative",
        "Simplify. Write the final answer with only positive exponents.\n(x⁹ y⁻¹⁵) / (x⁻⁷ y¹¹)",
        ["x¹⁶ / y²⁶", "x² / y²⁶", "x¹⁶ y⁻⁴", "x¹⁶ y²⁶"],
        0,
        "x⁹⁻(⁻⁷)=x¹⁶ and y⁻¹⁵⁻¹¹=y⁻²⁶, so x¹⁶ / y²⁶.",
    ),
    _q(
        "cc_iv_cc8_5", "IV", "CC8",
        "power_of_power_solve",
        "Solve for x.\n(4²)ˣ = 4³³",
        ["x = 33/2", "x = 31", "x = 66", "x = 2/33"],
        0,
        "(4²)ˣ = 4²ˣ. So 2x = 33 and x = 33/2. Do not subtract 33−2.",
    ),
    _q(
        "cc_iv_rev_recip", "IV", "IV+V review",
        "negative_to_reciprocal",
        "Simplify. Write the final answer with only positive exponents.\n1 / 3⁻⁴",
        ["81", "1/81", "−81", "1/3⁴"],
        0,
        "A negative exponent in the denominator flips: 1 / 3⁻⁴ = 3⁴ = 81.",
    ),
    _q(
        "cc_iv_rev_mixed", "IV", "IV+V review",
        "quotient_two_bases",
        "Simplify. Write the final answer with only positive exponents.\n(2 · 7⁵) / (2⁸ · 7⁻¹¹)",
        ["7¹⁶ / 2⁷", "7⁶ / 2⁷", "7⁻⁶ / 2⁷", "2⁷ / 7¹⁶"],
        0,
        "2¹⁻⁸ · 7⁵⁻(⁻¹¹) = 2⁻⁷ · 7¹⁶ = 7¹⁶ / 2⁷.",
    ),
    _q(
        "cc_iv_rev_powmon", "IV", "IV+V review",
        "power_of_product",
        "Simplify. Write the final answer with only positive exponents.\n(8x⁴ y)³",
        ["512 x¹² y³", "24 x¹² y³", "512 x⁷ y³", "8³ x⁷ y"],
        0,
        "Raise every factor: 8³ = 512, x¹², y³.",
    ),
    _q(
        "cc_iv_rev_quot", "IV", "IV+V review",
        "quotient_negative",
        "Simplify. Write the final answer with only positive exponents.\n(8x⁴ y⁸) / (24 x⁻³ y⁹)",
        ["x⁷ / (3y)", "(1/3) x⁷ y", "x¹² / (3y)", "x⁷ y / 3"],
        0,
        "8/24 = 1/3, x⁴⁻(⁻³) = x⁷, y⁸⁻⁹ = y⁻¹, so x⁷ / (3y).",
    ),
    _q(
        "cc_iv_rev_quad", "IV", "IV+V review",
        "quadruple_same_base",
        "If you quadruple 4⁹, what is your result?",
        ["4¹⁰", "16⁹", "4³⁶", "4⁵"],
        0,
        "Quadruple means multiply by 4: 4 · 4⁹ = 4¹⁺⁹ = 4¹⁰.",
    ),
    _q(
        "cc_iv_rev_prod_eq", "IV", "IV+V review",
        "product_then_solve",
        "Solve for x.\n3ˣ · 3⁹ = 3⁹⁰⁰",
        ["x = 891", "x = 900", "x = 100", "x = 8100"],
        0,
        "Add exponents: 3ˣ⁺⁹ = 3⁹⁰⁰, so x + 9 = 900 and x = 891. This is not (3ˣ)⁹.",
    ),
    _q(
        "cc_iv_rev_pow_eq", "IV", "IV+V review",
        "power_of_power_solve",
        "Solve for x.\n(10ˣ)⁴ = 10³⁰",
        ["x = 15/2", "x = 26", "x = 34", "x = 4"],
        0,
        "(10ˣ)⁴ = 10⁴ˣ. So 4x = 30 and x = 15/2. Subtracting 30 − 4 wrongly gives 26.",
    ),
    _q(
        "cc_iv_viir_z0", "IV", "VII-R",
        "times_zero_power",
        "Simplify. Write the final answer with only positive exponents.\n(6x y⁹)(4x y z⁰)",
        ["24 x² y¹⁰", "24 x² y¹⁰ z", "24 x y¹⁰", "10 x² y¹⁰"],
        0,
        "z⁰ = 1. 6·4=24, x·x=x², y⁹·y=y¹⁰.",
    ),
    _q(
        "cc_iv_viir_negden", "IV", "VII-R",
        "negative_to_reciprocal",
        "Simplify. Write the final answer with only positive exponents.\n3 / (2x⁻⁹)",
        ["(3x⁹)/2", "3 / (2x⁹)", "6x⁹", "3x⁻⁹ / 2"],
        0,
        "x⁻⁹ in the denominator becomes x⁹ in the numerator: 3x⁹ / 2.",
    ),
    # ── V  Scientific Notation (CC6 + CC8) ──
    _q(
        "cc_v_cc6_9", "V", "CC6",
        "sci_to_standard",
        "Convert 1.89 × 10⁻⁵ to standard form.",
        ["0.0000189", "0.000189", "0.00000189", "189,000"],
        0,
        "Negative exponent: move the decimal 5 places left: 0.0000189.",
    ),
    _q(
        "cc_v_cc6_10", "V", "CC6",
        "rewrite_sci_form",
        "Is 92.4 × 10⁸ written in scientific notation? If not, rewrite it.",
        [
            "No — rewrite as 9.24 × 10⁹",
            "Yes — it is already scientific notation",
            "No — rewrite as 9.24 × 10¹⁰",
            "No — rewrite as 924 × 10⁷",
        ],
        0,
        "The coefficient must satisfy 1 ≤ |a| < 10. 92.4 is too big: 92.4 × 10⁸ = 9.24 × 10⁹.",
    ),
    _q(
        "cc_v_cc6_11", "V", "CC6",
        "add_sci",
        "Simplify. Write the final answer in scientific notation.\n(9.9 × 10⁴²) + (8 × 10⁴¹)",
        ["1.07 × 10⁴³", "17.9 × 10⁴¹", "1.07 × 10⁴²", "9.98 × 10⁴²"],
        0,
        "9.9 × 10⁴² = 99 × 10⁴¹. 99+8=107, so 107 × 10⁴¹ = 1.07 × 10⁴³.",
    ),
    _q(
        "cc_v_cc6_12", "V", "CC6",
        "divide_sci_word",
        "Eziah consumed 8.4 × 10¹² burritos in 4 × 10² days. Assuming he ate the same amount "
        "each day, how many burritos did he consume in one day? Write scientific notation.",
        [
            "2.1 × 10¹⁰ burritos",
            "2.1 × 10¹⁴ burritos",
            "12.4 × 10¹⁰ burritos",
            "2.1 × 10⁸ burritos",
        ],
        0,
        "Divide: 8.4/4=2.1 and 12−2=10, so 2.1 × 10¹⁰ burritos per day.",
    ),
    _q(
        "cc_v_later_4", "V", "CC8",
        "convert_to_sci",
        "Convert 60,000,000 to scientific notation.",
        ["6 × 10⁷", "6 × 10⁶", "60 × 10⁶", "6 × 10⁸"],
        0,
        "6.0 with the decimal moved 7 places: 6 × 10⁷.",
    ),
    _q(
        "cc_v_later_5", "V", "CC8",
        "multiply_sci",
        "Simplify. Write the final answer in scientific notation.\n(6.2 × 10¹⁵) · (2 × 10³)",
        ["1.24 × 10¹⁹", "12.4 × 10¹⁸", "8.2 × 10¹⁸", "1.24 × 10¹⁸"],
        0,
        "6.2×2=12.4 and 10¹⁵×10³=10¹⁸, so 12.4×10¹⁸=1.24×10¹⁹.",
    ),
    _q(
        "cc_v_later_6", "V", "CC8",
        "subtract_sci_word",
        "Last year, Bobissa ate her Halloween candy in 8.4 × 10⁴ seconds. This year she did it "
        "in 4 × 10² seconds. How much longer did it take her last year? Write scientific notation.",
        ["8.36 × 10⁴ seconds", "4.4 × 10⁴ seconds", "8.4 × 10² seconds", "4 × 10⁶ seconds"],
        0,
        "4×10²=0.04×10⁴. 8.4×10⁴ − 0.04×10⁴ = 8.36×10⁴ seconds.",
    ),
    _q(
        "cc_v_est", "V", "later form",
        "estimate_sci",
        "Estimate 8,345,000,676,709 in scientific notation (nearest hundredth in the coefficient).",
        ["8.35 × 10¹²", "8.34 × 10¹²", "8.35 × 10⁹", "83.5 × 10¹¹"],
        0,
        "Round to 8.35 and move the decimal 12 places: 8.35 × 10¹².",
    ),
    _q(
        "cc_v_add", "V", "later form",
        "add_sci",
        "Simplify. Write the final answer in scientific notation.\n(6.5 × 10¹⁵) + (2 × 10¹³)",
        ["6.52 × 10¹⁵", "8.5 × 10¹⁵", "6.5 × 10¹⁵", "6.52 × 10¹³"],
        0,
        "2 × 10¹³ = 0.02 × 10¹⁵. 6.5 + 0.02 = 6.52, so 6.52 × 10¹⁵.",
    ),
    _q(
        "cc_v_div", "V", "later form",
        "divide_sci",
        "Simplify. Write the final answer in proper scientific notation.\n(3 × 10³²) ÷ (4 × 10⁸)",
        ["7.5 × 10²³", "0.75 × 10²⁴", "7.5 × 10²⁴", "3/4 × 10²⁴"],
        0,
        "3/4 = 0.75 and 32 − 8 = 24, so 0.75 × 10²⁴ = 7.5 × 10²³.",
    ),
    _q(
        "cc_v_to_standard", "V", "later form",
        "sci_to_standard",
        "Write 4.2 × 10⁵ in standard form.",
        ["420,000", "42,000", "4,200,000", "0.000042"],
        0,
        "Move the decimal 5 places right: 420,000.",
    ),
    _q(
        "cc_v_form_check", "V", "later form",
        "rewrite_sci_form",
        "Which is written in proper scientific notation?",
        ["3.5 × 10⁴", "35 × 10³", "0.35 × 10⁵", "3.5 × 4¹⁰"],
        0,
        "The coefficient must satisfy 1 ≤ |a| < 10, and the 10 is the base.",
    ),
    _q(
        "cc_v_rev_14", "V", "IV+V review",
        "convert_to_sci",
        "Write 0.000831 in scientific notation.",
        ["8.31 × 10⁻⁴", "8.31 × 10⁴", "83.1 × 10⁻⁵", "0.831 × 10⁻³"],
        0,
        "Move the decimal 4 places right: 8.31 × 10⁻⁴.",
    ),
    _q(
        "cc_v_rev_15", "V", "IV+V review",
        "convert_to_sci",
        "Write 90,900 in scientific notation.",
        ["9.09 × 10⁴", "9.09 × 10⁵", "90.9 × 10³", "9.09 × 10⁻⁴"],
        0,
        "9.09 with the decimal moved 4 places: 9.09 × 10⁴.",
    ),
    _q(
        "cc_v_rev_16", "V", "IV+V review",
        "sci_to_standard",
        "Write 1.83 × 10⁴ in standard form.",
        ["18,300", "1,830", "183,000", "0.000183"],
        0,
        "Move the decimal 4 places right: 18,300.",
    ),
    _q(
        "cc_v_rev_17", "V", "IV+V review",
        "sci_to_standard",
        "Write 9.24 × 10⁻⁵ in standard form.",
        ["0.0000924", "0.000924", "924,000", "0.00000924"],
        0,
        "Move the decimal 5 places left: 0.0000924.",
    ),
    _q(
        "cc_v_rev_18", "V", "IV+V review",
        "multiply_sci",
        "Simplify. Write the final answer in scientific notation.\n(1.3 × 10⁴)(2 × 10⁻⁸)",
        ["2.6 × 10⁻⁴", "2.6 × 10⁻³²", "3.3 × 10⁻⁴", "2.6 × 10⁴"],
        0,
        "1.3×2=2.6 and 4+(−8)=−4, so 2.6 × 10⁻⁴.",
    ),
    _q(
        "cc_v_rev_19", "V", "IV+V review",
        "add_sci",
        "Simplify. Write the final answer in scientific notation.\n2.3 × 10⁸ + 4.3 × 10¹⁰",
        ["4.323 × 10¹⁰", "6.6 × 10¹⁸", "4.323 × 10⁸", "6.6 × 10¹⁰"],
        0,
        "2.3 × 10⁸ = 0.023 × 10¹⁰. 0.023 + 4.3 = 4.323, so 4.323 × 10¹⁰.",
    ),
    _q(
        "cc_v_rev_20", "V", "IV+V review",
        "subtract_sci",
        "Simplify. Write the final answer in scientific notation.\n(3 × 10¹⁰⁰⁰) − (1.7 × 10⁹⁹⁹)",
        ["2.83 × 10¹⁰⁰⁰", "1.3 × 10¹", "2.83 × 10⁹⁹⁹", "1.3 × 10¹⁰⁰⁰"],
        0,
        "1.7 × 10⁹⁹⁹ = 0.17 × 10¹⁰⁰⁰. 3 − 0.17 = 2.83, so 2.83 × 10¹⁰⁰⁰.",
    ),
    _q(
        "cc_v_rev_21", "V", "IV+V review",
        "add_sci_mixed",
        "Simplify. Write the final answer in scientific notation.\n(1.3 × 10⁻⁶) + 0.00019",
        ["1.913 × 10⁻⁴", "1.319 × 10⁻⁶", "0.0001913 × 10⁻⁶", "1.913 × 10⁻⁶"],
        0,
        "0.00019 = 1.9 × 10⁻⁴ and 1.3 × 10⁻⁶ = 0.013 × 10⁻⁴. 1.9 + 0.013 = 1.913 × 10⁻⁴.",
    ),
    _q(
        "cc_v_rev_22", "V", "IV+V review",
        "divide_sci",
        "Simplify. Write the final answer in proper scientific notation.\n(1.2 × 10⁻⁸) / (3 × 10¹²)",
        ["4 × 10⁻²¹", "0.4 × 10⁻²⁰", "4 × 10⁴", "0.4 × 10⁻²¹"],
        0,
        "1.2/3=0.4 and −8−12=−20, so 0.4 × 10⁻²⁰ = 4 × 10⁻²¹.",
    ),
    _q(
        "cc_v_viir_17", "V", "VII-R",
        "subtract_sci",
        "Simplify. Write the final answer in scientific notation.\n5.7 × 10¹⁰⁰ − 4 × 10⁹⁸",
        ["5.66 × 10¹⁰⁰", "1.7 × 10²", "5.66 × 10⁹⁸", "1.7 × 10¹⁰⁰"],
        0,
        "4 × 10⁹⁸ = 0.04 × 10¹⁰⁰. 5.7 − 0.04 = 5.66, so 5.66 × 10¹⁰⁰.",
    ),
    _q(
        "cc_v_viir_18", "V", "VII-R",
        "multiply_sci",
        "Simplify. Write the final answer in scientific notation.\n(5.7 × 10¹⁰⁰)(4 × 10⁹⁸)",
        ["2.28 × 10¹⁹⁹", "22.8 × 10¹⁹⁸", "9.7 × 10¹⁹⁸", "2.28 × 10¹⁹⁸"],
        0,
        "5.7×4=22.8 and 100+98=198, so 22.8 × 10¹⁹⁸ = 2.28 × 10¹⁹⁹.",
    ),
    # ── VI  Representing Patterns (VI-1 packet) ──
    _q(
        "cc_vi_vi1_expr", "VI", "VI-1",
        "expression_in_n",
        "Figure 1 has 1 dot, Figure 2 has 3 dots, Figure 3 has 5 dots. "
        "Let n be the figure number. Which expression gives the number of dots in figure n?",
        ["2n − 1", "2n", "2n + 1", "n + 2"],
        0,
        "The counts are 1, 3, 5, … (odd numbers). Each step adds 2, and Figure 1 is 1, so 2n − 1.",
    ),
    _q(
        "cc_vi_vi1_sub", "VI", "VI-1",
        "substitute_n",
        "The number of dots in figure n is 2n − 1. What value of n do you substitute to find the number of dots in the 3rd figure?",
        ["n = 3", "n = 5", "n = 2", "n = 100"],
        0,
        "The 3rd figure means figure number n = 3.",
    ),
    _q(
        "cc_vi_vi1_far", "VI", "VI-1",
        "far_figure",
        "Figure 1 has 1 dot, Figure 2 has 3 dots, Figure 3 has 5 dots. How many dots are in the 100th figure?",
        ["199", "200", "201", "101"],
        0,
        "The rule is 2n − 1. For n = 100: 2(100) − 1 = 199.",
    ),
    _q(
        "cc_vi_vi1_name", "VI", "VI-1",
        "constant_difference_name",
        "When the difference of consecutive terms is always the same, it is called:",
        ["a constant difference", "a ratio", "a square number", "a Fibonacci sequence"],
        0,
        "A repeated same gap (here +2) is a constant difference.",
    ),
    _q(
        "cc_vi_vi1_relate", "VI", "VI-1",
        "difference_relates",
        "In the dots table the difference column is 2, 2, 2, … The expression for the number of dots is 2n − 1. "
        "How does the difference column relate to the pattern?",
        [
            "You add 2 dots each figure, so the coefficient of n is 2",
            "The 100th figure has 2 dots",
            "n is always 2",
            "The first figure has 2 dots",
        ],
        0,
        "The constant difference is how many new dots appear each figure, and it is the coefficient of n.",
    ),
    _q(
        "cc_vi_vi1_table", "VI", "VI-1",
        "fill_table",
        "Figure 1 has 1 dot, Figure 2 has 3 dots, Figure 3 has 5 dots. How many dots are in Figure 6?",
        ["11", "12", "9", "13"],
        0,
        "Add 2 each time: 1, 3, 5, 7, 9, 11. Or 2(6) − 1 = 11.",
    ),
    _q(
        "cc_vi_pracA_d", "VI", "VI-1",
        "constant_difference_value",
        "A V of dots: Figure 1 has 3 dots, Figure 2 has 5 dots, Figure 3 has 7 dots. What is the constant difference?",
        ["2", "3", "4", "1"],
        0,
        "5 − 3 = 2 and 7 − 5 = 2.",
    ),
    _q(
        "cc_vi_pracA_expr", "VI", "VI-1",
        "expression_in_n",
        "A V of dots: Figure 1 has 3 dots, Figure 2 has 5 dots, Figure 3 has 7 dots. "
        "Let n be the figure number. Which expression gives the number of dots in figure n?",
        ["2n + 1", "2n − 1", "3n", "n + 3"],
        0,
        "Start at 3 and add 2 each time: 3 + 2(n − 1) = 2n + 1.",
    ),
    _q(
        "cc_vi_pracA_51", "VI", "VI-1",
        "far_figure",
        "A V of dots grows as 3, 5, 7, … (constant difference 2). How many dots are in the 51st figure?",
        ["103", "102", "101", "51"],
        0,
        "Expression 2n + 1. For n = 51: 2(51) + 1 = 103.",
    ),
    _q(
        "cc_vi_pracB_d", "VI", "VI-1",
        "constant_difference_value",
        "A stair of squares: Figure 1 has 3 squares, Figure 2 has 5 squares, Figure 3 has 7 squares. "
        "What is the constant difference?",
        ["2", "3", "4", "1"],
        0,
        "5 − 3 = 2 and 7 − 5 = 2.",
    ),
    _q(
        "cc_vi_pracB_expr", "VI", "VI-1",
        "expression_in_n",
        "A stair of squares: Figure 1 has 3 squares, Figure 2 has 5 squares, Figure 3 has 7 squares. "
        "Let n be the figure number. Which expression gives the number of squares in figure n?",
        ["2n + 1", "2n − 1", "n²", "3n"],
        0,
        "Same growth as 3, 5, 7, … so 2n + 1.",
    ),
    _q(
        "cc_vi_pracB_100", "VI", "VI-1",
        "far_figure",
        "A stair of squares grows as 3, 5, 7, … How many squares are in the 100th figure?",
        ["201", "199", "200", "103"],
        0,
        "Expression 2n + 1. For n = 100: 2(100) + 1 = 201.",
    ),
    # ── VI-2  Using Patterns to Write and Evaluate Expressions ──
    _q(
        "cc_vi2_sq_next", "VI", "VI-2",
        "square_next_figures",
        "Square numbers: Figure 1 has 1 dot, Figure 2 has 4 dots, Figure 3 has 9 dots. "
        "How many dots are in the 4th, 5th, and 6th figures?",
        ["16, 25, 36", "8, 10, 12", "9, 16, 25", "16, 20, 24"],
        0,
        "Each figure is an n by n square: 4²=16, 5²=25, 6²=36.",
    ),
    _q(
        "cc_vi2_sq_const", "VI", "VI-2",
        "square_constant_diff",
        "Square numbers go 1, 4, 9, 16, …. Does this pattern have a constant difference?",
        [
            "No — the gaps are 3, 5, 7, … and they keep growing",
            "Yes — the difference is always 3",
            "Yes — the difference is always 4",
            "No — square numbers skip every other figure",
        ],
        0,
        "4−1=3, 9−4=5, 16−9=7. The difference is not constant.",
    ),
    _q(
        "cc_vi2_sq_nth", "VI", "VI-2",
        "square_nth",
        "Square numbers: Figure 1 has 1 dot, Figure 2 has 4, Figure 3 has 9. "
        "How many dots are in the nth figure?",
        ["n²", "2n − 1", "n(n + 1)", "n(n + 1) / 2"],
        0,
        "Figure n is an n by n square, so n² dots.",
    ),
    _q(
        "cc_vi2_sq_40", "VI", "VI-2",
        "square_far",
        "How many dots are in the 40th square-number figure?",
        ["1600", "40", "80", "1640"],
        0,
        "n² with n = 40: 40² = 1600.",
    ),
    _q(
        "cc_vi2_rect_nth", "VI", "VI-2",
        "rectangular_nth",
        "Rectangular numbers: Figure 1 is 1×2 (2 dots), Figure 2 is 2×3 (6 dots), "
        "Figure 3 is 3×4 (12 dots). How many dots are in the nth figure?",
        ["n(n + 1)", "n²", "2n", "n(n + 1) / 2"],
        0,
        "n rows and (n + 1) columns: n(n + 1) dots.",
    ),
    _q(
        "cc_vi2_rect_99", "VI", "VI-2",
        "rectangular_far",
        "Rectangular numbers use n(n + 1) dots. How many dots are in the 99th figure?",
        ["9900", "9801", "99", "4950"],
        0,
        "99 × 100 = 9900. (99² would be 9801; that is the square pattern.)",
    ),
    _q(
        "cc_vi2_tri_nth", "VI", "VI-2",
        "triangular_nth",
        "Triangular numbers: Figure 1 has 1 dot, Figure 2 has 3, Figure 3 has 6. "
        "Write an expression for the number of dots in figure n.",
        ["n(n + 1) / 2", "n²", "n(n + 1)", "2n − 1"],
        0,
        "Rows 1 + 2 + … + n = n(n + 1)/2. That is half of the n by (n + 1) rectangle.",
    ),
    _q(
        "cc_vi2_classify_72", "VI", "VI-2",
        "classify_special",
        "Using the formulas from class, 72 is which of these?",
        [
            "Rectangular only (8 × 9)",
            "Square only",
            "Triangular only",
            "Square and rectangular",
        ],
        0,
        "n²=72 is not a whole n. n(n+1)=72 → 8×9=72, so rectangular. "
        "n(n+1)/2=72 → n(n+1)=144, which is not consecutive integers.",
    ),
    _q(
        "cc_vi2_pent_10", "VI", "VI-2",
        "pentagon_far",
        "Pentagon walkway: each side is 1 cm. Figure 1 is one pentagon (perimeter 5 cm). "
        "Each new pentagon shares one full side, so the perimeter grows 5, 8, 11, 14, … cm. "
        "What is the perimeter of the 10th figure?",
        ["32 cm", "50 cm", "30 cm", "35 cm"],
        0,
        "Constant difference 3. 5 + 3(10 − 1) = 5 + 27 = 32 cm.",
    ),
    _q(
        "cc_vi2_pent_expr", "VI", "VI-2",
        "pentagon_expr",
        "Same pentagon walkway (first perimeter 5 cm, add 3 cm each figure). "
        "Which expression gives the perimeter of the nth figure?",
        ["5 + 3(n − 1)  or  3n + 2", "5n", "5 + 5(n − 1)", "n + 3"],
        0,
        "First term 5, constant difference 3 → 5 + 3(n − 1) = 3n + 2.",
    ),
    _q(
        "cc_vi2_pent_50", "VI", "VI-2",
        "pentagon_eval",
        "Pentagon walkway perimeter is 3n + 2 centimeters. What is the perimeter of the 50th figure?",
        ["152 cm", "150 cm", "53 cm", "250 cm"],
        0,
        "3(50) + 2 = 150 + 2 = 152 cm.",
    ),
    _q(
        "cc_vi2_oct_40", "VI", "VI-2",
        "octagon_walkway",
        "Octagon walkway: each side is 1 m. Figure 1 is one octagon (8 m). "
        "Each new octagon shares one full side, so perimeters are 8, 14, 20, … m. "
        "What is the perimeter of a walkway of 40 octagonal blocks?",
        ["242 m", "240 m", "320 m", "48 m"],
        0,
        "Add 6 m each time: 8 + 6(40 − 1) = 6(40) + 2 = 242 m.",
    ),
    # ── VI-3  Solving Linear Equations with Models ──
    _q(
        "cc_vi3_bag_count", "VI", "VI-3",
        "scale_bag_count",
        "A balanced scale has 2 bags and 3 cubes on the left pan and 7 cubes on the right pan. "
        "Each bag holds the same number of cubes. How many cubes are in each bag?",
        ["2", "3", "4", "5"],
        0,
        "2x + 3 = 7. Subtract 3: 2x = 4. Divide by 2: x = 2.",
    ),
    _q(
        "cc_vi3_bag_eq", "VI", "VI-3",
        "scale_to_equation",
        "A balanced scale has 2 bags and 3 cubes on one side and 7 cubes on the other. "
        "If a bag is x cubes, which equation matches the scale?",
        ["2x + 3 = 7", "2x = 7", "2x + 3 = 3", "x + 3 = 7"],
        0,
        "Two bags and three cubes balance seven cubes: 2x + 3 = 7.",
    ),
    _q(
        "cc_vi3_three_bags", "VI", "VI-3",
        "three_bags_twelve",
        "3 bags are on one side of a balanced scale and 12 cubes are on the other side. "
        "How many cubes are in each bag?",
        ["4", "3", "12", "9"],
        0,
        "3x = 12, so x = 4. Check: 3 bags × 4 cubes = 12 cubes.",
    ),
    _q(
        "cc_vi3_eq3", "VI", "VI-3",
        "write_equation_bags",
        "3 bags on one side, 12 cubes on the other, scale balanced. Which equation represents the scale?",
        ["3x = 12", "3 + x = 12", "x = 12", "3x + 12 = 0"],
        0,
        "Three unknown bags balance 12 cubes: 3x = 12.",
    ),
    _q(
        "cc_vi3_two_bags_four", "VI", "VI-3",
        "two_bags_loose_cubes",
        "2 bags and 4 cubes are on one side of a balanced scale and 10 cubes are on the other side. "
        "How many cubes are in each bag?",
        ["3", "2", "5", "6"],
        0,
        "2x + 4 = 10. Subtract 4: 2x = 6. Divide by 2: x = 3.",
    ),
    _q(
        "cc_vi3_eq4", "VI", "VI-3",
        "write_equation_mixed",
        "2 bags and 4 cubes vs 10 cubes, scale balanced. Which equation represents the scale?",
        ["2x + 4 = 10", "2x = 10", "2x + 4 = 4", "x + 4 = 10"],
        0,
        "Two bags plus four cubes balance ten cubes: 2x + 4 = 10.",
    ),
    _q(
        "cc_vi3_inverse_first", "VI", "VI-3",
        "inverse_first_step",
        "Solve 2x + 4 = 10 using inverse operations. What is the first step?",
        [
            "Subtract 4 from both sides",
            "Divide both sides by 2",
            "Subtract 2x from both sides",
            "Add 4 to both sides",
        ],
        0,
        "Undo the +4 first so the bags are alone with cubes: 2x = 6, then divide by 2.",
    ),
    _q(
        "cc_vi3_solve_check", "VI", "VI-3",
        "solve_and_check",
        "Use inverse operations to solve 2x + 4 = 10. What is x?",
        ["x = 3", "x = 7", "x = 5", "x = 2"],
        0,
        "2x + 4 − 4 = 10 − 4, so 2x = 6, x = 3. Check: 2(3) + 4 = 10.",
    ),
    _q(
        "cc_vi_cc8_table", "VI", "CC8",
        "polygon_next",
        "Joined regular polygons (CC8 figures): Figure 1 perimeter 6, Figure 2 perimeter 10, "
        "Figure 3 perimeter 14. What are the perimeters of figures 1, 2, and 3?",
        ["6, 10, 14", "6, 12, 18", "10, 18, 26", "5, 8, 11"],
        0,
        "Each new polygon shares one full side, so the perimeter grows by 4: 6, 10, 14.",
    ),
    _q(
        "cc_vi_cc8_diff", "VI", "CC8",
        "polygon_constant_diff",
        "Joined polygons have perimeters 6, 10, 14, …. Is there a common difference?",
        [
            "Yes — the common difference is 4",
            "No — the gaps keep growing",
            "Yes — the common difference is 6",
            "Yes — the common difference is 8",
        ],
        0,
        "10−6=4 and 14−10=4. Joined-polygon perimeters have a constant difference.",
    ),
    _q(
        "cc_vi_cc8_expr", "VI", "CC8",
        "polygon_expr",
        "Joined polygons: first perimeter 6, add 4 each figure. "
        "Which expression gives the perimeter of the nth figure?",
        ["6 + 4(n − 1)  or  4n + 2", "6n", "6 + 4n", "4n − 2"],
        0,
        "First term 6, constant difference 4 → 6 + 4(n − 1) = 4n + 2.",
    ),
    _q(
        "cc_vi_cc8_30", "VI", "CC8",
        "polygon_far",
        "Joined-polygon perimeter is 4n + 2. What is the perimeter of the 30th figure?",
        ["122", "126", "120", "242"],
        0,
        "4(30) + 2 = 120 + 2 = 122. (6 + 4·30 = 126 forgets the n−1; 242 is the decagon 8n+2.)",
    ),
    _q(
        "cc_vi_cc8_bags", "VI", "CC8",
        "bags_and_cubes_solve",
        "Model and solve using bags and cubes: 3x + 2 = 8. How many cubes are in each bag?",
        ["2", "3", "10/3", "5"],
        0,
        "Subtract 2 cubes: 3x = 6. Split 6 cubes into 3 bags: x = 2.",
    ),
    _q(
        "cc_vi_viir_expr", "VI", "VII-R",
        "expression_in_n",
        "Figure 1 has 2 dots, Figure 2 has 7 dots, Figure 3 has 12 dots. "
        "Let n be the figure number. Which expression gives the number of dots in figure n?",
        ["5n − 3", "5n + 2", "2 + 5n", "n + 5"],
        0,
        "Constant difference 5, and Figure 1 has 2 dots: 2 + 5(n − 1) = 5n − 3.",
    ),
    _q(
        "cc_vi_viir_155", "VI", "VII-R",
        "far_figure",
        "A figure pattern has 2, 7, 12, … dots (expression 5n − 3). How many dots are in the 155th figure?",
        ["772", "775", "155", "760"],
        0,
        "5(155) − 3 = 775 − 3 = 772.",
    ),
    # ── VII-1  Multi-Step Equations ──
    _q(
        "cc_vii1_scale_eq", "VII", "VII-1",
        "scale_both_sides",
        "A balanced scale has 5 bags and 2 cubes on one side and 3 bags and 4 cubes on the other. "
        "If a bag is x cubes, which equation matches the scale?",
        ["5x + 2 = 3x + 4", "5x + 2 = 3x + 2", "5 + 2x = 3 + 4x", "5x = 4"],
        0,
        "Five bags plus two cubes balance three bags plus four cubes: 5x + 2 = 3x + 4.",
    ),
    _q(
        "cc_vii1_scale_x", "VII", "VII-1",
        "scale_solve",
        "Solve 5x + 2 = 3x + 4. How many cubes are in each bag?",
        ["1", "2", "3", "6"],
        0,
        "Subtract 3x: 2x + 2 = 4. Subtract 2: 2x = 2. x = 1.",
    ),
    _q(
        "cc_vii1_too_many", "VII", "VII-1",
        "too_many_bags",
        "A scale would have 12 bags and 5 bags on one side and 6 bags and 17 cubes on the other. "
        "Why should you not model this with bags and cubes?",
        [
            "Too many bags to draw — combine like terms and write an equation instead",
            "The scale cannot be balanced",
            "You must always draw the bags first",
            "There are no cubes, so there is nothing to count",
        ],
        0,
        "17 bags is messy to draw. Combine: 12x + 5x = 6x + 17, then solve.",
    ),
    _q(
        "cc_vii1_ex1", "VII", "VII-1",
        "variables_both_sides",
        "Solve. 10 − 4x = −9x",
        ["x = −2", "x = 2", "x = −10/13", "x = 10"],
        0,
        "Add 4x: 10 = −5x. Divide by −5: x = −2.",
    ),
    _q(
        "cc_vii1_combine", "VII", "VII-1",
        "combine_like_then_solve",
        "Solve. 5x + 3 − 3x = −7",
        ["x = −5", "x = −2", "x = 5", "x = −10"],
        0,
        "Combine: 2x + 3 = −7. Subtract 3: 2x = −10. x = −5.",
    ),
    _q(
        "cc_vii1_dist", "VII", "VII-1",
        "distribute_one_side",
        "Solve. 3 + 4(x + 5) = 31",
        ["x = 2", "x = 7", "x = 8", "x = 23/4"],
        0,
        "3 + 4x + 20 = 31 → 4x + 23 = 31 → 4x = 8 → x = 2.",
    ),
    _q(
        "cc_vii1_neg_dist", "VII", "VII-1",
        "negative_distribute",
        "Solve. 27 = 3 − 3(6 − 2x)",
        ["x = 7", "x = 5", "x = −5", "x = 8"],
        0,
        "27 = 3 − 18 + 6x → 27 = −15 + 6x → 42 = 6x → x = 7.",
    ),
    _q(
        "cc_vii1_both_dist", "VII", "VII-1",
        "distribute_both_sides",
        "Solve. −2(4x − 5) = 8 − 6(2x + 1)",
        ["x = −2", "x = 2", "x = −8", "x = 1"],
        0,
        "−8x + 10 = 8 − 12x − 6 → −8x + 10 = 2 − 12x → 4x = −8 → x = −2.",
    ),
    _q(
        "cc_vii1_frac", "VII", "VII-1",
        "fraction_distribute",
        "Solve. (2/3)(3x + 9) = −2(2x + 6)",
        ["x = −3", "x = 3", "x = −6", "x = 0"],
        0,
        "2x + 6 = −4x − 12. Add 4x and subtract 6: 6x = −18. x = −3.",
    ),
    _q(
        "cc_vii1_half", "VII", "VII-1",
        "distribute_inner_minus",
        "Solve. 2(4x + 2) = 4x − 12(x − 1)",
        ["x = 1/2", "x = 2", "x = −1/2", "x = 8"],
        0,
        "8x + 4 = 4x − 12x + 12 → 8x + 4 = −8x + 12 → 16x = 8 → x = 1/2.",
    ),
    _q(
        "cc_vii1_zero", "VII", "VII-1",
        "distribute_subtract",
        "Solve. 3(4x + 2) − 2(5x − 3) = 12",
        ["x = 0", "x = 12", "x = 2", "x = −6"],
        0,
        "12x + 6 − 10x + 6 = 12 → 2x + 12 = 12 → 2x = 0 → x = 0.",
    ),
    _q(
        "cc_vii1_mixed", "VII", "VII-1",
        "variables_both_mixed",
        "Solve. 7x − 12 = 6 + 2x",
        ["x = 18/5", "x = 6", "x = 18", "x = −18/5"],
        0,
        "7x − 2x = 6 + 12 → 5x = 18 → x = 18/5.",
    ),
    # ── VII-2  No / Infinite / One Solution ──
    _q(
        "cc_vii2_scale_inf", "VII", "VII-2",
        "scale_infinite",
        "A balanced scale has 3 bags and 2 cubes on each side. If a bag is x cubes, "
        "how many solutions does this scale have?",
        [
            "Infinite solutions — leftover cubes match, so every bag size works",
            "No solution — leftover cubes do not match",
            "One solution: x = 2",
            "One solution: x = 3",
        ],
        0,
        "Remove 3 bags from both pans: 2 cubes = 2 cubes, a true statement. Infinite solutions.",
    ),
    _q(
        "cc_vii2_scale_none", "VII", "VII-2",
        "scale_no_solution",
        "A scale has 1 bag and 5 cubes on one side and 1 bag and 2 cubes on the other. "
        "What happens when you remove the bags?",
        [
            "No solution — 5 cubes do not equal 2 cubes",
            "Infinite solutions — the bags match",
            "One solution: x = 3",
            "One solution: x = 7",
        ],
        0,
        "Same bags, different cubes: 5 ≠ 2. The scale never balances.",
    ),
    _q(
        "cc_vii2_n1", "VII", "VII-2",
        "classify_infinite",
        "How many solutions? 8 + 5(x − 2) = 2x − 2 + 3x",
        [
            "Infinite solutions (−2 = −2)",
            "No solution",
            "One solution: x = 2",
            "One solution: x = 0",
        ],
        0,
        "8 + 5x − 10 = 5x − 2 → 5x − 2 = 5x − 2. Subtract 5x: −2 = −2, true → infinite.",
    ),
    _q(
        "cc_vii2_n2", "VII", "VII-2",
        "classify_no_solution",
        "How many solutions? 8x − 4 − 2x = 3(2x − 1)",
        [
            "No solution (−4 = −3)",
            "Infinite solutions",
            "One solution: x = 1",
            "One solution: x = 0",
        ],
        0,
        "6x − 4 = 6x − 3. Subtract 6x: −4 = −3, false → no solution.",
    ),
    _q(
        "cc_vii2_n4", "VII", "VII-2",
        "classify_one",
        "How many solutions? 6x + 10 = 10 − 2x + 10x",
        [
            "One solution: x = 0",
            "Infinite solutions",
            "No solution",
            "One solution: x = 10",
        ],
        0,
        "Right side is 10 + 8x. 6x + 10 = 8x + 10 → −2x = 0 → x = 0.",
    ),
    _q(
        "cc_vii2_x0_trap", "VII", "VII-2",
        "classify_one",
        "How many solutions? 7 + 4(x − 3) = 4x − 5 + 3x",
        [
            "One solution: x = 0",
            "Infinite solutions (−5 = −5)",
            "No solution",
            "One solution: x = 5",
        ],
        0,
        "Left: 7 + 4x − 12 = 4x − 5. Right: 7x − 5. Then 4x − 5 = 7x − 5 → 0 = 3x → x = 0. "
        "Matching leftovers are not infinite unless the x coefficients also match.",
    ),
    _q(
        "cc_vii2_yt1", "VII", "VII-2",
        "classify_no_solution",
        "How many solutions? 3(5x + 2) = 15x",
        [
            "No solution (6 = 0)",
            "Infinite solutions",
            "One solution: x = 0",
            "One solution: x = 2",
        ],
        0,
        "15x + 6 = 15x. Subtract 15x: 6 = 0, false → no solution.",
    ),
    _q(
        "cc_vii2_yt2", "VII", "VII-2",
        "classify_infinite",
        "How many solutions? −2(4x + 1) = −8x − 2",
        [
            "Infinite solutions (−2 = −2)",
            "No solution",
            "One solution: x = 1",
            "One solution: x = 0",
        ],
        0,
        "−8x − 2 = −8x − 2. Subtract −8x: −2 = −2, true → infinite.",
    ),
    _q(
        "cc_vii2_yt5", "VII", "VII-2",
        "classify_one",
        "Solve. 10x + 7 = −3 − 10x",
        ["x = −1/2", "no solution", "infinite solutions", "x = 1/2"],
        0,
        "10x + 10x = −3 − 7 → 20x = −10 → x = −1/2.",
    ),
    _q(
        "cc_vii2_yt7", "VII", "VII-2",
        "classify_one",
        "How many solutions? 5(x + 7) = 12x + 35",
        [
            "One solution: x = 0",
            "Infinite solutions (both sides have +35)",
            "No solution",
            "One solution: x = 7",
        ],
        0,
        "5x + 35 = 12x + 35. Subtract 35: 5x = 12x → 0 = 7x → x = 0. "
        "Matching constants are not enough if the x terms differ.",
    ),
    _q(
        "cc_vii2_yt10", "VII", "VII-2",
        "classify_no_solution",
        "How many solutions? 5(1 + 2x) = (1/2)(8 + 20x)",
        [
            "No solution (5 = 4)",
            "Infinite solutions",
            "One solution: x = 0",
            "One solution: x = 1",
        ],
        0,
        "5 + 10x = 4 + 10x. Subtract 10x: 5 = 4, false → no solution.",
    ),
    _q(
        "cc_vii2_fill_inf", "VII", "VII-2",
        "fill_infinite",
        "Fill the blank so the equation has infinite solutions.\n−3(2 − 4x) = −6 + ___x",
        ["12", "4", "−6", "6"],
        0,
        "Left: −6 + 12x. Match the x coefficient: the blank is 12, so both sides are −6 + 12x.",
    ),
    _q(
        "cc_vii2_fill_none", "VII", "VII-2",
        "fill_no_solution",
        "Fill the blank so the equation has no solution.\n−4x + 12 − 3x = ___x + 9",
        ["−7", "7", "−4", "12"],
        0,
        "Left: −7x + 12. Match the x coefficient (−7) so the variables cancel, then 12 = 9 is false.",
    ),
    # ── VII-3  Clear Decimals / Fractions ──
    _q(
        "cc_vii3_n1", "VII", "VII-3",
        "clear_decimals",
        "Solve. 0.4x − 12 = 0.8",
        ["x = 32", "x = 32.8", "x = 3.2", "x = 11.2"],
        0,
        "Multiply by 10: 4x − 120 = 8. 4x = 128. x = 32.",
    ),
    _q(
        "cc_vii3_n2", "VII", "VII-3",
        "clear_decimals",
        "Solve. 0.05x + 0.3 = 2",
        ["x = 34", "x = 1.7", "x = 40", "x = 3.4"],
        0,
        "Multiply by 100 (hundredths): 5x + 30 = 200. 5x = 170. x = 34.",
    ),
    _q(
        "cc_vii3_yt1", "VII", "VII-3",
        "clear_decimals",
        "Solve. 2.7x − 4 = 1.5x + 2",
        ["x = 5", "x = 6", "x = 2", "no solution"],
        0,
        "Multiply by 10: 27x − 40 = 15x + 20. 12x = 60. x = 5.",
    ),
    _q(
        "cc_vii3_yt3", "VII", "VII-3",
        "classify_infinite",
        "How many solutions? 6.2x + 5 − 1.4x = 4.8x + 5",
        [
            "Infinite solutions (50 = 50)",
            "No solution",
            "One solution: x = 0",
            "One solution: x = 5",
        ],
        0,
        "Multiply by 10: 48x + 50 = 48x + 50. True leftover → infinite. "
        "VII-R #5 had +6 on the right (false leftover).",
    ),
    _q(
        "cc_vii3_yt4", "VII", "VII-3",
        "clear_decimals",
        "Solve. 0.7x + 1.9 + 0.1x = 5.5 − 4.4x",
        ["x = 9/13", "x = 36/52", "x = 5", "no solution"],
        0,
        "Multiply by 10: 8x + 19 = 55 − 44x. 52x = 36. x = 9/13.",
    ),
    _q(
        "cc_vii3_yt5", "VII", "VII-3",
        "clear_fractions",
        "Solve. x + 3 = −x − 10 − (7/3)x",
        ["x = −3", "x = 3", "x = −13", "x = −9"],
        0,
        "Multiply by 3: 3x + 9 = −3x − 30 − 7x. 3x + 9 = −10x − 30. 13x = −39. x = −3.",
    ),
    _q(
        "cc_vii3_yt8", "VII", "VII-3",
        "clear_fractions",
        "Solve. (1/8)(5x + 64) = (1/4)(20 + 2x)",
        ["x = −24", "x = 24", "x = −8", "x = 0"],
        0,
        "Multiply by 8: 5x + 64 = 2(20 + 2x) = 40 + 4x. x = −24.",
    ),
    # ── VII  CC8 (the OCHO) ──
    _q(
        "cc_vii_cc8_14", "VII", "CC8",
        "classify_infinite",
        "How many solutions? 2(x + 5) = 2x + 10",
        [
            "Infinite solutions (10 = 10)",
            "No solution",
            "One solution: x = 5",
            "One solution: x = 0",
        ],
        0,
        "2x + 10 = 2x + 10. Subtract 2x: 10 = 10, true → infinite.",
    ),
    _q(
        "cc_vii_cc8_15", "VII", "CC8",
        "classify_one",
        "How many solutions? 12x + 11 = 2x + 11 + x",
        [
            "One solution: x = 0",
            "No solution (variables canceled)",
            "Infinite solutions",
            "One solution: x = 11",
        ],
        0,
        "Right: 3x + 11. 12x + 11 = 3x + 11 → 9x = 0 → x = 0. "
        "CC8 miss: 9x = 0 is one solution, not 'no solution'. No solution is a false leftover like 6 = 0.",
    ),
    _q(
        "cc_vii_cc8_15_slip", "VII", "CC8",
        "zero_product_slip",
        "Arjun simplified 12x + 11 = 2x + 11 + x down to 9x = 0 and wrote 'no solutions'. "
        "What is the correct conclusion?",
        [
            "x = 0 (one solution)",
            "No solution, because the x terms canceled",
            "Infinite solutions, because 0 = 0",
            "x = 9",
        ],
        0,
        "9x = 0 means x = 0. That is one solution. No solution would be 0 = 11 or 6 = 0.",
    ),
    _q(
        "cc_vii_cc8_16", "VII", "CC8",
        "classify_one",
        "Solve. 1 + 2(x + 1) = x + 5",
        ["x = 2", "x = 3", "infinite solutions", "no solution"],
        0,
        "1 + 2x + 2 = x + 5 → 2x + 3 = x + 5 → x = 2.",
    ),
    _q(
        "cc_vii_cc8_17", "VII", "CC8",
        "distribute_both_sides",
        "Solve. 4x + 24 = 5(x + 5) + 3x",
        ["x = −1/4", "x = 4.75", "x = −25/4", "no solution"],
        0,
        "5(x + 5) = 5x + 25 (both terms). 4x + 24 = 8x + 25 → −1 = 4x → x = −1/4. "
        "CC8 miss: 5(x + 5) = 5x + 5 wrongly gives x = 4.75.",
    ),
    # ── VII-4  Word Problems ──
    _q(
        "cc_vii4_walk", "VII", "VII-4",
        "start_plus_rate",
        "Aunt gives $100. Uncle gives $10 for every mile walked. The goal is $270. "
        "Which equation, and how many miles?",
        ["100 + 10m = 270, so m = 17", "10m = 270, so m = 27", "100 + 10m = 270, so m = 37", "100m + 10 = 270, so m = 2.6"],
        0,
        "Verbal: start 100 plus 10 per mile equals 270. 10m = 170, m = 17.",
    ),
    _q(
        "cc_vii4_save", "VII", "VII-4",
        "start_plus_rate",
        "A savings account has $18,500. You save $500 each month toward $20,000. "
        "How many months do you need?",
        ["3", "4", "30", "1.5"],
        0,
        "18500 + 500t = 20000 → 500t = 1500 → t = 3.",
    ),
    _q(
        "cc_vii4_fence", "VII", "VII-4",
        "two_expressions_equal",
        "The longest side of a park is 10 yards less than 1/2 of the perimeter, "
        "and also 22 yards more than 2/5 of the perimeter. What is the perimeter?",
        ["320 yards", "64 yards", "160 yards", "12 yards"],
        0,
        "½P − 10 = ⅖P + 22 → ½P − ⅖P = 32 → (1/10)P = 32 → P = 320.",
    ),
    _q(
        "cc_vii4_nfc24", "VII", "VII-4",
        "two_parts_make_total",
        "49ers scored 15 more than 1/5 of the total points T. Packers scored 6 more than 1/3 of T. "
        "Together they scored all T points. What is T?",
        ["45", "21", "63", "36"],
        0,
        "T/5 + 15 + T/3 + 6 = T → 8T/15 + 21 = T → 21 = 7T/15 → T = 45.",
    ),
    _q(
        "cc_vii4_nfc24_who", "VII", "VII-4",
        "who_won",
        "Total points T = 45. 49ers scored T/5 + 15. Packers scored T/3 + 6. Who won, and by how many?",
        [
            "49ers 24, Packers 21 — 49ers by 3",
            "Packers 24, 49ers 21 — Packers by 3",
            "Tie 22.5 to 22.5",
            "49ers 15, Packers 6 — 49ers by 9",
        ],
        0,
        "49ers: 9 + 15 = 24. Packers: 15 + 6 = 21. 49ers won by 3.",
    ),
    _q(
        "cc_vii4_boat", "VII", "VII-4",
        "start_plus_rate",
        "A boat costs 200 rupees plus 15 rupees per hour. You have 300 rupees. "
        "How many hours can you rent it?",
        ["20/3 hours", "20 hours", "15 hours", "7 hours"],
        0,
        "200 + 15h = 300 → 15h = 100 → h = 20/3.",
    ),
    _q(
        "cc_vii4_churros", "VII", "VII-4",
        "leftover_after_fixed",
        "Admission is $150, souvenirs are $25 each, churros are $8 each. "
        "You have $600 and buy 2 souvenirs, then spend the rest on churros. How many churros?",
        ["50", "56", "75", "18"],
        0,
        "150 + 2(25) + 8c = 600 → 200 + 8c = 600 → 8c = 400 → c = 50.",
    ),
    _q(
        "cc_vii4_shop", "VII", "VII-4",
        "start_plus_rate",
        "A shop needs 800 rupees to open and 1400 rupees each month. There are 420,800 rupees saved. "
        "How many months can it stay open with no extra earnings?",
        ["300", "300.5", "420", "250"],
        0,
        "800 + 1400m = 420800 → 1400m = 420000 → m = 300.",
    ),
    _q(
        "cc_vii4_spent", "VII", "VII-4",
        "evaluate_after_n",
        "Opening cost 800 rupees plus 1400 rupees each month. How much is spent after 3 months?",
        ["5000 rupees", "4200 rupees", "2200 rupees", "1400 rupees"],
        0,
        "800 + 1400(3) = 800 + 4200 = 5000.",
    ),
    _q(
        "cc_vii4_profit", "VII", "VII-4",
        "profit_r_minus_c",
        "After 3 months, costs are 5000 rupees and revenue is 6000 rupees. "
        "Use P = R − C. What is the profit?",
        ["1000 rupees", "11000 rupees", "0 rupees", "6000 rupees"],
        0,
        "P = 6000 − 5000 = 1000.",
    ),
    _q(
        "cc_vii4_triangle", "VII", "VII-4",
        "two_expressions_equal",
        "The longest side of a triangle is 30 cm longer than 1/3 of the perimeter. "
        "The shortest side is 1/4 of the perimeter. The longest side is 60 cm longer than the shortest. "
        "What is the perimeter?",
        ["360 cm", "180 cm", "240 cm", "90 cm"],
        0,
        "P/3 + 30 = P/4 + 60 → P/3 − P/4 = 30 → P/12 = 30 → P = 360.",
    ),
    _q(
        "cc_vii4_stream", "VII", "VII-4",
        "two_expressions_equal",
        "Service A costs $10 a month plus a $20 sign-up fee. Service B costs $15 a month. "
        "After how many months do they cost the same?",
        ["4", "2", "20", "10"],
        0,
        "10m + 20 = 15m → 20 = 5m → m = 4.",
    ),
    _q(
        "cc_vii4_nfc13", "VII", "VII-4",
        "two_parts_make_total",
        "49ers scored 26 more than 1/4 of the total points T. Packers scored 7 less than 1/2 of T. "
        "Together they scored all T points. What is T?",
        ["76", "52", "38", "116"],
        0,
        "T/4 + 26 + T/2 − 7 = T → (3/4)T + 19 = T → 19 = T/4 → T = 76.",
    ),
    _q(
        "cc_vii4_nfc13_who", "VII", "VII-4",
        "who_won",
        "Total points T = 76. 49ers scored T/4 + 26. Packers scored T/2 − 7. Who lost, and by how many?",
        [
            "Packers 31, 49ers 45 — Packers lost by 14",
            "49ers 31, Packers 45 — 49ers lost by 14",
            "Packers lost by 7",
            "Tie",
        ],
        0,
        "49ers: 19 + 26 = 45. Packers: 38 − 7 = 31. Packers lost by 14.",
    ),
    # ── VII-5  Solve for y ──
    _q(
        "cc_vii5_n1", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 3x + y = 12",
        ["y = −3x + 12", "y = 3x + 12", "y = 12 − x", "y = −3x − 12"],
        0,
        "Subtract 3x: y = −3x + 12.",
    ),
    _q(
        "cc_vii5_n2", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 36 = 12x − 9y",
        ["y = (4/3)x − 4", "y = (4/3)x + 4", "y = 12x − 4", "y = −(4/3)x − 4"],
        0,
        "Add 9y: 9y + 36 = 12x. Subtract 36: 9y = 12x − 36. Divide by 9: y = (4/3)x − 4.",
    ),
    _q(
        "cc_vii5_n3", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 4x + (1/3)y = 17",
        ["y = −12x + 51", "y = 12x + 51", "y = −12x + 17", "y = −4x + 51"],
        0,
        "Multiply by 3: 12x + y = 51. Subtract 12x: y = −12x + 51.",
    ),
    _q(
        "cc_vii5_n4", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 13x − (1/4)y = 3(x + 7)",
        ["y = 40x − 84", "y = 40x + 84", "y = −40x − 84", "y = 10x − 21"],
        0,
        "Right side is 3x + 21. Subtract 13x: −(1/4)y = −10x + 21. Multiply by −4: y = 40x − 84.",
    ),
    _q(
        "cc_vii5_n5", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 12x + 10y + 13 = 6 + 7x + 4y",
        ["y = (−5x − 7)/6", "y = (5x − 7)/6", "y = (−5x + 7)/6", "y = −5x − 7"],
        0,
        "Subtract 12x and 4y: 6y + 13 = 6 − 5x. Subtract 13: 6y = −5x − 7. y = (−5x − 7)/6.",
    ),
    _q(
        "cc_vii5_yt2", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 5x + 4y = 20",
        ["y = −(5/4)x + 5", "y = (5/4)x + 5", "y = −5x + 20", "y = 5 − 5x"],
        0,
        "4y = −5x + 20. Divide by 4: y = −(5/4)x + 5.",
    ),
    _q(
        "cc_vii5_yt4", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 18x − 2y = 26",
        ["y = 9x − 13", "y = −9x + 13", "y = 9x + 13", "y = −18x + 26"],
        0,
        "−2y = −18x + 26. Divide by −2: y = 9x − 13.",
    ),
    _q(
        "cc_vii5_n6", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 8x − 8y = 16",
        ["y = x − 2", "y = −x + 2", "y = x + 2", "y = 2x"],
        0,
        "−8y = −8x + 16. Divide by −8: y = x − 2.",
    ),
    _q(
        "cc_vii5_yt8", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 12 + (1/6)y = 13x",
        ["y = 78x − 72", "y = 13x − 12", "y = 78x + 72", "y = (1/6)x − 12"],
        0,
        "Subtract 12, then multiply by 6: y = 6(13x − 12) = 78x − 72.",
    ),
    _q(
        "cc_vii5_yt11", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. 14x + 9y = 2y + 7(x − 11)",
        ["y = −x − 11", "y = −x + 11", "y = x − 11", "y = −7x − 11"],
        0,
        "14x + 9y = 2y + 7x − 77. 7y = −7x − 77. y = −x − 11.",
    ),
    _q(
        "cc_vii5_yt12", "VII", "VII-5",
        "solve_for_y",
        "Solve for y. −6.5x + 28 = 2 − 1.3y",
        ["y = 5x − 20", "y = −5x + 20", "y = 5x + 20", "y = x − 20"],
        0,
        "Multiply by 10: −65x + 280 = 20 − 13y. 13y = 65x − 260. y = 5x − 20.",
    ),
    # ── VII-R  Algebra Review ──
    _q(
        "cc_vii_r1", "VII", "VII-R",
        "combine_like_then_solve",
        "Solve. 3x − 4 = 2x + 8 − 5x",
        ["x = 2", "x = −6", "no solution", "x = 12"],
        0,
        "Right side is −3x + 8. Add 3x and add 4: 6x = 12. x = 2.",
    ),
    _q(
        "cc_vii_r2", "VII", "VII-R",
        "distribute_one_side",
        "Solve. 2 − 15x = 5(3x + 2)",
        ["x = −4/15", "x = −8/30", "x = 4/15", "no solution"],
        0,
        "2 − 15x = 15x + 10. Subtract 10 and add 15x: −8 = 30x. x = −4/15.",
    ),
    _q(
        "cc_vii_r3", "VII", "VII-R",
        "fraction_distribute",
        "Solve. x − 4 = (2/3)x − 8 + (1/6)x",
        ["x = −24", "x = 24", "x = −4", "x = 6"],
        0,
        "Multiply by 6: 6x − 24 = 4x − 48 + x. Then 6x − 24 = 5x − 48, so x = −24.",
    ),
    _q(
        "cc_vii_r4", "VII", "VII-R",
        "classify_no_solution",
        "How many solutions? 8x = 4(2x + 1)",
        [
            "No solution (0 = 4)",
            "Infinite solutions",
            "One solution: x = 1",
            "One solution: x = 0",
        ],
        0,
        "8x = 8x + 4. Subtract 8x: 0 = 4, false → no solution.",
    ),
    _q(
        "cc_vii_r5", "VII", "VII-R",
        "classify_no_solution",
        "How many solutions? 6.2x + 5 − 1.4x = 4.8x + 6",
        [
            "No solution (50 = 60)",
            "Infinite solutions",
            "One solution: x = 1",
            "One solution: x = 0.2",
        ],
        0,
        "Multiply by 10: 62x + 50 − 14x = 48x + 60 → 48x + 50 = 48x + 60 → 50 = 60, false.",
    ),
    _q(
        "cc_vii_r6", "VII", "VII-R",
        "decimal_both_sides",
        "Solve. 5.4x + 14.6 − 10.1x = 12.8x − 3.5x − 0.6",
        ["x = 38/35", "x = 152/140", "no solution", "x = −38/35"],
        0,
        "Multiply by 10: −47x + 146 = 93x − 6. Then 152 = 140x, so x = 38/35.",
    ),
    _q(
        "cc_vii_r7", "VII", "VII-R",
        "fraction_distribute",
        "Solve. 14 − (1/4)(x − 10) = (5/6)(x + 15)",
        ["x = 48/13", "x = 48", "x = 13/48", "x = 4"],
        0,
        "Multiply by 12: 168 − 3(x − 10) = 10(x + 15) → 198 − 3x = 10x + 150 → 48 = 13x.",
    ),
    _q(
        "cc_vii_r8", "VII", "VII-R",
        "classify_infinite",
        "How many solutions? 2(3x + 2) = (1/2)(12x + 8)",
        [
            "Infinite solutions (8 = 8)",
            "No solution",
            "One solution: x = 0",
            "One solution: x = 2",
        ],
        0,
        "Multiply by 2: 4(3x + 2) = 12x + 8 → 12x + 8 = 12x + 8. True → infinite.",
    ),
    _q(
        "cc_vii_r9", "VII", "VII-R",
        "two_rates_meet",
        "A camping group costs $45 to join. Members pay $35 a night; nonmembers pay $40 a night. "
        "After how many nights do a member and a nonmember pay the same total?",
        ["9", "45", "5", "1"],
        0,
        "45 + 35n = 40n → 45 = 5n → n = 9 nights.",
    ),
    _q(
        "cc_vii_r10", "VII", "VII-R",
        "two_parts_make_total",
        "49ers scored 1 less than 2/3 of the total points T. Packers scored 56 less than 4/3 of T. "
        "Together they scored all T points. What is T?",
        ["57", "37", "20", "76"],
        0,
        "(2/3)T − 1 + (4/3)T − 56 = T → 2T − 57 = T → T = 57.",
    ),
    _q(
        "cc_vii_r11", "VII", "VII-R",
        "who_won",
        "Total points T = 57. 49ers scored (2/3)T − 1. Packers scored (4/3)T − 56. Who won, and by how many?",
        [
            "49ers 37, Packers 20 — 49ers by 17",
            "Packers 37, 49ers 20 — Packers by 17",
            "49ers 38, Packers 20 — 49ers by 18",
            "Tie 28.5 to 28.5",
        ],
        0,
        "49ers: 38 − 1 = 37. Packers: 76 − 56 = 20. 49ers won by 17.",
    ),
    # ── VIII-1  Graphing Linear Equations ──
    _q(
        "cc_viii1_missing_y", "VIII", "VIII-1",
        "point_on_line",
        "y = x + 1. One solution is (77, ___). What is the missing y-value?",
        ["78", "77", "76", "1"],
        0,
        "Plug in x = 77: y = 77 + 1 = 78. The point is (77, 78).",
    ),
    _q(
        "cc_viii1_check_pt", "VIII", "VIII-1",
        "test_point",
        "Is (4, 9) a solution of y = 2x − 14?",
        ["No — 2(4) − 14 = −6, not 9", "Yes — 2(4) − 14 = 9", "Yes — 4 + 9 = 13", "No — the line is vertical"],
        0,
        "Plug in: 2(4) − 14 = −6. −6 ≠ 9, so (4, 9) is not a point on the line.",
    ),
    _q(
        "cc_viii1_yt6", "VIII", "VIII-1",
        "test_point",
        "Is (5, −3) a solution of y = 2x − 7?",
        ["No — 2(5) − 7 = 3, not −3", "Yes — 2(5) − 7 = −3", "Yes — 5 − 7 = −2, close enough", "No — x cannot be 5"],
        0,
        "2(5) − 7 = 3. 3 ≠ −3, so the point is not on the line.",
    ),
    _q(
        "cc_viii1_yt7", "VIII", "VIII-1",
        "test_point",
        "Is (10, 62) a solution of y = 5x + 12?",
        ["Yes — 5(10) + 12 = 62", "No — 5(10) + 12 = 50", "No — 10 + 12 = 22", "Yes — any point with x = 10 works"],
        0,
        "5(10) + 12 = 50 + 12 = 62. Yes, (10, 62) is on the line.",
    ),
    _q(
        "cc_viii1_horiz", "VIII", "VIII-1",
        "horiz_vert",
        "What kind of graph is y = 5?",
        [
            "A horizontal line; y is always 5",
            "A vertical line; x is always 5",
            "A line through the origin with slope 5",
            "No graph — y cannot equal a number",
        ],
        0,
        "y = 5 means y never changes. Plot (0, 5), (1, 5), (−1, 5) and connect horizontally.",
    ),
    _q(
        "cc_viii1_vert", "VIII", "VIII-1",
        "horiz_vert",
        "What kind of graph is x = −3?",
        [
            "A vertical line; x is always −3",
            "A horizontal line; y is always −3",
            "A line with slope −3",
            "A line through (−3, −3) with slope 1",
        ],
        0,
        "x = −3 means x never changes. Plot (−3, 0), (−3, 5), (−3, −5) and connect vertically.",
    ),
    _q(
        "cc_viii1_table", "VIII", "VIII-1",
        "table_points",
        "Graph y = −2x + 1. Class used x = −1, 0, and 1. Which ordered pairs belong on the table?",
        ["(−1, 3), (0, 1), (1, −1)", "(−1, −1), (0, 1), (1, 3)", "(−1, 3), (0, 0), (1, −1)", "(1, −2), (0, 1), (−1, 2)"],
        0,
        "x = −1 → y = 2 + 1 = 3. x = 0 → y = 1. x = 1 → y = −2 + 1 = −1.",
    ),
    _q(
        "cc_viii1_frac_x", "VIII", "VIII-1",
        "table_points",
        "When graphing y = (1/4)x − 5, which x-values should you pick so y comes out clean?",
        [
            "Multiples of 4, such as −4, 0, 4",
            "Any integers, such as −1, 0, 1",
            "Only positive x",
            "Multiples of 5, such as −5, 0, 5",
        ],
        0,
        "The slope is 1/4, so choose x-values that are multiples of the denominator: (−4, −6), (0, −5), (4, −4).",
    ),
    _q(
        "cc_viii1_steep", "VIII", "VIII-1",
        "steepness",
        "Look at y = 2x + 4, y = −4x, and y = (1/7)x − 3. Which line is the steepest?",
        ["y = −4x", "y = 2x + 4", "y = (1/7)x − 3", "They are all equally steep"],
        0,
        "Steepness is how far the slope is from 0. |−4| = 4 is bigger than 2 and 1/7, so y = −4x is steepest.",
    ),
    _q(
        "cc_viii1_yt8", "VIII", "VIII-1",
        "read_graph",
        "On the VIII-1 You Try, a shallow positive line is graphed. Class key: when x = 5, what is y?",
        ["−1", "5", "0", "−2"],
        0,
        "Read the y-value on that graph at x = 5. Classroom answer: y = −1.",
    ),
    # ── VIII-2  Slope ──
    _q(
        "cc_viii2_graph1", "VIII", "VIII-2",
        "slope_from_graph",
        "A line passes through (−4, −1) and (2, 1). What is the slope?",
        ["1/3", "2/3", "−1/3", "2"],
        0,
        "m = (1 − (−1)) / (2 − (−4)) = 2/6 = 1/3. Positive: the line goes up to the right.",
    ),
    _q(
        "cc_viii2_graph2", "VIII", "VIII-2",
        "slope_from_graph",
        "A line passes through (−2, 3) and (3, 2). What is the slope?",
        ["−1/5", "1/5", "−5", "5"],
        0,
        "m = (2 − 3) / (3 − (−2)) = −1/5. Negative: the line goes down to the right.",
    ),
    _q(
        "cc_viii2_zero", "VIII", "VIII-2",
        "slope_from_points",
        "Find the slope through (1, −2) and (7, −2).",
        ["0", "undefined", "6", "−2"],
        0,
        "m = (−2 − (−2)) / (7 − 1) = 0/6 = 0. Same y-values → horizontal line.",
    ),
    _q(
        "cc_viii2_eight", "VIII", "VIII-2",
        "slope_from_points",
        "Find the slope through (2, −4) and (3, 4).",
        ["8", "−8", "2", "1/8"],
        0,
        "m = (4 − (−4)) / (3 − 2) = 8/1 = 8.",
    ),
    _q(
        "cc_viii2_undef", "VIII", "VIII-2",
        "undefined_slope",
        "Find the slope through (1, 8) and (1, 3).",
        ["undefined", "0", "−5", "5"],
        0,
        "m = (3 − 8) / (1 − 1) = −5/0. Same x-values → vertical → undefined.",
    ),
    _q(
        "cc_viii2_table", "VIII", "VIII-2",
        "slope_from_table",
        "The table of a line is x: 1, 4, 7, 10 and y: 8, 6, 4, 2. What is the slope?",
        ["−2/3", "2/3", "−3/2", "3"],
        0,
        "Use (1, 8) and (4, 6): m = (6 − 8) / (4 − 1) = −2/3.",
    ),
    _q(
        "cc_viii2_steeper_a", "VIII", "VIII-2",
        "compare_steepness",
        "Which slope is steeper? Slope A: 7/3. Slope B: 2.",
        ["A, because |7/3| > 2", "B, because 2 is a whole number", "A, because it is a fraction", "They are equally steep"],
        0,
        "Further from 0 is steeper. 7/3 ≈ 2.33 > 2, so A is steeper.",
    ),
    _q(
        "cc_viii2_steeper_b", "VIII", "VIII-2",
        "compare_steepness",
        "Which slope is steeper? Slope A: 5. Slope B: −8.",
        ["B, because |−8| = 8 > 5", "A, because 5 is positive", "A, because 5 is closer to 0", "Neither — negative slopes are not steep"],
        0,
        "Steepness uses distance from 0. |−8| = 8 is further from 0 than 5, so B is steeper.",
    ),
    _q(
        "cc_viii2_tri_len", "VIII", "VIII-2",
        "slope_triangle",
        "On the VIII-2 graph, A is (3, 2), B is (6, 4), and C is (6, 2). What are the lengths of AC and BC?",
        ["AC = 3, BC = 2", "AC = 2, BC = 3", "AC = 6, BC = 4", "AC = 3, BC = 4"],
        0,
        "AC is horizontal from x = 3 to x = 6, length 3. BC is vertical from y = 2 to y = 4, length 2.",
    ),
    _q(
        "cc_viii2_similar", "VIII", "VIII-2",
        "slope_triangle",
        "Slope triangles ABC and DEF on the same line have AC = 3, BC = 2, DF = 6, EF = 4. What can you conclude?",
        [
            "The triangles are similar — both have slope 2/3",
            "The triangles are congruent",
            "DEF is twice as steep as ABC",
            "The line has undefined slope",
        ],
        0,
        "BC/AC = 2/3 and EF/DF = 4/6 = 2/3. Same slope, proportional sides → similar.",
    ),
    # ── VIII-2P  Slope Practice ──
    _q(
        "cc_viii2p_g1", "VIII", "VIII-2P",
        "slope_from_graph",
        "A line passes through (−5, −4) and (−3, 1). What is the slope?",
        ["5/2", "2/5", "−5/2", "1"],
        0,
        "m = (1 − (−4)) / (−3 − (−5)) = 5/2. Positive.",
    ),
    _q(
        "cc_viii2p_n5", "VIII", "VIII-2P",
        "slope_from_points",
        "Find the slope through (−2, 6) and (3, −8).",
        ["−14/5", "14/5", "−5/14", "−14"],
        0,
        "m = (−8 − 6) / (3 − (−2)) = −14/5. Keep it improper.",
    ),
    _q(
        "cc_viii2p_n6", "VIII", "VIII-2P",
        "slope_from_points",
        "Find the slope through (10, −4) and (−4, 15).",
        ["−19/14", "19/14", "−14/19", "19/−6"],
        0,
        "m = (15 − (−4)) / (−4 − 10) = 19/(−14) = −19/14.",
    ),
    _q(
        "cc_viii2p_n3", "VIII", "VIII-2P",
        "slope_from_points",
        "Find the slope through (1, 8) and (10, 2).",
        ["−2/3", "2/3", "−6/9", "−3/2"],
        0,
        "m = (2 − 8) / (10 − 1) = −6/9 = −2/3. Keep it simplified.",
    ),
    _q(
        "cc_viii2p_n4", "VIII", "VIII-2P",
        "slope_from_points",
        "Find the slope through (3, 5) and (7, 11).",
        ["3/2", "2/3", "6/4", "−3/2"],
        0,
        "m = (11 − 5) / (7 − 3) = 6/4 = 3/2.",
    ),
    _q(
        "cc_viii2p_steepest", "VIII", "VIII-2P",
        "compare_steepness",
        "Slopes of four lines: −2/3, 3/2, −14/5, and −19/14. Which is steepest, and which is least steep?",
        [
            "Steepest −14/5; least steep −2/3",
            "Steepest 3/2; least steep −19/14",
            "Steepest −2/3; least steep −14/5",
            "Steepest −19/14; least steep 3/2",
        ],
        0,
        "|−14/5| = 2.8 is furthest from 0 (steepest). |−2/3| ≈ 0.67 is closest to 0 (least steep).",
    ),
    _q(
        "cc_viii2p_t8", "VIII", "VIII-2P",
        "slope_from_table",
        "A line’s table is x: −8, −2, 4, 10 and y: 8, 1, −6, −13. What is the slope?",
        ["−7/6", "7/6", "−6/7", "−13"],
        0,
        "Use (4, −6) and (10, −13): m = (−13 − (−6)) / (10 − 4) = −7/6.",
    ),
    _q(
        "cc_viii2p_t9", "VIII", "VIII-2P",
        "slope_from_table",
        "A line’s table is x: −3, 2, 7, 12 and y: 0, 2, 4, 6. What is the slope?",
        ["2/5", "5/2", "2", "1/2"],
        0,
        "Use (7, 4) and (12, 6): m = (6 − 4) / (12 − 7) = 2/5.",
    ),
    _q(
        "cc_viii2p_colin", "VIII", "VIII-2P",
        "collinear",
        "Without graphing, do A(−2, −1), B(1, 5), and C(4, 11) lie on the same line?",
        [
            "Yes — AB and BC both have slope 2",
            "No — the slopes do not match",
            "Yes — the y-values go up by 6 each time, ignoring x",
            "Cannot tell without a graph",
        ],
        0,
        "AB: (5 − (−1)) / (1 − (−2)) = 6/3 = 2. BC: (11 − 5) / (4 − 1) = 6/3 = 2. Same slope → collinear.",
    ),
    _q(
        "cc_viii2p_k", "VIII", "VIII-2P",
        "missing_k",
        "The line through (1, 3) and (5, k) has slope 2. What is k?",
        ["11", "8", "5", "7"],
        0,
        "(k − 3) / (5 − 1) = 2 → (k − 3)/4 = 2 → k − 3 = 8 → k = 11.",
    ),
    _q(
        "cc_viii2p_samex", "VIII", "VIII-2P",
        "undefined_slope",
        "How can you tell that the line through (6, 7) and (6, 12) has undefined slope without doing any work?",
        [
            "The x-coordinates are the same, so the line is vertical",
            "The y-coordinates are different, so slope is 0",
            "12 − 7 = 5, so the slope is 5",
            "Any two points determine a slope of 1",
        ],
        0,
        "Same x, different y → vertical line → run = 0 → undefined.",
    ),
    _q(
        "cc_viii2p_oct", "VIII", "VIII-2P",
        "octagon_walkway",
        "Regular octagons of side 1 are joined in a row (Fig 1 one octagon, Fig 2 two, …). Write an expression for the perimeter of the nth figure, then the 50th perimeter.",
        ["6n + 2; 302", "8n; 400", "6n; 300", "8 + 6n; 308"],
        0,
        "Fig 1 = 8, Fig 2 = 14, Fig 3 = 20. Constant difference 6 (hide 2 sides at each join). 8 + 6(n − 1) = 6n + 2. 6(50) + 2 = 302.",
    ),
    _q(
        "cc_viii2p_belda", "VIII", "VIII-2P",
        "triangle_perimeter",
        "Belda has an equilateral triangle. One side is 20 less than 1/2 of the perimeter. Another side is 10 more than 1/4 of the perimeter. What is the perimeter?",
        ["120", "80", "40", "60"],
        0,
        "Sides equal: (1/2)P − 20 = (1/4)P + 10 → (1/4)P = 30 → P = 120.",
    ),
    _q(
        "cc_viii2p_nfc", "VIII", "VIII-2P",
        "two_parts_make_total",
        "49ers scored 22 more than 1/3 of the total points T. Packers scored 3 more than 1/9 of T. Together they scored all T points. What is T, and what was the score?",
        [
            "T = 45; 49ers 37, Packers 8",
            "T = 45; 49ers 8, Packers 37",
            "T = 75; 49ers 47, Packers 28",
            "T = 27; 49ers 31, Packers 6",
        ],
        0,
        "(1/3)T + 22 + (1/9)T + 3 = T → 225 = 5T → T = 45. 49ers 15+22=37. Packers 5+3=8.",
    ),
    _q(
        "cc_viii2p_rev14", "VIII", "VIII-2P",
        "solve_fractions",
        "Solve. (1/3)(x − 4) + 2x = (3/4)x − 9(x + 1)",
        ["x = −92/127", "x = 92/127", "x = −4", "x = 0"],
        0,
        "Multiply by 12: 4(x − 4) + 24x = 9x − 108(x + 1). 28x − 16 = −99x − 108. 127x = −92. x = −92/127. Distribute the −108 onto both terms.",
    ),
    # ── VIII-3  Graph Proportional Relationships ──
    _q(
        "cc_viii3_same_m", "VIII", "VIII-3",
        "direct_variation",
        "In y = mx, what is the relationship among slope, rate of change, and the constant of proportionality?",
        [
            "They are the same number m",
            "Slope is m, but the constant of proportionality is 1/m",
            "Rate of change is b, the y-intercept",
            "They are equal only when the line is horizontal",
        ],
        0,
        "Direct variation is y = mx. Slope, rate of change (y per x), and constant of proportionality are all m.",
    ),
    _q(
        "cc_viii3_origin", "VIII", "VIII-3",
        "direct_variation",
        "What must be true of ALL directly proportional / direct-variation graphs?",
        [
            "The line passes through the origin (0, 0)",
            "The line is always increasing",
            "The slope must be a whole number",
            "The y-intercept can be any number",
        ],
        0,
        "y = mx gives y = 0 when x = 0, so every direct-variation graph goes through (0, 0).",
    ),
    _q(
        "cc_viii3_table_no", "VIII", "VIII-3",
        "direct_variation",
        "Does this table show a directly proportional relationship? x: 1, 2, 3, 4 and y: 12, 18, 24, 30.",
        [
            "No — 12/1 = 12 but 18/2 = 9, so y/x is not constant",
            "Yes — y goes up by 6 each time",
            "Yes — it is a straight pattern of even numbers",
            "No — x cannot start at 1",
        ],
        0,
        "Check y/x for every pair. 12/1 ≠ 18/2, so there is no constant of proportionality.",
    ),
    _q(
        "cc_viii3_table_yes", "VIII", "VIII-3",
        "direct_variation",
        "Does this table show direct variation? x: 1, 3, 7, 30 and y: 4, 12, 28, 120. If so, write the equation.",
        ["Yes — y = 4x", "Yes — y = 4x + 0 is not allowed", "No — the x-values skip around", "Yes — y = x + 3"],
        0,
        "4/1 = 12/3 = 28/7 = 120/30 = 4. Constant y/x, so y = 4x.",
    ),
    _q(
        "cc_viii3_phone", "VIII", "VIII-3",
        "direct_variation",
        "A phone plan costs y = 6x dollars for x gigabytes. Is this direct variation, and what is the rate of change?",
        [
            "Yes — it is y = mx. Rate: $6 per gigabyte",
            "No — money cannot be proportional",
            "Yes, but the rate is $6 total",
            "No — direct variation needs a y-intercept of 6",
        ],
        0,
        "y = 6x matches y = mx and goes through the origin. Slope is $6 per GB.",
    ),
    _q(
        "cc_viii3_titan", "VIII", "VIII-3",
        "direct_variation",
        "Weight y on Titan is proportional to weight x on Earth. 105 lb on Earth weighs 15 lb on Titan. Which equation represents this?",
        ["y = (1/7)x", "y = 7x", "y = 15x + 105", "y = (105/15)x"],
        0,
        "15 = k · 105 → k = 15/105 = 1/7. So y = (1/7)x.",
    ),
    _q(
        "cc_viii3_titan_ice", "VIII", "VIII-3",
        "direct_variation",
        "Using y = (1/7)x for Titan vs Earth, a chunk of ice weighs 4 lb on Titan. How much does it weigh on Earth?",
        ["28 lb", "4/7 lb", "7 lb", "60 lb"],
        0,
        "4 = (1/7)x → x = 28. Four pounds on Titan is 28 pounds on Earth.",
    ),
    _q(
        "cc_viii3_yt1", "VIII", "VIII-3",
        "direct_variation",
        "The table is x: 3, 6, 9, 12 and y: 1, 2, 3, 4. Is this direct variation, and what is the equation?",
        ["Yes — y = (1/3)x", "Yes — y = 3x", "No — y is smaller than x", "Yes — y = x − 2"],
        0,
        "1/3 = 2/6 = 3/9 = 4/12. Constant of proportionality 1/3, so y = (1/3)x.",
    ),
    _q(
        "cc_viii3_yt2", "VIII", "VIII-3",
        "direct_variation",
        "The table is x: 2, 5, 8, 10 and y: 4, 8, 13, 23. Is this direct variation?",
        [
            "No — 4/2 = 2 but 8/5 is not 2, so there is no constant of proportionality",
            "Yes — y keeps increasing",
            "Yes — y = 2x",
            "No — x skipped 3",
        ],
        0,
        "4/2 = 2, but 8/5 = 1.6. The ratios do not match.",
    ),
    _q(
        "cc_viii3_yt3", "VIII", "VIII-3",
        "direct_variation",
        "A straight line has slope 5 and y-intercept 5 (it crosses at (0, 5)). Is this direct variation?",
        [
            "No — it does not pass through (0, 0)",
            "Yes — it is a straight line",
            "Yes — slope 5 is a whole number",
            "Yes — y = 5x + 5 is y = mx",
        ],
        0,
        "Direct variation must be y = mx, through the origin. y = 5x + 5 misses (0, 0).",
    ),
    _q(
        "cc_viii3_yt4", "VIII", "VIII-3",
        "direct_variation",
        "A line through the origin also passes through (1, 4) and (7, 28). Is this direct variation, and what is the equation?",
        ["Yes — y = 4x", "Yes — y = (1/4)x", "No — 28 is too big", "Yes — y = 4x + 1"],
        0,
        "It goes through (0, 0) and m = 4/1 = 4, so y = 4x.",
    ),
    _q(
        "cc_viii3_etsy", "VIII", "VIII-3",
        "interpret_mb",
        "Bobav spends y = 2x dollars on materials to make x items. Interpret the slope.",
        [
            "The slope is $2 per item",
            "The slope is 2 items per dollar",
            "The slope is a $2 starting fee",
            "The slope is the total for 2 items",
        ],
        0,
        "y = 2x is y per x: dollars per item. Each item costs $2 in materials.",
    ),
    _q(
        "cc_viii3_mpg", "VIII", "VIII-3",
        "compare_steepness",
        "Bobik’s truck is y = 18x miles on x gallons. His car graph goes through (1, 25). Which vehicle gets better gas mileage?",
        [
            "The car — 25 miles per gallon vs the truck’s 18",
            "The truck — 18 is the bigger equation",
            "They are the same — both go through the origin",
            "The car — 25 gallons per mile",
        ],
        0,
        "Truck slope 18 mpg. Car slope 25/1 = 25 mpg. The car has the larger rate of change.",
    ),
    _q(
        "cc_viii3_10gal", "VIII", "VIII-3",
        "compare_steepness",
        "Bobik’s car is y = 25x and his truck is y = 18x. How much farther can the car travel than the truck on 10 gallons?",
        ["70 miles", "250 miles", "180 miles", "7 miles"],
        0,
        "Car: 25·10 = 250. Truck: 18·10 = 180. 250 − 180 = 70 miles farther.",
    ),
    _q(
        "cc_viii3_ratio", "VIII", "VIII-3",
        "direct_variation",
        "The quantities x and y are directly proportional. What do you know about the ratio y/x for any point (x, y) on the line (x ≠ 0)?",
        [
            "y/x is always the same (it equals the slope m)",
            "y/x gets bigger as you move right",
            "y/x is always 1",
            "y/x equals the y-intercept",
        ],
        0,
        "Direct variation is y = mx, so y/x = m at every point except the origin.",
    ),
    _q(
        "cc_viii3_rev_slope", "VIII", "VIII-3",
        "slope_from_points",
        "Find the slope of the line through (−4, 12) and (7, −3).",
        ["−15/11", "15/11", "−11/15", "−3/4"],
        0,
        "m = (−3 − 12) / (7 − (−4)) = −15/11.",
    ),
    # ── VIII-4P  Graph Slope-Intercept Form ──
    _q(
        "cc_viii4p_mb1", "VIII", "VIII-4P",
        "slope_intercept",
        "Identify the slope and y-intercept of y = 2x + 1.",
        ["m = 2, b = 1", "m = 1, b = 2", "m = 2, b = 0", "m = −2, b = 1"],
        0,
        "y = mx + b. The coefficient of x is m = 2. The constant is b = 1, so the y-intercept is (0, 1).",
    ),
    _q(
        "cc_viii4p_mb2", "VIII", "VIII-4P",
        "slope_intercept",
        "Identify the slope and y-intercept of y = (1/3)x − 2.",
        ["m = 1/3, b = −2", "m = 3, b = −2", "m = 1/3, b = 2", "m = −2, b = 1/3"],
        0,
        "Already slope-intercept: m = 1/3, b = −2. Plot (0, −2), then up 1 and right 3.",
    ),
    _q(
        "cc_viii4p_mb3", "VIII", "VIII-4P",
        "slope_intercept",
        "Identify the slope and y-intercept of y = −(2/3)x + 1.",
        ["m = −2/3, b = 1", "m = 2/3, b = 1", "m = −2/3, b = −1", "m = 1, b = −2/3"],
        0,
        "Already slope-intercept: m = −2/3, b = 1. Plot (0, 1), then down 2 and right 3.",
    ),
    _q(
        "cc_viii4p_steep", "VIII", "VIII-4P",
        "compare_steepness",
        "Which is steepest: y = 2x + 1, y = (1/3)x − 2, y = −(2/3)x + 1, or y = −(5/2)x − 1?",
        ["y = −(5/2)x − 1", "y = 2x + 1", "y = −(2/3)x + 1", "y = (1/3)x − 2"],
        0,
        "|−5/2| = 2.5 is further from 0 than 2, 2/3, or 1/3, so that line is steepest.",
    ),
    _q(
        "cc_viii4p_rearr", "VIII", "VIII-4P",
        "slope_intercept",
        "Identify the slope and y-intercept of y − 3.5 = −2x.",
        ["m = −2, b = 3.5", "m = −2, b = −3.5", "m = 3.5, b = −2", "m = −2x, b = 3.5"],
        0,
        "Add 3.5: y = −2x + 3.5. So m = −2 and b = 3.5.",
    ),
    _q(
        "cc_viii4p_std", "VIII", "VIII-4P",
        "slope_intercept",
        "Identify the slope and y-intercept of 3x − 8y = 56.",
        ["m = 3/8, b = −7", "m = 3, b = 56", "m = −8, b = 56", "m = 3/8, b = 7"],
        0,
        "Subtract 3x: −8y = −3x + 56. Divide by −8: y = (3/8)x − 7. m = 3/8, b = −7.",
    ),
    _q(
        "cc_viii4p_rent", "VIII", "VIII-4P",
        "interpret_mb",
        "Bobachary’s restaurant cost after x months is y = 9000x + 10000. Interpret the slope and the y-intercept.",
        [
            "Slope: $9000 rent per month. Y-intercept: $10,000 initial deposit",
            "Slope: $10,000 deposit. Y-intercept: $9000 rent per month",
            "Slope: 9000 months. Y-intercept: $10,000 per month",
            "Both numbers are monthly rent",
        ],
        0,
        "Slope is y per x: dollars per month of rent. When x = 0, y = 10000, the initial deposit.",
    ),
    _q(
        "cc_viii4p_k", "VIII", "VIII-4P",
        "missing_k",
        "The line through (9, 4) and (21, k) has slope 4/3. What is k?",
        ["20", "16", "12", "9"],
        0,
        "(k − 4) / (21 − 9) = 4/3 → (k − 4)/12 = 4/3 → k − 4 = 16 → k = 20.",
    ),
    _q(
        "cc_viii4p_t11", "VIII", "VIII-4P",
        "slope_from_table",
        "A line’s table is x: −7, 14, 35 and y: 18, 6, −6. What is the slope?",
        ["−4/7", "4/7", "−7/4", "−12"],
        0,
        "m = (−6 − 18) / (35 − (−7)) = −24/42 = −4/7.",
    ),
    _q(
        "cc_viii4p_direct", "VIII", "VIII-4P",
        "direct_variation",
        "Fill in the table so it is directly proportional. x: 4, 8, b and y: 20, a, 100. What are a and b?",
        ["a = 40, b = 20", "a = 40, b = 40", "a = 24, b = 80", "a = 20, b = 100"],
        0,
        "y/x is constant: 20/4 = 5. Then a = 5·8 = 40 and 100 = 5b → b = 20. So y = 5x.",
    ),
    _q(
        "cc_viii4p_burrito", "VIII", "VIII-4P",
        "direct_variation",
        "Money spent y on x Bhurros is y = 8x. Is this direct variation, and what is the rate of change?",
        [
            "Yes — it is y = mx. Rate: $8 per burrito",
            "No — it does not go through the origin",
            "Yes, but the rate is $8 total",
            "No — direct variation needs a y-intercept of 8",
        ],
        0,
        "y = 8x matches y = mx (through the origin). The rate of change is $8 per burrito.",
    ),
    _q(
        "cc_viii4p_n10", "VIII", "VIII-4P",
        "slope_from_points",
        "Find the slope through (6, 13) and (14, 27).",
        ["7/4", "4/7", "14/8", "2"],
        0,
        "m = (27 − 13) / (14 − 6) = 14/8 = 7/4.",
    ),
    _q(
        "cc_viii4p_undef", "VIII", "VIII-4P",
        "undefined_slope",
        "Give an example of two points from a line that has undefined slope.",
        [
            "Same x, different y — for example (12, 4) and (12, 9)",
            "Same y, different x — for example (4, 12) and (9, 12)",
            "Any two points with slope 1",
            "(0, 0) and (1, 1)",
        ],
        0,
        "Undefined slope means a vertical line: the x-coordinates match and you would divide by 0.",
    ),
    _q(
        "cc_viii4p_zero", "VIII", "VIII-4P",
        "slope_from_points",
        "Give an example of two points from a line that has zero slope.",
        [
            "Same y, different x — for example (4, 12) and (9, 12)",
            "Same x, different y — for example (12, 4) and (12, 9)",
            "Any two points through the origin",
            "(0, 0) and (0, 5)",
        ],
        0,
        "Zero slope means a horizontal line: the y-coordinates match, so rise = 0.",
    ),
    _q(
        "cc_viii4p_read_y2", "VIII", "VIII-4P",
        "read_graph",
        "The VIII-4P review graph crosses the y-axis at (0, 1) and also passes through (5, 2). What is x when y = 2?",
        ["5", "2", "1", "4"],
        0,
        "The point (5, 2) is on the line, so when y = 2, x = 5. Check: slope = (2 − 1)/(5 − 0) = 1/5, and (1/5)(5) + 1 = 2.",
    ),
    # ── VIII-5  Graphing in Standard Form ──
    _q(
        "cc_viii5_int1", "VIII", "VIII-5",
        "intercepts",
        "Find the x-intercept and y-intercept of 6x + 7y = 84.",
        ["x-int 14, y-int 12", "x-int 12, y-int 14", "x-int 84, y-int 0", "x-int 7, y-int 6"],
        0,
        "y = 0 → 6x = 84 → x = 14. x = 0 → 7y = 84 → y = 12.",
    ),
    _q(
        "cc_viii5_int2", "VIII", "VIII-5",
        "intercepts",
        "Find the x-intercept and y-intercept of 15x − 4y = 120.",
        ["x-int 8, y-int −30", "x-int 8, y-int 30", "x-int −8, y-int −30", "x-int 15, y-int −4"],
        0,
        "y = 0 → 15x = 120 → x = 8. x = 0 → −4y = 120 → y = −30.",
    ),
    _q(
        "cc_viii5_int3", "VIII", "VIII-5",
        "intercepts",
        "Find the x-intercept and y-intercept of y = 2x − 5.",
        ["x-int 5/2, y-int −5", "x-int −5, y-int 5/2", "x-int 5, y-int −5", "x-int −5/2, y-int 2"],
        0,
        "Y-intercept is b = −5. X-intercept: 0 = 2x − 5 → x = 5/2.",
    ),
    _q(
        "cc_viii5_int4", "VIII", "VIII-5",
        "intercepts",
        "Find the x-intercept of y = (1/4)x + 8.",
        ["−32", "8", "32", "−8"],
        0,
        "Set y = 0: 0 = (1/4)x + 8. Multiply by 4: 0 = x + 32 → x = −32.",
    ),
    _q(
        "cc_viii5_g5", "VIII", "VIII-5",
        "intercepts",
        "Graph 3x + 2y = 18 using intercepts. Which points should you plot?",
        ["(6, 0) and (0, 9)", "(18, 0) and (0, 18)", "(3, 0) and (0, 2)", "(0, 6) and (9, 0)"],
        0,
        "y = 0 → 3x = 18 → (6, 0). x = 0 → 2y = 18 → (0, 9). Connect those intercepts.",
    ),
    _q(
        "cc_viii5_board", "VIII", "VIII-5",
        "slope_intercept",
        "Write −2x + 3y = −6 in slope-intercept form.",
        ["y = (2/3)x − 2", "y = −(2/3)x − 2", "y = (2/3)x + 2", "y = 2x − 2"],
        0,
        "Add 2x: 3y = 2x − 6. Divide by 3: y = (2/3)x − 2.",
    ),
    _q(
        "cc_viii5_board_int", "VIII", "VIII-5",
        "intercepts",
        "Graph −2x + 3y = −6 using intercepts. Which points should you plot?",
        ["(3, 0) and (0, −2)", "(−2, 0) and (0, 3)", "(0, 0) and (3, −2)", "(6, 0) and (0, 9)"],
        0,
        "y = 0 → −2x = −6 → x = 3, so (3, 0). x = 0 → 3y = −6 → y = −2, so (0, −2).",
    ),
    _q(
        "cc_viii5_apples", "VIII", "VIII-5",
        "interpret_intercepts",
        "Apples cost $1.50/lb and bananas $0.60/lb with $6 to spend: 1.5x + 0.6y = 6. What do the intercepts mean?",
        [
            "x-int 4: 4 lb apples and 0 bananas. y-int 10: 10 lb bananas and 0 apples",
            "x-int 10: 10 lb apples. y-int 4: 4 lb bananas",
            "Both intercepts mean he spends $0",
            "x-int 6: 6 lb of each fruit",
        ],
        0,
        "1.5x = 6 → x = 4 (all apples). 0.6y = 6 → y = 10 (all bananas). Each plan spends the whole $6.",
    ),
    _q(
        "cc_viii5_scuba", "VIII", "VIII-5",
        "interpret_intercepts",
        "A boat is $250/day and gear is $50/day. Bobuie spends $1000: 250x + 50y = 1000. What do the intercepts mean?",
        [
            "x-int 4: boat 4 days, gear 0. y-int 20: gear 20 days, boat 0",
            "x-int 20: boat 20 days. y-int 4: gear 4 days",
            "x-int 250: the boat costs $250. y-int 50: gear costs $50",
            "The intercepts are not useful because she must rent both",
        ],
        0,
        "250x = 1000 → x = 4. 50y = 1000 → y = 20. All boat or all gear to spend exactly $1000.",
    ),
    _q(
        "cc_viii5_vet", "VIII", "VIII-5",
        "context_intercept",
        "A vet charges $80 plus $40 per hour: y = 40x + 80. The x-intercept is negative. Does that value make sense here?",
        [
            "No — a vet cannot visit for negative hours",
            "Yes — it is the number of free hours",
            "Yes — intercepts always make sense",
            "No — the y-intercept should be 40",
        ],
        0,
        "Set y = 0: 40x + 80 = 0 → x = −2. Negative hours are not a real visit, so the x-intercept does not make sense in context.",
    ),
    # ── IX  Semester Exam (BFP review, Units 1–8) ──
    _q(
        "cc_se_01", "IX", "BFP",
        "evaluate_mixed",
        "Evaluate. 18 ÷ √81 − 5(2⁴) − 15 · 2",
        ["−108", "−78", "2", "108"],
        0,
        "√81 = 9 and 2⁴ = 16. 18÷9 = 2, 5(16) = 80, 15·2 = 30. 2 − 80 − 30 = −108.",
    ),
    _q(
        "cc_se_02", "IX", "BFP",
        "repeating_to_fraction",
        "Convert 4.08 with the 8 repeating (4.0888…) to a fraction.",
        ["184/45", "408/100", "404/99", "41/10"],
        0,
        "x = 4.0888…. 10x = 40.888…. Subtract: 9x = 36.8 = 368/10. x = 368/90 = 184/45.",
    ),
    _q(
        "cc_se_03", "IX", "BFP",
        "exponent_quotient",
        "Simplify. Write only positive exponents.\n(5x²)³ y⁹ / (x⁻² y)",
        ["125x⁸y⁸", "125x⁶y⁸", "15x⁸y⁹", "125x⁴y⁸"],
        0,
        "(5x²)³ = 125x⁶. Then 125x⁶ y⁹ / (x⁻² y) = 125 x^{6−(−2)} y^{9−1} = 125x⁸y⁸.",
    ),
    _q(
        "cc_se_04", "IX", "BFP",
        "exponent_quotient",
        "Simplify. Write only positive exponents.\n8x⁻² y⁻¹⁰ / (16 x²⁰ y⁹)",
        ["1/(2x²² y¹⁹)", "1/(2x¹⁸ y¹⁹)", "2/(x²² y¹⁹)", "x²² y¹⁹ / 2"],
        0,
        "8/16 = 1/2. x^{-2−20} = x⁻²² and y^{-10−9} = y⁻¹⁹. So 1/(2x²² y¹⁹).",
    ),
    _q(
        "cc_se_05", "IX", "BFP",
        "power_of_power",
        "Bobthew claims that if you triple 3²⁷, you will get 3²⁸. Is he correct?",
        [
            "Yes — 3 · 3²⁷ = 3²⁸",
            "No — tripling gives 9²⁷",
            "No — you add 3, so 3³⁰",
            "Yes — 3²⁷ · 3²⁷ = 3²⁸",
        ],
        0,
        "Triple means multiply by 3: 3¹ · 3²⁷ = 3²⁸. Same base, add the exponents.",
    ),
    _q(
        "cc_se_07", "IX", "BFP",
        "describe_sequence",
        "A sequence of figures: 1st is 1×1 with a bottom row of 2; 2nd is 2×2 with a bottom row of 4; 3rd is 3×3 with a bottom row of 6. What is the 4th figure, and the pattern?",
        [
            "4×4 square plus a bottom row of 8; nth is an n×n square plus a row of 2n",
            "4×4 square only",
            "A row of 8 squares only",
            "5×5 square plus a row of 10",
        ],
        0,
        "Each figure is an n×n square with a doubled bottom row of 2n extra squares.",
    ),
    _q(
        "cc_se_08", "IX", "BFP",
        "cube_volume",
        "A cube has volume 216 in³. You put a square sticker with a ½ inch border on each edge of a face. What are the sticker’s dimensions?",
        ["5 in × 5 in", "6 in × 6 in", "5.5 in × 5.5 in", "216 in × 216 in"],
        0,
        "∛216 = 6, so each face is 6×6. Subtract ½ in on both sides: 6 − 1 = 5. The sticker is 5 in by 5 in.",
    ),
    _q(
        "cc_se_09", "IX", "BFP",
        "square_fence",
        "Bobstopher has 49 yd of fencing for a square. He says each side will be 7 yd. Is he correct?",
        [
            "No — he took √49. Side = 49/4 = 12.25 yd",
            "Yes — √49 = 7",
            "No — the side is 49 yd",
            "Yes — 49 ÷ 7 = 7",
        ],
        0,
        "Fencing is the perimeter. Each side is 49/4 = 12.25 yd, not √49.",
    ),
    _q(
        "cc_se_10", "IX", "BFP",
        "cube_root_estimate",
        "Estimate ∛81 to the nearest tenth.",
        ["4.3", "4.0", "9.0", "5.0"],
        0,
        "4³ = 64 and 5³ = 125. 81 is 17/61 of the way from 64 to 125, about 4.3.",
    ),
    _q(
        "cc_se_11a", "IX", "BFP",
        "sci_subtract",
        "Bobathan ate 6.4 × 10⁸ burritos Monday and 8 × 10¹⁰ Tuesday. How many more on Tuesday?",
        ["7.936 × 10¹⁰", "1.6 × 10²", "8.64 × 10¹⁰", "1.6 × 10⁸"],
        0,
        "Rewrite 6.4 × 10⁸ as 0.064 × 10¹⁰. 8 − 0.064 = 7.936, so 7.936 × 10¹⁰.",
    ),
    _q(
        "cc_se_11b", "IX", "BFP",
        "sci_divide",
        "Bobathan ate 6.4 × 10⁸ burritos Monday and 8 × 10¹⁰ Tuesday. How many times more on Tuesday?",
        ["125", "7.936 × 10¹⁰", "1.25", "80"],
        0,
        "(8 × 10¹⁰) / (6.4 × 10⁸) = 1.25 × 10² = 125 times more.",
    ),
    _q(
        "cc_se_12", "IX", "BFP",
        "classify_number",
        "Which classifications describe ∛(−125)?",
        [
            "Real and Integer",
            "Real, Whole, and Integer",
            "Natural and Integer",
            "Irrational and Real",
        ],
        0,
        "∛(−125) = −5. It is real and an integer. Negative numbers are not whole or natural. −5 is rational.",
    ),
    _q(
        "cc_se_13", "IX", "BFP",
        "percent_convert",
        "Convert 88% to a decimal and a fraction in simplest form.",
        ["0.88 and 22/25", "0.88 and 88/100", "8.8 and 22/25", "0.088 and 11/125"],
        0,
        "88% = 88/100 = 0.88. 88/100 ÷ 4 = 22/25.",
    ),
    _q(
        "cc_se_14", "IX", "BFP",
        "repeating_decimal",
        "Write 1/11 as a decimal.",
        ["0.090909… (9 repeating)", "0.1", "0.11", "0.09"],
        0,
        "11 into 1.00 is 0.090909…, so 0.0 with 9 repeating.",
    ),
    _q(
        "cc_se_15", "IX", "BFP",
        "irrational_which",
        "Which of these are irrational? (A) 2.8675309…  (B) √144  (C) 2.585858…  (D) 0.777…  (E) ∛12",
        ["A and E", "B and D", "E only", "A, C, and E"],
        0,
        "√144 = 12 and the repeating decimals are rational. 2.8675309… has no bar, and ∛12 is not a perfect cube, so A and E.",
    ),
    _q(
        "cc_se_16", "IX", "BFP",
        "compare_to_root",
        "Which number is greater than √20? (A) 200%  (B) 4.4  (C) 21/5  (D) ∛125",
        ["D only", "B and D", "A and D", "All of them"],
        0,
        "√20 ≈ 4.47. 200% = 2, 4.4 < 4.47, 21/5 = 4.2. ∛125 = 5, which is greater.",
    ),
    _q(
        "cc_se_17", "IX", "BFP",
        "mixed_division",
        "Each side of a square garden is 18 ⅔ ft. Paving stones are 8/9 ft long. How many stones line the whole garden?",
        ["84", "21", "56", "18"],
        0,
        "Stones per side: (56/3) ÷ (8/9) = 21. Four sides: 21 × 4 = 84.",
    ),
    _q(
        "cc_se_18", "IX", "BFP",
        "rational_or_not",
        "Is √18 rational or irrational?",
        [
            "Irrational — 18 is not a perfect square",
            "Rational — it is a square root",
            "Rational — 18/1",
            "Irrational — all square roots are irrational",
        ],
        0,
        "√18 = 3√2, and 18 is not a perfect square, so it is irrational.",
    ),
    _q(
        "cc_se_19", "IX", "BFP",
        "order_numbers",
        "Order from least to greatest: 5.12,  √26,  11/2,  5.555… (5 repeating)",
        [
            "√26, 5.12, 11/2, 5.555…",
            "5.12, √26, 11/2, 5.555…",
            "11/2, 5.12, √26, 5.555…",
            "√26, 11/2, 5.12, 5.555…",
        ],
        0,
        "√26 ≈ 5.1, 5.12, 11/2 = 5.5, 5.555… is 5.5 with 5 repeating. Least to greatest: √26, 5.12, 11/2, 5.555….",
    ),
    _q(
        "cc_se_20", "IX", "BFP",
        "estimate_root",
        "√32 is between which two whole numbers, and about what tenth?",
        ["Between 5 and 6, about 5.7", "Between 4 and 5, about 4.5", "Between 16 and 17", "Exactly 6"],
        0,
        "√25 = 5 and √36 = 6. 32 is closer to 36, so √32 ≈ 5.7.",
    ),
    _q(
        "cc_se_21", "IX", "BFP",
        "negative_exponents",
        "Evaluate 2⁻⁸ · 2⁻⁷. Write only positive exponents.",
        ["1/2¹⁵", "2⁻¹⁵", "1/2⁵⁶", "4⁻¹⁵"],
        0,
        "Same base: add exponents. 2^{-8 + -7} = 2⁻¹⁵ = 1/2¹⁵.",
    ),
    _q(
        "cc_se_22", "IX", "BFP",
        "area_exponents",
        "A rectangle has sides 5x⁴ and 8x⁸. Write an expression for the area.",
        ["40x¹²", "13x¹²", "40x³²", "13x⁴"],
        0,
        "Area is product: 5·8 x^{4+8} = 40x¹².",
    ),
    _q(
        "cc_se_23", "IX", "BFP",
        "power_of_power",
        "Simplify (x⁴)⁸ and x³⁶ / x⁶.",
        ["x³² and x³⁰", "x¹² and x⁶", "x³² and x⁶", "x⁴ and x³⁰"],
        0,
        "(x⁴)⁸ = x³². x³⁶ / x⁶ = x³⁰.",
    ),
    _q(
        "cc_se_24", "IX", "BFP",
        "equivalent_powers",
        "Which expressions are equivalent to (5⁸)²?",
        [
            "25⁸, (5²)⁸, and 5¹⁶",
            "5¹⁰ and 5¹⁶",
            "5⁶⁴ only",
            "25⁸ only",
        ],
        0,
        "(5⁸)² = 5¹⁶. 25⁸ = (5²)⁸ = 5¹⁶, and (5²)⁸ = 5¹⁶. 5¹⁰ and 5⁶⁴ are not equal.",
    ),
    _q(
        "cc_se_25", "IX", "BFP",
        "negative_exponents",
        "Bob won a race by 5⁻³ seconds. Write an equivalent time without a negative exponent.",
        ["1/125 sec", "1/15 sec", "125 sec", "−125 sec"],
        0,
        "5⁻³ = 1/5³ = 1/125 seconds.",
    ),
    _q(
        "cc_se_26", "IX", "BFP",
        "sci_multiply",
        "A mural is 3.2 × 10⁸ ft by 5 × 10² ft. What is the area in scientific notation?",
        ["1.6 × 10¹¹ ft²", "16 × 10¹⁰ ft²", "8.2 × 10¹⁰ ft²", "1.6 × 10¹⁰ ft²"],
        0,
        "(3.2 × 5) × 10^{8+2} = 16 × 10¹⁰ = 1.6 × 10¹¹ ft².",
    ),
    _q(
        "cc_se_27", "IX", "BFP",
        "perimeter_solve",
        "A rectangle is (2x + 2) m by (3x + 8) m. The perimeter is 100 m. What is x?",
        ["8", "10", "20", "4"],
        0,
        "2(2x+2) + 2(3x+8) = 100 → 4x+4 + 6x+16 = 100 → 10x = 80 → x = 8.",
    ),
    _q(
        "cc_se_28", "IX", "BFP",
        "solve_multi",
        "Solve. 11 − 10(x + 5) = 70",
        ["x = −109/10", "x = −5.9", "x = 4", "x = −39/10"],
        0,
        "11 − 10x − 50 = 70 → −39 − 10x = 70 → −10x = 109 → x = −109/10.",
    ),
    _q(
        "cc_se_29", "IX", "BFP",
        "classify_solutions",
        "Solve. 10x + 12 = 12 − 10x",
        ["x = 0 (one solution)", "Infinite solutions", "No solution", "x = 12"],
        0,
        "Add 10x: 20x + 12 = 12. Subtract 12: 20x = 0. x = 0, one solution.",
    ),
    _q(
        "cc_se_30", "IX", "BFP",
        "clear_fractions",
        "Solve. (5/4)x − 1/12 = x + 5/2",
        ["x = 31/3", "x = 31", "x = 3/31", "x = 11/3"],
        0,
        "Multiply by 12: 15x − 1 = 12x + 30. 3x = 31. x = 31/3.",
    ),
    _q(
        "cc_se_31", "IX", "BFP",
        "classify_solutions",
        "Solve. 3x − 5(10 + x) = −2x + 12",
        ["No solution", "Infinite solutions", "x = 0", "x = 31"],
        0,
        "3x − 50 − 5x = −2x + 12 → −2x − 50 = −2x + 12 → −50 = 12, false. No solution.",
    ),
    _q(
        "cc_se_32", "IX", "BFP",
        "classify_solutions",
        "Solve. 5(x + 9) − 4x + 8 = x + 53",
        ["Infinite solutions", "No solution", "x = 0", "x = 53"],
        0,
        "5x + 45 − 4x + 8 = x + 53 → x + 53 = x + 53, true. Infinite solutions.",
    ),
    _q(
        "cc_se_33", "IX", "BFP",
        "square_perimeter",
        "One side of a square is 12 more than 1/8 of the perimeter. Another side is 18 more than 1/16 of the perimeter. What is the perimeter?",
        ["96", "144", "48", "192"],
        0,
        "Sides equal: (1/8)P + 12 = (1/16)P + 18. Multiply by 16: 2P + 192 = P + 288. P = 96.",
    ),
    _q(
        "cc_se_34", "IX", "BFP",
        "square_sides",
        "A square has sides 7x + 3 and 13 + 5x. What is x, and what is the area (units are Bobs)?",
        ["x = 5; area 1444", "x = 5; area 38", "x = 8; area 1444", "x = 2; area 169"],
        0,
        "7x + 3 = 13 + 5x → 2x = 10 → x = 5. Side = 38. Area = 38² = 1444 square Bobs.",
    ),
    _q(
        "cc_se_36", "IX", "BFP",
        "two_parts_total",
        "Bobriella ate the same number of watermelons in May and June. May: 9 more than 3/4 of the total. June: 63 more than 3/8 of the total. What is the total?",
        ["144", "96", "72", "216"],
        0,
        "(3/4)T + 9 = (3/8)T + 63. Multiply by 8: 6T + 72 = 3T + 504. 3T = 432. T = 144.",
    ),
    _q(
        "cc_se_39", "IX", "BFP",
        "octagon_walkway",
        "Regular octagons of side 1 cm are joined in a row (Fig 1 one octagon, Fig 2 two, …). Expression for the nth perimeter, then the 101st perimeter.",
        ["6n + 2; 608 cm", "8n; 808 cm", "6n; 606 cm", "8 + 6n; 614 cm"],
        0,
        "Fig 1 = 8, then +6 each time (hide 2 sides). 8 + 6(n−1) = 6n + 2. 6(101) + 2 = 608 cm.",
    ),
    _q(
        "cc_se_41", "IX", "BFP",
        "bags_cubes",
        "On a balance scale, 3x + 1 = x + 7. What is x, and what is one inverse-operation step?",
        [
            "x = 3 — remove 1 bag and 1 cube from each pan",
            "x = 8 — add the 1 and 7",
            "x = 4 — divide by 3 first",
            "x = 6 — the cubes on the right are the answer",
        ],
        0,
        "Subtract x and 1 from both sides: 2x = 6 → x = 3. Same as removing 1 bag and 1 cube from each pan.",
    ),
    _q(
        "cc_se_42", "IX", "BFP",
        "missing_p",
        "A line with slope −7/4 goes through (8, −4) and (p, −25). What is p?",
        ["20", "12", "16", "−20"],
        0,
        "(−25 − (−4)) / (p − 8) = −7/4 → −21/(p−8) = −7/4 → p − 8 = 12 → p = 20.",
    ),
    _q(
        "cc_se_43", "IX", "BFP",
        "slope_intercept",
        "A graphed line crosses the y-axis at (0, −4) and also goes through (24, 0). Write y = mx + b.",
        ["y = (1/6)x − 4", "y = 6x − 4", "y = (1/6)x + 4", "y = −4x + 1/6"],
        0,
        "b = −4. m = (0 − (−4)) / (24 − 0) = 4/24 = 1/6. So y = (1/6)x − 4.",
    ),
    _q(
        "cc_se_44", "IX", "BFP",
        "slope_from_table",
        "Find the rate of change for the table x: −14, 7, 35 and y: −4, 14, 38.",
        ["6/7", "7/6", "24/28", "2"],
        0,
        "Use (7, 14) and (35, 38): m = (38 − 14) / (35 − 7) = 24/28 = 6/7.",
    ),
    _q(
        "cc_se_45", "IX", "BFP",
        "compare_steepness",
        "Which equation has an increasing slope that is steeper than y = −8x?",
        ["y = 10x + 3", "y = −9x", "y = 8x − 1", "y = (1/2)x"],
        0,
        "Increasing means positive m. Steeper than |−8| = 8 means |m| > 8. y = 10x + 3 has m = 10.",
    ),
    _q(
        "cc_se_46", "IX", "BFP",
        "collinear_ratio",
        "On a slope triangle, B to C has Δy = 8 and Δx = 20. Point D is on line BC. What is Δy/Δx from B to D?",
        ["2/5", "5/2", "8/20 is different from B to D", "20/8"],
        0,
        "Points on the same line have the same slope. 8/20 = 2/5 from B to D as well.",
    ),
    _q(
        "cc_se_47", "IX", "BFP",
        "table_points",
        "Graph y = −(1/3)x + 7 using a table. Which ordered pairs belong on the table?",
        [
            "(−3, 8), (0, 7), (3, 6)",
            "(−3, 6), (0, 7), (3, 8)",
            "(0, −1/3), (7, 0)",
            "(1, 7), (2, 6), (3, 5)",
        ],
        0,
        "x = −3 → y = 1 + 7 = 8. x = 0 → y = 7. x = 3 → y = −1 + 7 = 6.",
    ),
    _q(
        "cc_se_50", "IX", "BFP",
        "intercepts",
        "Find the x-intercept and y-intercept of y = 2x + 11.",
        ["x-int −11/2, y-int 11", "x-int 11, y-int −11/2", "x-int 2, y-int 11", "x-int −11, y-int 2"],
        0,
        "Y-intercept is b = 11. Set y = 0: 0 = 2x + 11 → x = −11/2.",
    ),
    _q(
        "cc_se_51", "IX", "BFP",
        "interpret_rate",
        "A truck-rental graph goes through (0, 40) and (50, 80), with x = miles and y = cost in dollars. What is the rate of change, and what does it mean?",
        [
            "$4 per 5 miles (or $0.80 per mile) — cost per mile after the fee",
            "$40 per mile",
            "$80 for 50 miles is the fee",
            "Slope 50/80 dollars per mile",
        ],
        0,
        "m = (80 − 40)/(50 − 0) = 40/50 = 4/5. That is $4 per 5 miles, or $0.80 per mile.",
    ),
    _q(
        "cc_se_52", "IX", "BFP",
        "interpret_mb",
        "The same truck-rental graph crosses the y-axis at (0, 40). What does the y-intercept mean?",
        [
            "$40 initial hiring fee when you have driven 0 miles",
            "$40 per mile",
            "You can drive 40 miles free",
            "The truck costs $40 total",
        ],
        0,
        "When x = 0 miles, y = 40 dollars — the starting fee before any miles.",
    ),
    _q(
        "cc_se_53", "IX", "BFP",
        "read_graph",
        "On the truck-rental graph through (0, 40) and (50, 80), how many miles can you travel for $80?",
        ["50 miles", "80 miles", "40 miles", "100 miles"],
        0,
        "The point (50, 80) is on the line. Check: 0.80(50) + 40 = 80.",
    ),
    _q(
        "cc_se_54", "IX", "BFP",
        "hours_rate",
        "You drive 70 miles in 1 hour (210 miles in 3 hours). At this rate, how many hours to go 420 miles?",
        ["6 hours", "4 hours", "70 hours", "3 hours"],
        0,
        "70 miles per hour: 420/70 = 6 hours. Or the table 1→70, 6→420.",
    ),
    _q(
        "cc_se_55", "IX", "BFP",
        "direct_variation",
        "You drive 70 miles in 1 hour and 210 miles in 3 hours. Is this directly proportional? Write an equation.",
        [
            "Yes — 70/1 = 210/3. y = 70x (x hours, y miles)",
            "No — it does not go through the origin",
            "Yes — y = 70x + 1",
            "No — hours and miles are different units",
        ],
        0,
        "The ratio miles/hours stays 70. That is y = 70x, through the origin.",
    ),
    _q(
        "cc_se_57", "IX", "BFP",
        "direct_variation",
        "Laser Ninja league cost is y = 2x + 10. Cannon Pirate is y = 4x. Which is directly proportional?",
        [
            "Only Cannon Pirate — it is y = mx through the origin",
            "Both — both are lines",
            "Only Laser Ninja — it has a y-intercept",
            "Neither",
        ],
        0,
        "Direct variation is y = mx. Cannon Pirate is y = 4x. Laser Ninja’s +10 means it misses (0, 0).",
    ),
    _q(
        "cc_se_58", "IX", "BFP",
        "interpret_rate",
        "Laser Ninja cost y = 2x + 10 and Cannon Pirate y = 4x, with y in millions of dollars and x in years. Interpret both rates of change.",
        [
            "Laser $2 million per year; Cannon $4 million per year",
            "Laser $10 million per year; Cannon $4 million per year",
            "Both cost $2 million per year",
            "Laser $2 per year; Cannon $4 total",
        ],
        0,
        "Slope is y per x: millions of dollars per year in the league.",
    ),
    _q(
        "cc_se_59", "IX", "BFP",
        "interpret_mb",
        "Laser Ninja league cost is y = 2x + 10 (millions of dollars after x years). What does the y-intercept mean?",
        [
            "$10 million to join at year 0",
            "$10 million per year",
            "The league lasts 10 years",
            "You get $10 million back",
        ],
        0,
        "When x = 0, y = 10. That is the start-up / join cost before any years in the league.",
    ),
]


def list_sections() -> list[dict]:
    return [dict(SECTIONS[key]) for key in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")]


def get_section(section_id: str) -> dict | None:
    sid = str(section_id).strip().upper() or ""
    if sid in {"VI-1", "VI-2", "VI-3", "VI1", "VI2", "VI3"}:
        sid = "VI"
    if sid in {
        "VII-1", "VII-2", "VII-3", "VII-4", "VII-5", "VII-R",
        "VII1", "VII2", "VII3", "VII4", "VII5", "VIIR", "U7",
    }:
        sid = "VII"
    if sid in {
        "VIII-1", "VIII-2", "VIII-2P", "VIII-3", "VIII-4", "VIII-4P", "VIII-5",
        "VIII1", "VIII2", "VIII2P", "VIII3", "VIII4", "VIII4P", "VIII5", "U8",
    }:
        sid = "VIII"
    if sid in {
        "IX", "SE", "SEM", "EXAM", "BFP", "SEMESTER", "U9", "9",
        "SEMESTER EXAM", "SEMESTER-EXAM",
    }:
        sid = "IX"
    return SECTIONS.get(sid)


def paper_number(section_id: str) -> int:
    """1–9 Friday-paper order (I–VIII, then Semester Exam)."""
    info = get_section(section_id)
    sid = info["id"] if info else str(section_id).strip().upper()
    order = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")
    try:
        return order.index(sid) + 1
    except ValueError:
        return 0


def section_card_title(section_id: str) -> str:
    """Home-card label: '1) Numerical Relationships' … '9) Semester Exam'."""
    info = get_section(section_id)
    if not info:
        return str(section_id)
    title = str(info.get("title") or "")
    for sep in (" — ", " – ", " - "):
        if title.startswith("Unit ") and sep in title:
            title = title.split(sep, 1)[1].strip()
            break
    n = paper_number(section_id)
    return f"{n}) {title}" if n else title


def seeds_for_section(section_id: str) -> list[dict]:
    info = get_section(section_id)
    sid = info["id"] if info else str(section_id).strip().upper()
    return [dict(q) for q in FORM_SEED_QUESTIONS if q["section"] == sid]


def session_count_for_section(section_id: str) -> int:
    info = get_section(section_id)
    return int(info["session_count"]) if info else 5


# IX-only stems (Semester Exam) that never appear on papers I–VIII.
_IX_ONLY_STEM_UNITS: dict[str, str] = {
    "area_exponents": "IV",
    "bags_cubes": "VI",
    "classify_number": "III",
    "classify_solutions": "VII",
    "collinear_ratio": "VIII",
    "compare_to_root": "III",
    "cube_root_estimate": "III",
    "cube_volume": "II",
    "equivalent_powers": "IV",
    "exponent_quotient": "IV",
    "hours_rate": "VIII",
    "interpret_rate": "VIII",
    "irrational_which": "III",
    "missing_p": "VIII",
    "mixed_division": "I",
    "negative_exponents": "IV",
    "order_numbers": "III",
    "percent_convert": "III",
    "perimeter_solve": "VII",
    "power_of_power": "IV",
    "rational_or_not": "III",
    "repeating_decimal": "III",
    "sci_divide": "V",
    "sci_multiply": "V",
    "sci_subtract": "V",
    "solve_multi": "VII",
    "square_fence": "II",
    "square_perimeter": "VII",
    "square_sides": "VII",
    "two_parts_total": "VII",
}


def unit_focus_label(unit_key: str) -> str:
    """'7) Solving Linear Equations' — matches the Concept Check home cards."""
    info = get_section(unit_key)
    if not info or info["id"] == "IX":
        return str(unit_key)
    return section_card_title(info["id"])


def _stem_home_unit() -> dict[str, str]:
    home: dict[str, str] = {}
    for q in FORM_SEED_QUESTIONS:
        sec = str(q.get("section") or "")
        if sec in {"I", "II", "III", "IV", "V", "VI", "VII", "VIII"}:
            home.setdefault(str(q.get("stem") or ""), sec)
    for stem, unit in _IX_ONLY_STEM_UNITS.items():
        home.setdefault(stem, unit)
    return home


def unit_key_for_question(question: dict) -> str:
    """Home unit (I–VIII) for a Concept Check item, including mixed Semester Exam stems."""
    sid = str(question.get("section") or "")
    info = get_section(sid)
    if info and info["id"] in {"I", "II", "III", "IV", "V", "VI", "VII", "VIII"}:
        return info["id"]
    stem = str(question.get("stem") or "")
    return _stem_home_unit().get(stem, "")


def build_session_report(questions: list[dict], answers: list[dict]) -> dict:
    """Score + per-stem and per-unit breakdown for the Concept Check results email."""
    buckets: dict[str, dict[str, int]] = {}
    unit_buckets: dict[str, dict[str, int]] = {}
    failed_questions: list[dict] = []
    for idx, (q, ans) in enumerate(zip(questions, answers), start=1):
        name = str(q.get("category_label") or q.get("stem") or "Concept Check")
        name = name.replace("_", " ").title() if "_" in name else name
        stats = buckets.setdefault(name, {"correct": 0, "total": 0})
        stats["total"] += 1
        unit_key = unit_key_for_question(q)
        unit_name = unit_focus_label(unit_key) if unit_key else ""
        if unit_key:
            u_stats = unit_buckets.setdefault(unit_key, {"correct": 0, "total": 0, "name": unit_name})
            u_stats["total"] += 1
        hit = bool(ans.get("correct"))
        if hit:
            stats["correct"] += 1
            if unit_key:
                unit_buckets[unit_key]["correct"] += 1
        else:
            topic = f"{unit_name} · {name}" if unit_name else name
            failed_questions.append(
                {
                    "number": idx,
                    "topic": topic,
                    "unit": unit_name,
                    "question": str(q.get("question", "")).strip(),
                    "picked": str(ans.get("picked", "?")),
                    "correct": str(ans.get("correct_val") or (q["options"][q["answer"]] if q.get("options") else "?")),
                    "explanation": str(q.get("explanation", "")).strip(),
                }
            )
    strengths: list[dict] = []
    needs_revision: list[dict] = []
    for name, stats in buckets.items():
        pct = int(100 * stats["correct"] / stats["total"]) if stats["total"] else 0
        row = {
            "name": name,
            "correct": stats["correct"],
            "total": stats["total"],
            "pct": pct,
            "emoji": "✅" if pct >= 80 else "📝",
        }
        if pct >= 80:
            strengths.append(row)
        else:
            needs_revision.append({**row, "tip": f"Review {name}."})
    strengths.sort(key=lambda e: (-e["pct"], e["name"]))
    needs_revision.sort(key=lambda e: (e["pct"], e["name"]))
    units_to_review: list[dict] = []
    for key, stats in unit_buckets.items():
        missed = stats["total"] - stats["correct"]
        if missed <= 0:
            continue
        pct = int(100 * stats["correct"] / stats["total"]) if stats["total"] else 0
        units_to_review.append(
            {
                "key": key,
                "name": stats["name"],
                "missed": missed,
                "correct": stats["correct"],
                "total": stats["total"],
                "pct": pct,
            }
        )
    units_to_review.sort(key=lambda e: (-e["missed"], e["name"]))
    correct_count = sum(1 for a in answers if a.get("correct"))
    total = len(answers)
    score_pct = int(100 * correct_count / total) if total else 0
    unit_names = [u["name"] for u in units_to_review]
    if unit_names:
        listed = " and ".join(unit_names) if len(unit_names) <= 2 else ", ".join(unit_names[:-1]) + ", and " + unit_names[-1]
        tip = f"Concentrate on {listed}."
        rec_summary = f"Open Concept Check for {listed} and work those papers next."
    elif score_pct == 100:
        tip = "Perfect Concept Check — try a fresh paper to stay sharp."
        rec_summary = "No unit gaps this session. A fresh paper will keep it sharp."
    else:
        tip = "Solid session. Start a fresh paper for more practice."
        rec_summary = tip
    return {
        "correct_count": correct_count,
        "total": total,
        "score_pct": score_pct,
        "strengths": strengths,
        "needs_revision": needs_revision,
        "units_to_review": units_to_review,
        "failed_questions": failed_questions,
        "recommendations": {"summary": rec_summary},
        "tip": tip,
    }
