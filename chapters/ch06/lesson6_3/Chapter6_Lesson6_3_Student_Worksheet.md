# Math 12 - Chapter 6 (Lesson 6.3)
## Student Worksheet: Modelling Data with a Line of Best Fit

### 1) Math Concept Introduction
In textbook Lesson 6.3, you model data using a **linear function** (line of best fit).

This lesson uses the T-shirt pricing model:

\[
P(n) = -0.0065n + 6.5
\]

where:
- \(n\) = number of shirts ordered
- \(P(n)\) = predicted price per shirt (dollars)

You will reinforce:
- slope meaning (rate of change)
- y-intercept meaning
- interpolation/extrapolation with a linear model

### 2) Before Coding (Prediction)
1. Is the slope positive or negative? _______
2. What does the y-intercept \(6.5\) mean in context? ______________________
3. Predict the price per shirt for 500 shirts: _______
4. Will the model require more than 700 shirts to get below \$1.50? yes / no

### 3) Run the Python File
Open `lesson6_3_autocheck_debug.py`.

You fill:
- the return line in `price_per_shirt(n)`
- two prediction variables
- Do not edit `lesson6_3_runtime.py` (that file contains internal checks/debug helpers).

Run:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python chapters/ch06/lesson6_3/lesson6_3_autocheck_debug.py
```

### 4) DEBUG Mode
With `DEBUG = True`, the script shows:
- slope contribution (`-0.0065*n`)
- intercept contribution (`+6.5`)
- total predicted price

### 5) Mini-Investigation (Predict, then test)
In the script, change:

`INVESTIGATION_SLOPE = -0.008`

Before running, predict:
1. Will price drop faster or slower as order size increases?
2. Will shirts needed for \$1.50 go up or down?

Then run and compare.

### 6) Reflection
1. Why does a negative slope make sense in this bulk discount context?
2. Why is using this model for 10 000 shirts an example of extrapolation risk?
