# Math 12 - Chapter 6 (Lesson 6.4)
## Student Worksheet: Modelling Data with a Curve of Best Fit

### 1) Math Concept Introduction
In textbook Lesson 6.4, data can follow a curved pattern, so a **quadratic** or **cubic** model may fit better than a line.

This lesson uses a quadratic stopping-distance model:

\[
d(v) = 0.008v^2 + 0.539v - 10.449
\]

where:
- \(v\) = speed (km/h)
- \(d(v)\) = stopping distance (m)

You will reinforce:
- degree and turning point expectations for quadratics
- constant term as y-intercept
- comparing outputs to interpret rate changes

### 2) Before Coding (Prediction)
1. Degree of this polynomial: _______
2. Leading coefficient sign: positive / negative
3. Number of turning points expected for a quadratic: _______
4. Predict whether stopping distance at 50 km/h is about:
   - same as
   - about 2 times
   - about 3 times
   stopping distance at 30 km/h

### 3) Run the Python File
Open `lesson6_4_autocheck_debug.py`.

You fill:
- the return line in `stopping_distance(v)`
- three prediction variables
- Do not edit `lesson6_4_runtime.py` (that file contains internal checks/debug helpers).

Run:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python chapters/ch06/lesson6_4/lesson6_4_autocheck_debug.py
```

### 4) DEBUG Mode
With `DEBUG = True`, the script prints:
- quadratic term \(0.008v^2\)
- linear term \(0.539v\)
- constant term \(-10.449\)
- total

This helps you see exactly how each algebra term contributes.

### 5) Mini-Investigation (Predict, then test)
Change:

`INVESTIGATION_A = 0.010`

Before running, predict:
1. Will high-speed distances become larger or smaller?
2. Will the curve become steeper or flatter for large \(v\)?

Then run and compare.

### 6) Reflection
1. Why does a positive \(v^2\)-coefficient mean the curve eventually rises on both ends?
2. Why should this model be used carefully outside realistic traffic speeds?
