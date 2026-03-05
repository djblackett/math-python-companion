# Math 12 - Chapter 7 (Lesson 7.3)
## Student Worksheet: Modelling Data with an Exponential Function

### 1) Math Concept Introduction
In textbook Lesson 7.3, you model curved data with an exponential equation.

Suppose technology gives this regression model for a population:

\[
P(t)=500(1.3)^t
\]

where:
- \(t\) is time (hours)
- \(P(t)\) is population size

You will reinforce:
- initial value from parameter \(a\)
- growth factor from base \(b\)
- growth vs decay decisions
- interpretation of model output in context

### 2) Before Coding (Prediction)
1. Initial value \(P(0)\): _______
2. Growth factor: _______
3. Is this growth or decay? _______
4. Predict \(P(3)\): _______

### 3) Run the Python File
Open `lesson7_3_autocheck_debug.py`.

Fill:
- the return line in `population(t)`
- prediction variables near the top
- Do not edit `lesson7_3_runtime.py` (that file contains internal checks/debug helpers).

Run:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python chapters/ch07/lesson7_3/lesson7_3_autocheck_debug.py
```

### 4) DEBUG Mode
With `DEBUG = True`, the script prints:
- the exponential part \((1.3)^t\)
- scaling by 500
- final output

### 5) Mini-Investigation (Predict, then test)
Set:

`INVESTIGATION_FACTOR = 0.85`

Before running, predict:
1. Will the model show growth or decay?
2. Will \(P(4)\) be larger or smaller than the original model?

Then run and compare.

### 6) Reflection
1. Why is \(a\) called the initial value in \(a(b)^t\)?
2. Why does \(b>1\) represent growth and \(0<b<1\) represent decay?

