Tennis Game Refactoring

The project implements the classic game tennis with scoring.

The project presents three versions of the class:

1. `TennisGameDefactored1` – the first version, the basic implementation.
2. `TennisGameDefactored2` – an extended version with additional methods (`SetP1Score`, `P1Score`, `P2Score`).
3. `TennisGameDefactored3` – a compact version with optimized scoring logic.

Class used in tests:
TennisGame = TennisGameDefactored1

Static analysis results (pylint):
1. Incorrect formatting and code style
Problems: trailing whitespace, lines that are too long, mismatch between variable names and snake_case arguments.
Examples: lines 10, 16, 59, 65 – extra spaces (trailing-whitespace), attribute names player1Name, player2Name, p1N, p2N do not match snake_case.
Damaging impact: reduces readability and complicates teamwork.

2. Excessive parentheses after if/elif
Problems: Unnecessary parentheses after the if keyword.
Examples: lines 20, 29, 31, 33, 39.
Damaging impact: Excessive code complexity, makes it difficult to read.

3. Excessive complexity of functions
Problems: Too many branches, Too many statements.
Examples: score method in TennisGameDefactored2 – line 66, 62 statements, 28 branches.
Damaging impact: difficult to test, increased risk of errors when changing logic.

4. Suboptimal constructs
Problems: Unnecessary "else" after "return".
Examples: line 171 in TennisGameDefactored3.
Damaging impact: redundant code, affects readability.

5. Unused variables
Issues: unused-variable.
Examples: lines 139, 143 (and in the SetP1Score and SetP2Score methods).
Damaging impact: confusion, increases code complexity.

6. Missing docstrings
Problems: Missing function or method docstring, Missing class docstring.
Examples: lines 1, 3, 5, 11, 17, 53, 60, 66, 138.
Damaging impact: Difficult to understand the purpose of classes and methods, makes team work difficult.

Unit tests (pytest)
Tests check key game scenarios: score from Love to Win, Deuce, Advantage.
Running tests:
# pytest tennis_unittest.py -v
Result:
tennis_unittest.py::TestTennis::test_Score PASSED 

A warning was found regarding assertEquals, it is recommended to replace with assertEqual.

Conclusions & Recommendations
The code works correctly, but contains several code smells: complex conditions, duplication, poor naming, missing documentation.

Recommendations:
- Convert all variable and method names to snake_case.
- Simplify score() method by splitting into smaller functions.
- Add docstrings to all classes and methods.
- Fix formatting issues (trailing whitespace, long lines).
- Expand unit tests to cover all possible game scenarios.