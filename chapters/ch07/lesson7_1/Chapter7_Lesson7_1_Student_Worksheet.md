# Math 12 - Chapter 7 (Lesson 7.1)
## Student Worksheet: Exploring Exponential Function Characteristics

### 1) Math Concept Introduction
In textbook Lesson 7.1, you explore exponential functions of the form:

\[
f(x) = a(b)^x,\quad a > 0,\ b > 0,\ b \ne 1
\]

For this lesson, use:

\[
f(x) = 3(2)^x
\]

You will reinforce:
- y-intercept
- number of x-intercepts
- increasing/decreasing behaviour
- domain and range
- end behaviour

### 2) Before Coding (Prediction)
1. What is \(f(0)\)? _______
2. y-intercept: \((0,\_\_\_\_)\)
3. Will this graph have any x-intercepts? yes / no
4. Is the function increasing or decreasing? _______
5. Domain: __________________
6. Range: __________________

### 3) Run the Python File
Open `lesson7_1_autocheck_debug.py`.

Fill:
- the return line in `f(x)`
- the prediction variables
- Do not edit `lesson7_1_runtime.py` (that file contains internal checks/debug helpers).

Run:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python chapters/ch07/lesson7_1/lesson7_1_autocheck_debug.py
```

### 4) DEBUG Mode
With `DEBUG = True`, the script shows:
- value of \(2^x\)
- scaling by 3
- final output

Use this when your auto-check fails.

### 5) Mini-Investigation (Predict, then test)
In the script, set:

`INVESTIGATION_BASE = 0.5`

Before running, predict:
1. Will the y-intercept change?
2. Will the graph become increasing or decreasing?
3. Will the graph still have no x-intercepts?

Then run and compare.

### 6) Reflection
1. Why does \(f(0)=a\) for \(a(b)^x\)?
2. Why is the range \(y>0\) when \(a>0\) and \(b>0\)?
