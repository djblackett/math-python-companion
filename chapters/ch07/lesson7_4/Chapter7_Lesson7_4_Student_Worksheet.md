# Math 12 - Chapter 7 (Lesson 7.4)
## Student Worksheet: Characteristics of Logarithmic Functions

### 1) Math Concept Introduction
In textbook Lesson 7.4, you investigate common logarithmic functions.

For this lesson, use:

\[
L(x)=4\log_{10}(x)
\]

You will reinforce:
- x-intercept and y-intercept ideas
- domain and range
- increasing/decreasing behaviour
- logarithm meaning as an exponent

### 2) Before Coding (Prediction)
1. Is \(x=0\) allowed in the domain? yes / no
2. Predict the x-intercept: _______
3. Does this function have a y-intercept? yes / no
4. Is the function increasing or decreasing? _______
5. Domain: __________________
6. Range: __________________

### 3) Run the Python File
Open `lesson7_4_autocheck_debug.py`.

Fill:
- the return line in `log_model(x)`
- prediction variables near the top
- Do not edit `lesson7_4_runtime.py` (that file contains internal checks/debug helpers).

Run:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python chapters/ch07/lesson7_4/lesson7_4_autocheck_debug.py
```

### 4) DEBUG Mode
With `DEBUG = True`, the script shows:
- \(\log_{10}(x)\)
- scaling by 4
- final output

### 5) Mini-Investigation (Predict, then test)
Set:

`INVESTIGATION_COEFFICIENT = -4`

Before running, predict:
1. Will the x-intercept change?
2. Will the graph become increasing or decreasing?
3. Will domain/range change?

Then run and compare.

### 6) Reflection
1. Why does \(\log_{10}(1)=0\) guarantee an x-intercept at \(x=1\)?
2. Why is there no y-intercept for \(a\log(x)\)?

