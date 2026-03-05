# Math 12 - Chapter 6 (Lesson 6.2)
## Teacher Key: Characteristics from the Equation

### Lesson Intent
This lesson supports textbook 6.2 by linking standard-form polynomial equations to graph characteristics using a beginner-safe Python scaffold.

Students complete a small coding task and math prediction fields. The auto-check reinforces structure, not just syntax.

### Expected Math Answers
For
\[
f(x) = -2x^3 + 4x^2 - 3x + 1
\]

1. Degree: `3`
2. Constant term: `1`, so y-intercept is `(0, 1)`
3. Leading coefficient sign: `negative`
4. Maximum possible x-intercepts (degree 3): `3`
5. Maximum possible turning points (degree - 1): `2`
6. End behaviour for odd degree + negative leading coefficient:
- as \(x \to -\infty\), \(f(x) \to +\infty\)
- as \(x \to +\infty\), \(f(x) \to -\infty\)

### Correct Python Edits
In `lesson6_2_autocheck_debug.py`, students should set:

```python
def f(x):
    return -2*x**3 + 4*x**2 - 3*x + 1

predicted_degree = 3
predicted_y_intercept = 1
predicted_leading_sign = "negative"
predicted_max_x_intercepts = 3
predicted_max_turning_points = 2
```

### What Auto-Check Reinforces
- Constant term = y-intercept (`f(0)`)
- Degree gives a maximum number of x-intercepts
- Maximum turning points = degree - 1
- Leading coefficient sign + degree parity determine end behaviour

### Common Beginner Errors to Watch
1. Using `^` instead of `**`
2. Missing `*` for multiplication
3. Sign errors in middle terms
4. Confusing actual number of intercepts with maximum possible intercepts

### DEBUG Support
With `DEBUG = True`, students see term-by-term substitution for failing `x` values. This makes algebraic structure visible and reduces random trial-and-error edits.

### Mini-Investigation Answer
When constant changes from `+1` to `-4`:
- new y-intercept becomes `-4`
- degree stays `3`
- leading coefficient sign stays `negative`
- end behaviour stays the same

### Suggested Timing (45-60 min)
1. 8 min: warm-up predictions
2. 15-20 min: scaffold completion + auto-check cycle
3. 10 min: read and interpret printed model summary
4. 10 min: mini-investigation + discussion

