# Math 12 - Chapter 7 (Lesson 7.5)
## Student Worksheet: Modelling Data with a Logarithmic Function

### 1) Math Concept Introduction
In textbook Lesson 7.5, you model data that changes quickly at first, then more slowly.

Suppose technology gives this logarithmic regression model:

\[
S(h)=12\ln(h)+5
\]

where:
- \(h\) is hours of practice
- \(S(h)\) is a modelled score

You will reinforce:
- interpreting a logarithmic regression equation
- domain restrictions
- growth that slows over time
- interpolation with the model

### 2) Before Coding (Prediction)
1. Is \(h=0\) allowed in the domain? yes / no
2. Compute \(S(1)\): _______
3. Is the model increasing or decreasing? _______
4. Predict whether the increase from \(h=1\) to \(h=2\) is bigger or smaller than from \(h=8\) to \(h=9\): _______

### 3) Run the Python File
Open `lesson7_5_autocheck_debug.py`.

Fill:
- the return line in `score_model(h)`
- prediction variables near the top
- Do not edit `lesson7_5_runtime.py` (that file contains internal checks/debug helpers).

Run:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python chapters/ch07/lesson7_5/lesson7_5_autocheck_debug.py
```

### 4) DEBUG Mode
With `DEBUG = True`, the script shows:
- \(\ln(h)\)
- scaling by 12
- vertical shift by +5

### 5) Mini-Investigation (Predict, then test)
Set:

`INVESTIGATION_COEFFICIENT = 7`

Before running, predict:
1. Will \(S(1)\) change?
2. Will growth be steeper or less steep?
3. Will the model still be increasing?

Then run and compare.

### 6) Reflection
1. Why is there no y-intercept for this model?
2. Why do logarithmic models often fit situations with quick early gains and slower later gains?

