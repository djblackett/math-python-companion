# Math 12 - Chapter 7 (Lesson 7.2)
## Student Worksheet: Relating Exponential Characteristics to the Equation

### 1) Math Concept Introduction
In textbook Lesson 7.2, you connect the equation

\[
f(x)=a(b)^x
\]

to graph characteristics.

For this lesson, use:

\[
f(x)=6(0.5)^x
\]

You will reinforce:
- y-intercept from parameter \(a\)
- increasing vs decreasing from base \(b\)
- constant ratio between consecutive y-values
- domain/range and x-intercepts

### 2) Before Coding (Prediction)
1. Parameter \(a\): _______
2. Parameter \(b\): _______
3. y-intercept prediction: \((0,\_\_\_\_)\)
4. Since \(0<b<1\), is the function increasing or decreasing? _______
5. Ratio \(\dfrac{f(x+1)}{f(x)}\): _______
6. Any x-intercepts? yes / no

### 3) Run the Python File
Open `lesson7_2_autocheck_debug.py`.

Fill:
- the return line in `f(x)`
- prediction variables near the top
- Do not edit `lesson7_2_runtime.py` (that file contains internal checks/debug helpers).

Run:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python chapters/ch07/lesson7_2/lesson7_2_autocheck_debug.py
```

### 4) DEBUG Mode
With `DEBUG = True`, the script prints:
- base power part \((0.5)^x\)
- scaled output \(6(0.5)^x\)
- consecutive ratio checks

### 5) Mini-Investigation (Predict, then test)
Set:

`INVESTIGATION_BASE = 3`

Before running, predict:
1. Will y-intercept change?
2. Will the graph be increasing or decreasing?
3. What is the new constant ratio?

Then run and compare.

### 6) Reflection
1. Why is \(a\) always the y-intercept for \(a(b)^x\)?
2. Why does \(0<b<1\) produce a decreasing graph?
3. Why is there still no x-intercept even though values get very close to 0?
