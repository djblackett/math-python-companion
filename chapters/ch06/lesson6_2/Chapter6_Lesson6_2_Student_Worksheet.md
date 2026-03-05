# Math 12 - Chapter 6 (Lesson 6.2)
## Student Worksheet: Characteristics from the Equation

### 1) Math Concept Introduction
In textbook Lesson 6.2, you connect the **equation** of a polynomial to graph features.

For this lesson, use:

\[
f(x) = -2x^3 + 4x^2 - 3x + 1
\]

You will use Python to reinforce:
- degree
- leading coefficient sign
- constant term as the y-intercept
- maximum possible x-intercepts
- maximum possible turning points
- end behaviour

### 2) Before Coding (Prediction)
Complete these first:

1. Degree of \(f(x)\): _______
2. Constant term: _______ so y-intercept is \((0,\_\_\_\_)\)
3. Leading coefficient sign: positive / negative
4. Maximum possible x-intercepts for degree 3: _______
5. Maximum possible turning points for degree 3: _______
6. End behaviour prediction:
- as \(x \to -\infty\), \(f(x) \to\) _______
- as \(x \to +\infty\), \(f(x) \to\) _______

### 3) Run the Python File
Open `lesson6_2_autocheck_debug.py`.

You only need to fill:
- the return line in `f(x)`
- the prediction variables near the top
- Do not edit `lesson6_2_runtime.py` (that file contains internal checks/debug helpers).

Run:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python chapters/ch06/lesson6_2/lesson6_2_autocheck_debug.py
```

If your work is correct, you will see:
- auto-check pass message
- a table of values
- a short summary of degree/intercepts/end behaviour

### 4) DEBUG Mode
`DEBUG = True` shows each term value (for example, `-2*x**3`, `4*x**2`, ...).

Use this to catch:
- sign mistakes
- exponent mistakes (`**`, not `^`)
- wrong constant term

### 5) Mini-Investigation (Predict, then test)
In the script, find:

`INVESTIGATION_CONSTANT = -4`

Before running, predict:
1. What will the new y-intercept be?
2. Will the degree change?
3. Will end behaviour change?

Then run and compare your prediction with output.

### 6) Reflection
1. Why does changing only the constant term move the graph up/down but not change end behaviour?
2. Why is the maximum number of turning points one less than degree?
