# Math 12 - Chapter 6 (Lesson 6.3)
## Teacher Key: Modelling Data with a Line of Best Fit

### Lesson Intent
Support textbook 6.3 by using a linear model as a computational tool for interpolation/extrapolation and interpretation of slope/y-intercept.

### Model Used
\[
P(n) = -0.0065n + 6.5
\]

- \(n\): number of shirts
- \(P(n)\): price per shirt in dollars

### Expected Student Answers
1. Slope sign: `negative`
2. y-intercept meaning: model predicts \$6.50 at \(n=0\) (contextually a model parameter; not a realistic order)
3. \(P(500) = -0.0065(500)+6.5 = 3.25\)
4. Shirts for \$1.50:
   - solve \(1.50 = -0.0065n + 6.5\)
   - \(n \approx 769.23\), so minimum whole-shirt order is `770`

### Correct Python Edits
In `lesson6_3_autocheck_debug.py`:

```python
def price_per_shirt(n):
    return -0.0065*n + 6.5

predicted_y_intercept = 6.5
predicted_shirts_for_150 = 770
```

### Auto-Check Reinforcement
- y-intercept is \(P(0)\)
- negative slope means price decreases as quantity increases
- solving for a target output connects equation to decision-making

### Common Beginner Errors
1. Sign error: writing `+0.0065*n`
2. Missing multiplication symbol (`0.0065n`)
3. Rounding down target order size (must round up to meet target price)

### DEBUG Support
DEBUG prints each linear part (`m*n` and `b`) for a failing test input, helping students map equation terms to numeric output.

### Mini-Investigation Answer
With slope changed to `-0.008`:
- price drops faster per additional shirt
- shirts needed for \$1.50 decreases

### Suggested Timing (45-60 min)
1. 8 min: context and prediction
2. 15-20 min: scaffold completion + auto-check
3. 10 min: interpret slope/intercept and target equation
4. 10 min: mini-investigation discussion

